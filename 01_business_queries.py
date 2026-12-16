# ================================================
# OTT Movies SQL Analysis
# Database: ott_movies.db
# Dataset: 2,500 titles across Netflix, Prime, Hotstar
# ================================================

import sqlite3
import pandas as pd

conn = sqlite3.connect("ott_movies.db")


def run_query(title, sql):
    print(f"\n{'='*55}")
    print(f"{title}")
    print(f"{'='*50}")
    df = pd.read_sql_query(sql, conn)
    print(df.to_string(index=False))


run_query(
    "Q1 · Content Type Split",
    """
    SELECT 
        type,
        COUNT(*) AS total_titles,
        ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM movies), 1) AS percentage
    FROM movies
    GROUP BY type
    ORDER BY total_titles DESC;
""",
)

run_query(
    "Q2 · Content Count by Platform",
    """
    SELECT
        platform,
        COUNT(*) AS total_titles,
        ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM movies), 1) AS percentage
    FROM movies
    GROUP BY platform
    ORDER BY total_titles DESC;
""",
)

run_query(
    "Q3 · Top 5 Highest Rated Titles",
    """
    SELECT
        title,
        type,
        genre,
        platform,
        rating,
        votes
    FROM movies
    ORDER BY rating DESC, votes DESC
    LIMIT 5;
""",
)

run_query(
    "Q4 · Content Count by Genre",
    """
    SELECT
        genre,
        COUNT(*) AS total_titles,
        ROUND(AVG(rating), 2) AS avg_rating,
        ROUND(AVG(popularity_score), 2) AS avg_popularity
    FROM movies
    GROUP BY genre
    ORDER BY total_titles DESC;
""",
)

run_query(
    "Q5 · Content by Country",
    """
    SELECT
        country,
        COUNT(*) AS total_titles,
        ROUND(AVG(rating), 2) AS avg_rating,
        ROUND(AVG(weighted_rating), 2) AS avg_weighted_rating
    FROM movies
    GROUP BY country
    ORDER BY total_titles DESC;
""",
)

run_query(
    "Q6 · Platform Quality Comparison",
    """
    SELECT
        platform,
        COUNT(*) AS total_titles,
        ROUND(AVG(rating), 2) AS avg_rating,
        ROUND(AVG(weighted_rating), 2) AS avg_weighted_rating,
        ROUND(AVG(engagement_score), 2) AS avg_engagement,
        ROUND(AVG(trending_score), 2) AS avg_trending
    FROM movies
    GROUP BY platform
    ORDER BY avg_weighted_rating DESC;
""",
)

run_query(
    "Q7 · Content Volume by Release Year",
    """
    SELECT
        release_year,
        COUNT(*) AS total_titles,
        ROUND(AVG(rating), 2) AS avg_rating,
        ROUND(AVG(popularity_score), 2) AS avg_popularity
    FROM movies
    WHERE release_year >= 2018
    GROUP BY release_year
    ORDER BY release_year ASC;
""",
)

run_query(
    "Q8 · Top Rated Genre per Platform",
    """
    WITH genre_platform AS (
        SELECT
            platform,
            genre,
            COUNT(*) AS total_titles,
            ROUND(AVG(rating), 2) AS avg_rating
        FROM movies
        GROUP BY platform, genre
    ),
    ranked AS (
        SELECT *,
            RANK() OVER (PARTITION BY platform ORDER BY avg_rating DESC) AS rnk
        FROM genre_platform
    )
    SELECT
        platform,
        genre,
        total_titles,
        avg_rating
    FROM ranked
    WHERE rnk = 1
    ORDER BY avg_rating DESC;
""",
)

conn.close()
