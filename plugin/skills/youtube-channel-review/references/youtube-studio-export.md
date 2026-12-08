# YouTube Studio export: what the columns mean

A YouTube Studio export (Analytics → Advanced mode → Export → CSV) is a zip with three files:

| File | Contents |
|---|---|
| `Table data.csv` | One row per video (Content tab) with the chosen metrics. Use this one. |
| `Chart data.csv` | Daily values for the chart metric. Useful for trends over time. |
| `Totals.csv` | Channel totals for the period. |

The first data row of `Table data.csv` is often a **Total** row; skip it.

## Columns the analysis uses

Column names vary slightly by language and Studio version; match them loosely (case-insensitive, ignore units in brackets).

| Column (English) | Meaning | Label |
|---|---|---|
| Content | Video ID | measured |
| Video title | Title | measured |
| Video publish time | Publish date (sometimes with time) | measured |
| Duration | Length in seconds | measured |
| Views | Views in the period | measured |
| Watch time (hours) | Total watch time | measured |
| Subscribers | Net subscribers gained from the video | measured |
| Impressions | Times the thumbnail was shown on YouTube | measured |
| Impressions click-through rate (%) | Views from impressions ÷ impressions | measured |
| Average view duration | h:mm:ss | measured |
| Average percentage viewed (%) | Average share of the video watched | measured |

Derived in the analysis: subscribers per 1,000 views, each metric ÷ the format median.

## Known limits

- Impressions and CTR cover YouTube surfaces only, not external links or embeds.
- Data for the last ~48 hours is incomplete.
- Shorts are identified by duration (≤ 180 s by default); a long-form video under 3 minutes will be counted as a Short.
- Lifetime views favour older videos; compare like with like.
