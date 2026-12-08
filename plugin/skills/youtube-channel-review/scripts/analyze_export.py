"""Analyse a YouTube Studio 'Table data.csv' export (Content tab).

Standard library only. Reads only the file it is given, writes JSON to stdout.
Usage: python analyze_export.py "Table data.csv" [--format-cutoff 180]
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import statistics
import sys
from datetime import datetime

WEAK = 0.8      # ratio to format median below which a metric counts as weak
WINNER = 1.5    # ratio of views to format median that marks a video to replicate
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# canonical name -> regex matched against a normalised header
COLUMNS = {
    "id": r"^(content|video id)$",
    "title": r"^video title$|^title$",
    "published": r"publish",
    "duration": r"^duration",
    "views": r"^views$",
    "watch_hours": r"^watch time",
    "subscribers": r"^subscribers$|^subscribers gained$",
    "impressions": r"^impressions$",
    "ctr": r"click.?through",
    "avg_pct_viewed": r"average percentage viewed",
}


def norm(h: str) -> str:
    return re.sub(r"\s*\(.*?\)\s*", " ", h).strip().lower()


def num(v):
    if v is None:
        return None
    v = str(v).strip().replace(",", "").replace("%", "")
    if not v or v == "-":
        return None
    try:
        return float(v)
    except ValueError:
        return None


def parse_date(v):
    v = (v or "").strip()
    for fmt in ("%b %d, %Y %H:%M", "%b %d, %Y", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d",
                "%d %b %Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(v, fmt)
        except ValueError:
            pass
    return None


def load(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        mapping = {}
        for h in reader.fieldnames or []:
            for key, pat in COLUMNS.items():
                if key not in mapping and re.search(pat, norm(h)):
                    mapping[key] = h
        rows = []
        for r in reader:
            row = {k: r.get(h) for k, h in mapping.items()}
            if (row.get("id") or "").strip().lower() in ("total", ""):
                continue
            rows.append(row)
    return mapping, rows


def median(vals):
    vals = [v for v in vals if v is not None]
    return round(statistics.median(vals), 2) if vals else None


def ratio(v, base):
    return round(v / base, 2) if v is not None and base else None


def confidence(n):
    return "low" if n < 15 else "medium" if n < 40 else "high"


def analyse(path, cutoff):
    mapping, raw = load(path)
    videos = []
    for r in raw:
        v = {
            "id": r.get("id"), "title": r.get("title"),
            "published": parse_date(r.get("published")),
            "duration": num(r.get("duration")), "views": num(r.get("views")),
            "watch_hours": num(r.get("watch_hours")), "subscribers": num(r.get("subscribers")),
            "impressions": num(r.get("impressions")), "ctr": num(r.get("ctr")),
            "avg_pct_viewed": num(r.get("avg_pct_viewed")),
        }
        v["subs_per_1k_views"] = (round(v["subscribers"] / v["views"] * 1000, 2)
                                  if v["subscribers"] is not None and v["views"] else None)
        v["format"] = ("unknown" if v["duration"] is None
                       else "short" if v["duration"] <= cutoff else "long_form")
        videos.append(v)

    metrics = ["views", "impressions", "ctr", "avg_pct_viewed", "subs_per_1k_views"]
    stages = [("impressions", "discovery"), ("ctr", "click"),
              ("avg_pct_viewed", "retention"), ("subs_per_1k_views", "subscriber_conversion")]
    out = {"source": path, "columns_found": sorted(mapping),
           "columns_missing": sorted(set(COLUMNS) - set(mapping)),
           "format_rule": f"short if duration <= {cutoff}s (heuristic)", "formats": {}}

    for fmt in sorted({v["format"] for v in videos}):
        group = [v for v in videos if v["format"] == fmt]
        base = {m: median(v[m] for v in group) for m in metrics}
        rows = []
        for v in group:
            ratios = {m: ratio(v[m], base[m]) for m in metrics}
            weak = [stage for m, stage in stages if ratios[m] is not None and ratios[m] < WEAK]
            rows.append({"id": v["id"], "title": v["title"], "views": v["views"],
                         "ratios_to_median": ratios, "weak_stages": weak,
                         "bottleneck": weak[0] if weak else None,
                         "replicate": bool(ratios["views"] and ratios["views"] >= WINNER)})
        rows.sort(key=lambda x: -(x["views"] or 0))

        timing = None
        dated = [v for v in group if v["published"] and v["views"] is not None]
        if len(dated) >= 8:
            by_day, by_block = {}, {}
            has_time = any(v["published"].hour or v["published"].minute for v in dated)
            for v in dated:
                by_day.setdefault(WEEKDAYS[v["published"].weekday()], []).append(v["views"])
                if has_time:
                    b = v["published"].hour // 4 * 4
                    by_block.setdefault(f"{b:02d}:00-{b + 4:02d}:00", []).append(v["views"])
            summ = lambda d: {k: {"median_views": median(x), "videos": len(x)} for k, x in d.items()}
            timing = {"label": "estimated", "confidence": confidence(len(dated)),
                      "sample_size": len(dated), "by_weekday": summ(by_day),
                      "by_4h_block": summ(by_block) if by_block else "no publish time-of-day in export",
                      "caveat": "Lifetime views favour older videos; compare videos of similar age."}

        counts = {}
        for r in rows:
            counts[r["bottleneck"] or "none"] = counts.get(r["bottleneck"] or "none", 0) + 1
        out["formats"][fmt] = {"videos": len(group), "baseline_medians": base,
                               "bottleneck_counts": counts, "videos_detail": rows,
                               "publishing_time": timing}
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_path")
    p.add_argument("--format-cutoff", type=float, default=180)
    a = p.parse_args()
    json.dump(analyse(a.csv_path, a.format_cutoff), sys.stdout, indent=2, default=str)
    print()


if __name__ == "__main__":
    main()
