import sqlite3
import pandas as pd

conn = sqlite3.connect("ott_movies.db")


def run_query(title, sql):
    print(f"\n{'='*55}")
    print(f" {title}")
    print(f"{'='*55}")
    df = pd.read_sql_query(sql, conn)
    print(df.to_string(index=False))
    return df


# Query 9
# df_q9 = run_query(
#     "Q9 · Top 3 Rated Titles per Platform",
#     """
#     WITH ranked_titles AS (
#         SELECT
#             platform,
#             title,
#             genre,
#             rating,
#             votes,
#             ROW_NUMBER() OVER (
#                 PARTITION BY platform
#                 ORDER BY rating DESC, votes DESC
#             ) AS rnk
#         FROM movies
#     )
#     SELECT platform, title, genre, rating, votes
#     FROM ranked_titles
#     WHERE rnk <= 3
#     ORDER BY platform, rnk;
# """,
# )

# Query 10
# df_q10 = run_query(
#     "Q10 · Year-over-Year Rating Change",
#     """
#     WITH yearly_avg AS (
#         SELECT
#             release_year,
#             ROUND(AVG(rating), 2) AS avg_rating,
#             COUNT(*) AS total_titles
#         FROM movies
#         WHERE release_year >= 2018
#         GROUP BY release_year
#     )
#     SELECT
#         release_year,
#         avg_rating,
#         total_titles,
#         LAG(avg_rating) OVER (ORDER BY release_year) AS prev_year_rating,
#         ROUND(avg_rating - LAG(avg_rating) OVER (ORDER BY release_year), 2) AS yoy_change
#     FROM yearly_avg
#     ORDER BY release_year;
# """,
# )

# Query 11
# df_q11 = run_query(
#     "Q11 · Genre Vote Share with Running Total",
#     """
#     WITH genre_votes AS (
#         SELECT
#             genre,
#             SUM(votes) AS total_votes,
#             COUNT(*) AS total_titles
#         FROM movies
#         GROUP BY genre
#     )
#     SELECT
#         genre,
#         total_votes,
#         total_titles,
#         RANK() OVER (ORDER BY total_votes DESC) AS vote_rank,
#         SUM(total_votes) OVER (ORDER BY total_votes DESC) AS running_total,
#         ROUND(
#             SUM(total_votes) OVER (ORDER BY total_votes DESC) * 100.0
#             / SUM(total_votes) OVER (), 1
#         ) AS cumulative_pct
#     FROM genre_votes
#     ORDER BY vote_rank;
# """,
# )

# Query 12
# df_q12 = run_query(
#     "Q12 · Platform vs Overall Average Benchmark",
#     """
#     WITH platform_avg AS (
#         SELECT
#             platform,
#             ROUND(AVG(rating), 2) AS platform_avg_rating,
#             COUNT(*) AS total_titles
#         FROM movies
#         GROUP BY platform
#     ),
#     overall AS (
#         SELECT ROUND(AVG(rating), 2) AS overall_avg_rating
#         FROM movies
#     )
#     SELECT
#         p.platform,
#         p.platform_avg_rating,
#         o.overall_avg_rating,
#         ROUND(p.platform_avg_rating - o.overall_avg_rating, 2) AS variance_from_avg,
#         p.total_titles
#     FROM platform_avg p
#     CROSS JOIN overall o
#     ORDER BY variance_from_avg DESC;
# """,
# )

# Query 13
# df_q13 = run_query(
#     "Q13 · Engagement-to-Popularity Efficiency",
#     """
#     WITH platform_metrics AS (
#         SELECT
#             platform,
#             ROUND(AVG(engagement_score), 2) AS avg_engagement,
#             ROUND(AVG(popularity_score), 2) AS avg_popularity,
#             COUNT(*) AS total_titles
#         FROM movies
#         GROUP BY platform
#     )
#     SELECT
#         platform,
#         avg_engagement,
#         avg_popularity,
#         ROUND(avg_popularity / avg_engagement, 3) AS efficiency_ratio,
#         RANK() OVER (ORDER BY avg_popularity / avg_engagement DESC) AS efficiency_rank
#     FROM platform_metrics
#     ORDER BY efficiency_rank;
# """,
# )

# ── Build Power BI Summary Tables ─────────

# Loading the cleaned dataset into a DataFrame
df_clean = pd.read_csv("ott_movies_cleaned.csv")

# Summary Table 1: Platform performance
platform_summary = (
    df_clean.groupby("platform")
    .agg(
        total_titles=("title", "count"),
        avg_rating=("rating", "mean"),
        avg_weighted_rating=("weighted_rating", "mean"),
        avg_engagement=("engagement_score", "mean"),
        avg_popularity=("popularity_score", "mean"),
        avg_trending=("trending_score", "mean"),
    )
    .round(2)
    .reset_index()
)

platform_summary["efficiency_ratio"] = round(
    platform_summary["avg_popularity"] / platform_summary["avg_engagement"], 3
)

# Summary Table 2: Genre performance
genre_summary = (
    df_clean.groupby("genre")
    .agg(
        total_titles=("title", "count"),
        avg_rating=("rating", "mean"),
        avg_popularity=("popularity_score", "mean"),
        total_votes=("votes", "sum"),
    )
    .round(2)
    .reset_index()
)

# Summary Table 3: Yearly trend
yearly_summary = (
    df_clean[df_clean["release_year"] >= 2018]
    .groupby("release_year")
    .agg(
        total_titles=("title", "count"),
        avg_rating=("rating", "mean"),
        avg_popularity=("popularity_score", "mean"),
    )
    .round(2)
    .reset_index()
)

# Export all 3 as separate CSVs for Power BI
platform_summary.to_csv("summary_platform.csv", index=False)
genre_summary.to_csv("summary_genre.csv", index=False)
yearly_summary.to_csv("summary_yearly.csv", index=False)

print("Platform Summary:\n", platform_summary.to_string(index=False), "\n")
print("Genre Summary:\n", genre_summary.to_string(index=False), "\n")
print("Yearly Summary:\n", yearly_summary.to_string(index=False))
print("\nAll 3 summary tables exported for Power BI.")

conn.close()
