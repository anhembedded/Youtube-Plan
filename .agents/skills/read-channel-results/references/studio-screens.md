# Studio screens and what their numbers mean

Observed in the owner's YouTube Studio screenshots of 2026-11-10 (SRC-273, SRC-275, SRC-276, SRC-277). Studio's layout and wording change: re-check against a new screenshot before relying on a path.

## 1. The fixed list of screens
| # | Screen (Analytics) | Gives | Feeds |
| :-: | :--- | :--- | :--- |
| 1 | Overview, last 28 days | views, watch time, subs, top content, realtime 48 h | channel totals |
| 2 | Content tab, "How viewers find your Shorts" and "How viewers engaged" | traffic source shares; stayed to watch and swiped away | KPI-1 |
| 3 | Advanced mode, breakdown Content | per video: views, watch time, subs, impressions, CTR | per-video rows |
| 4 | Advanced mode, breakdown Traffic source | views and average view duration by source (`Search` vs `Browse` vs `Suggested` vs `Shorts feed`, `D-233`) | reach & surface validation |
| 4b | Video > Reach > YouTube search terms | actual viewer queries driving impressions/views (`PENDING` if low volume) | search intent validation |
| 5 | Advanced mode, breakdown Geography, metrics Views, Engaged views (channel and each video) | views and engaged views by country | reach, KPI-1 |
| 6 | One video, "Audience retention" | the retention curve | per-scene table (Results §3a) |
| 7 | Audience tab | monthly audience; new, casual, regular; age; gender | KPI-3 context |
| 8 | Subscribers gained, by video and by place | where each sub came from | KPI-3 |
| 9 | One video, shares and saves (Engagement) | shares, saves, likes, comments | KPI-4 |
Also ask for: post time (Vietnam time) and cut version of each video; the same numbers from Reels (Meta Business Suite insights).

## 2. What the numbers mean (Fact if stated by Studio itself; otherwise Assumption)
| Item | Meaning | Status |
| :--- | :--- | :--- |
| Stayed to watch / swiped away | the Shorts viewed-versus-swiped split (KPI-1) | Fact (Studio label) |
| Engaged views | 255 of 412 views, equal to the stayed share (62.7% of 412 = 258) | Assumption (two matches) |
| Average view duration | counts only views that stayed: watch time ÷ views gave 38 s, watch time ÷ stayed views gave 60 s, equal to Studio's 1:00 | Assumption A20 of AMN-8 (one arithmetic match; the official page is not yet read) |
| "Total" row | the sum of every country or source, including rows Studio does not list | Assumption (rows did not add up to Total) |
| CTR and impressions | counted where a thumbnail is shown; Shorts feed shows "—" | Fact (observed) |
| Views | each play start counts, replays included (about 2 views per viewer) | Assumption |
| Watch time | updates with a delay; screens captured minutes apart can disagree by a few views | Assumption |

## 3. Reconciliation checks
1. Watch time (s) ÷ views, against average view duration (stayed share changes the ratio).
2. Watch time ÷ (views × stayed share), against average view duration: equal means A20 holds.
3. Engaged views ÷ views, against the stayed share.
4. The listed rows of a table against its Total; the unlisted remainder is written as "không liệt kê", not as zero.
5. Video rows against channel rows (views, countries); a gap is recorded with its size.
6. A video under 48 h old: realtime and daily curves are partial on the last day.
