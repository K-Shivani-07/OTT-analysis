# Findings — OTT Streaming Platform Analytics

This document consolidates the analysis from SQL, Python, and Power BI into four thematic findings. Each section draws on whichever tool produced the strongest evidence, and cross-validates results across tools where possible.

---

## 1. Platform Strategy & Performance

The three platforms in this dataset — Netflix, Prime Video, and Hotstar — are close in size but tell very different strategic stories once you look past total volume.

Prime Video has the most content (852 titles vs. ~824 each for Netflix and Hotstar) and the highest average engagement score (1,116.59). On the surface this looks like a win. But Prime Video also has the lowest average rating (7.49) and the lowest engagement-to-popularity efficiency ratio of the three platforms:

| Platform    | Total Titles | Avg Rating | Avg Engagement | Efficiency Ratio |
| ----------- | ------------ | ---------- | -------------- | ---------------- |
| Netflix     | 824          | 7.53       | 1,023.76       | **0.727** (best) |
| Hotstar     | 824          | 7.44       | 1,073.65       | 0.705            |
| Prime Video | 852          | 7.49       | 1,116.59       | 0.664 (worst)    |

_Efficiency ratio = avg popularity ÷ avg engagement — a custom metric measuring how well engagement converts into popularity._

The pattern holds up under a boxplot view of engagement distribution as well: Prime Video's engagement scores are not just higher on average, they're far more _volatile_ — a visibly taller box and longer whiskers than Netflix or Hotstar, meaning its content swings between huge hits and largely-ignored titles rather than performing consistently.

**Conclusion:** Netflix's strategy — fewer titles, more consistent engagement, highest conversion efficiency — produces a tighter, higher-quality content library. Prime Video's volume-and-engagement-first approach generates more raw activity but doesn't translate proportionally into popularity or rating. Hotstar sits in between on every metric, the least differentiated of the three.

---

## 2. Content Quality vs. Popularity

The most counterintuitive finding in the entire project: **rating and popularity are almost statistically unrelated.**

The correlation between `rating` and `popularity_score` across all 2,500 titles is **r = 0.18** — a weak relationship by any standard. The correlation heatmap below confirms this isn't a one-off: rating and weighted*rating form their own isolated cluster, almost entirely decoupled from the popularity/engagement/trending metrics, which instead correlate strongly with \_each other* (votes ↔ popularity: 0.97, popularity ↔ trending: 0.97).

In other words, this dataset contains two largely independent signals: **how good something is**, and **how much attention it gets** — and one barely predicts the other.

But the relationship isn't _nothing_. Plotting rating against popularity reveals a **ceiling effect**: at a rating of 5.0, no title exceeds roughly 1,000 popularity points. At ratings of 9.0+, the achievable ceiling rises to nearly 1,800. Every rating band still contains plenty of low-popularity titles — quality doesn't guarantee an audience — but quality appears to raise the _maximum possible_ popularity a title can reach.

**Conclusion:** Rating functions less like a driver of popularity and more like a ceiling-setter. High-quality content isn't guaranteed an audience, but it unlocks a higher audience ceiling than mediocre content could ever reach. This nuance — weak average correlation, real ceiling effect — would be invisible if we'd only reported the 0.18 correlation number on its own.

---

## 3. Genre Landscape

Across all 7 genres (Drama, Sci-Fi, Crime, Action, Comedy, Fantasy, Thriller), two patterns stood out — one expected, one not.

**Expected:** Comedy is the most popular genre by average popularity score (787.6), despite being only the 5th largest genre by volume (351 titles). Platforms aren't producing the most popular genre in the highest quantity.

**Unexpected:** genre vote share is almost perfectly _even_ — the opposite of a Pareto (80/20) distribution. Ranking genres by total votes and tracking cumulative share shows each genre contributing close to its proportional 14.3% share, with the largest (Sci-Fi, 14.9%) barely ahead of the smallest:

| Genre    | Total Votes | Cumulative % |
| -------- | ----------- | ------------ |
| Sci-Fi   | 37.4M       | 14.9%        |
| Comedy   | 37.0M       | 29.6%        |
| Drama    | 36.4M       | 44.1%        |
| Action   | 36.0M       | 58.4%        |
| Crime    | 36.0M       | 72.7%        |
| Fantasy  | 35.3M       | 86.8%        |
| Thriller | 33.2M       | 100.0%       |

No genre commands disproportionate audience attention — a flat curve rather than a small number of genres dominating engagement.

On quality consistency, Sci-Fi and Action have the tightest interquartile range (IQR) in ratings — meaning their titles are the most _reliably_ rated, with the least variation between a typical good and bad title. Crime has the widest spread, making it the least predictable genre in terms of quality.

**Conclusion:** Genre performance in this dataset is structurally flat — no genre dominates volume, votes, or quality variance by a wide margin. The exception is Comedy's popularity lead, which appears to be a genuine audience preference rather than a function of supply.

---

## 4. Time Trends (2018-2024)

Content volume has stayed remarkably stable year over year (240-272 titles annually), but **quality has not moved in a straight line.**

Average rating climbed steadily from 2018 (7.47) through 2021 (7.51), then reversed for two consecutive years — dropping to 7.47 in 2022 and 7.43 in 2023, a combined decline of 0.08. The drop coincided with 2022 also being the lowest-volume year (240 titles), suggesting a possible production slowdown that fed into a quality dip the following year.

2024 then produced the sharpest single-year movement in the dataset in either direction: average rating jumped +0.10 to 7.53 — an all-time high — while volume simultaneously hit its own all-time high of 272 titles.

| Year | Total Titles | Avg Rating | YoY Rating Change |
| ---- | ------------ | ---------- | ----------------- |
| 2021 | 257          | 7.51       | +0.02             |
| 2022 | 240          | 7.47       | −0.04             |
| 2023 | 248          | 7.43       | −0.04             |
| 2024 | 272          | 7.53       | **+0.10**         |

**Conclusion:** the 2022-2023 window represents a genuine two-year quality dip, not noise — and the 2024 recovery is unusual in that it improved volume and quality at the same time, rather than trading one for the other.

---

## Methodology Notes

- All SQL analysis was run against a SQLite database built from the source CSV (2,500 rows, 19 columns, zero missing values)
- Key aggregations were independently reproduced in pandas to cross-validate SQL output — every cross-check matched exactly
- Correlation values use Pearson's r; this measures linear relationships only, which is part of why the rating-popularity ceiling effect required visual inspection (a scatter plot) rather than the correlation coefficient alone to detect
- The Power BI dashboard's genre and yearly-trend visuals were deliberately built to aggregate live from row-level data (not from the pre-aggregated summary CSVs) so that all visuals respond correctly to slicers — a modeling decision made after diagnosing a filter-propagation issue during development

---

## Visual Evidence

**Correlation structure across all numeric metrics:**
![Correlation Heatmap](./charts/chart8_correlation_heatmap.png)

**Rating vs. popularity, showing the ceiling effect:**
![Rating vs Popularity](./charts/chart7_rating_vs_popularity.png)

**Platform engagement distribution, showing Prime Video's volatility:**
![Platform Engagement](./charts/chart6_platform_engagement.png)
