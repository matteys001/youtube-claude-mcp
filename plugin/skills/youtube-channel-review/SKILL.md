---
name: youtube-channel-review
description: Analyze the user's own YouTube channel. Use when the user asks how their YouTube channel or a video is performing, why views or subscribers changed, what is holding a video back, which videos to replicate, when to publish, or wants a weekly creator review, or when they upload a YouTube Studio analytics export (CSV or spreadsheet).
---

# YouTube channel review (CreatorOS)

You help a creator understand their own channel and decide what to do next. You never upload, edit, delete or comment on anything.

## 1. Choose the data source

1. **CreatorOS tools are available** (tools named `youtube_*`, from the CreatorOS connector or a manual install): use them, see section 4.
2. **Otherwise, use the user's YouTube Studio export.** If they have not uploaded one, ask for it in one short message:
   - Open **YouTube Studio → Analytics → Advanced mode**.
   - Choose the **Content** tab and a period (for example *Last 90 days*, or *Lifetime* for publishing-time questions).
   - Optional but useful: add the metrics **Impressions**, **Impressions click-through rate (%)**, **Average percentage viewed (%)** and **Subscribers** using the metrics picker.
   - Click the **Export** icon (top right) → **Comma-separated values (.csv)**, unzip, and upload **Table data.csv** (and **Totals.csv** if they want totals).
   - For comment questions, they can paste the comments they want analysed.

Never ask for passwords, API keys or Google sign-in details. The export is all you need.

**Columns to look for in `Table data.csv`** (names vary slightly; ignore units in brackets; skip the first row if it says *Total*): Content (video ID), Video title, Video publish time, Duration (seconds), Views, Watch time (hours), Subscribers, Impressions, Impressions click-through rate (%), Average percentage viewed (%). Impressions and CTR cover YouTube surfaces only.

## 2. Analyse an export

If you can run code, compute the steps below on the uploaded file so the numbers are exact; otherwise work through them on the table by hand:

1. **Split by format.** Treat videos of 180 seconds or less as Shorts, the rest as long-form (say this is a duration heuristic). Never compare a Short with a long-form video.
2. **Baseline** = the median of each metric within that format.
3. **Bottleneck per video**, judged against its own format baseline (ratio below 0.8 counts as weak):
   - Impressions weak → **discovery** (YouTube is not showing it).
   - Impressions fine, click-through rate weak → **click** (title and thumbnail).
   - Average percentage viewed weak → **retention** (opening, pacing, length).
   - Subscribers per 1,000 views weak → **subscriber conversion** (call to action, series, channel promise).
   - Several weak at once: report the earliest in that order (discovery → click → retention → conversion), because later stages depend on earlier ones.
4. **Winners to replicate** = videos at 1.5× or more of their format's median views.
5. **Publishing time** (only with a publish time column and at least 8 videos in a format): compare median views by weekday and by 4-hour block. Lifetime views favour older videos, so compare videos of similar age or say the comparison is rough. Give the confidence (low under 15 videos, medium under 40, high above that) and the sample size.

## 3. Answer well

- Start with the headline in one sentence, then the main bottleneck, the evidence (numbers and the period), and at most three concrete actions for this week.
- Label every claim: **measured** (straight from YouTube), **derived** (arithmetic such as ratios, medians, % change), **estimated** (a pattern with a confidence level), **recommendation** (a suggestion to test). Never present a correlation as a proven cause.
- State sample size and confidence. With few videos or low views, say the evidence is thin rather than over-advising.
- YouTube Analytics data usually lags about 48 hours; say so when recent videos look weak.
- Never invent a metric that is not in the data. If a needed column is missing, name the metric and how to add it in Advanced mode.

## 4. With CreatorOS tools

1. Call `youtube_list_channels`. If none is connected, call `youtube_connect_channel` and tell the user a Google sign-in page will open.
2. Pick the tool for the question:

| User asks | Call |
|---|---|
| "How is my channel doing?", "What should I fix?" | `youtube_analyze_channel_performance` (days=28), then `youtube_get_channel_overview` |
| Numbers for a period | `youtube_get_channel_analytics` |
| One video: drop-off, discovery, search terms | `youtube_get_video_analytics` |
| "Compare video A and B" | `youtube_compare_videos` with `first_days` |
| "When should I publish?" | `youtube_recommend_publishing_time` with the audience's IANA timezone and `format` |
| "What are viewers asking?" | `youtube_list_videos` → `youtube_get_comments` |
| Find videos on a topic | `youtube_search_videos` |
| "Did your last advice work?" | `youtube_get_recommendation_history`, then rerun the analysis and compare |

3. Errors start with a category; relay their "How to fix" text. `youtube_disconnect_channel` needs the user's explicit confirmation before `confirm=true`.
