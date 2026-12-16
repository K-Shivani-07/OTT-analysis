import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Setup & First Look
sns.set_theme(style="darkgrid")
plt.rcParams["figure.figsize"] = (10, 5)
plt.rcParams["axes.titlesize"] = 14
plt.rcParams["axes.titleweight"] = "bold"

df = pd.read_csv("ott_movies_clean_unique.csv")

# print("Shape:", df.shape)
# print("\nColumns Types:\n", df.dtypes)
# print("\nMissing Values:\n", df.isnull().sum())
# print(
#     "\nBasic Stats:\n",
#     df[
#         ["rating", "votes", "popularity_score", "engagement_score", "trending_score"]
#     ].describe(),
# )

# ── Cleaning & Validation ─────────────────

# Check duration — movies vs series mixed together
# print("Duration stats by type:")
# print(df.groupby("type")["duration_minutes"].describe())

# Check for duplicate titles
# dupes = df[df.duplicated(subset="title", keep=False)]
# print(f"\nDuplicate titles: {len(dupes)}")

# Check unique values in categorical columns
# for col in ["type", "genre", "platform", "country", "language"]:
#     print(f"\n{col} → {df[col].nunique()} unique: {df[col].unique()}")

# Drop columns we won't need for analysis or Power BI
cols_to_drop = ["content_id", "tags", "combined_features", "description", "poster_url"]
df_clean = df.drop(columns=cols_to_drop)

# print(f"\nCleaned shape: {df_clean.shape}")
# print(f"Remaining columns: {list(df_clean.columns)}")

# Export cleaned dataset for Power BI
# df_clean.to_csv("ott_movies_cleaned.csv", index=False)
# print("Cleaned file saved as ott_movies_cleaned.csv")

# ── Chart 1 · Rating Distribution ───────────────────
# fig, ax = plt.subplots()

# sns.histplot(data=df_clean, x="rating", bins=20, kde=True, color="steelblue", ax=ax)

# ax.set_title("Distribution of Content Ratings")
# ax.set_xlabel("Rating (out of 10)")
# ax.set_ylabel("Number of Titles")
# ax.axvline(
#     df_clean["rating"].mean(),
#     color="red",
#     linestyle="--",
#     label=f'Mean: {df_clean["rating"].mean():.2f}',
# )
# ax.legend()

# plt.tight_layout()
# plt.savefig("chart1_rating_distribution.png", dpi=150)
# plt.show()
# print("Chart 1 saved.")

# ── Chart 2 · Content Count by Platform ─────────────
# fig, ax = plt.subplots()

# platform_counts = df_clean["platform"].value_counts().reset_index()
# platform_counts.columns = ["platform", "count"]

# palette = {"Netflix": "#E50914", "Hotstar": "#00A8E1", "Prime Video": "#1DB954"}

# sns.barplot(data=platform_counts, x="platform", y="count", palette=palette, ax=ax)

# Add value labels on top of each bar
# for bar in ax.patches:
#     ax.text(
#         bar.get_x() + bar.get_width() / 2,
#         bar.get_height() + 5,
#         f"{int(bar.get_height())}",
#         ha="center",
#         va="bottom",
#         fontweight="bold",
#     )

# ax.set_title("Total Content Count by Platform")
# ax.set_xlabel("Platform")
# ax.set_ylabel("Number of Titles")
# ax.set_ylim(0, 950)

# plt.tight_layout()
# plt.savefig("chart2_platform_content.png", dpi=150)
# plt.show()
# print("Chart 2 saved.")

# ── Chart 3 · Genre Popularity ───────────────────────
# fig, ax = plt.subplots()

# genre_pop = df_clean.groupby("genre")["popularity_score"].mean().sort_values()

# colors = ["#d9534f" if v == genre_pop.max() else "steelblue" for v in genre_pop.values]

# ax.barh(genre_pop.index, genre_pop.values, color=colors)

# for i, (val, name) in enumerate(zip(genre_pop.values, genre_pop.index)):
#     ax.text(val + 5, i, f"{val:.2f}", va="center", fontweight="bold")

# ax.set_title("Average Popularity Score by Genre")
# ax.set_xlabel("Average Popularity Score")
# ax.set_ylabel("Genre")
# ax.set_xlim(0, 900)

# plt.tight_layout()
# plt.savefig("chart3_genre_popularity.png", dpi=150)
# plt.show()
# print("Chart 3 saved.")

# ── Chart 4 · Rating by Genre Boxplot ───────────────
# fig, ax = plt.subplots()

# genre_order = (
#     df_clean.groupby("genre")["rating"].median().sort_values(ascending=False).index
# )
# iqr = df_clean.groupby("genre")["rating"].apply(
#     lambda x: x.quantile(0.75) - x.quantile(0.25)
# )

# sns.boxplot(
#     data=df_clean, x="genre", y="rating", order=genre_order, palette="coolwarm", ax=ax
# )

# for i, genre in enumerate(genre_order):
#     top_whisker = df_clean[df_clean["genre"] == genre]["rating"].max()
#     ax.text(
#         i,
#         top_whisker + 0.1,
#         f"IQR={iqr[genre]:.2f}",
#         ha="center",
#         va="bottom",
#         fontsize=9,
#         color="black",
#     )

# ax.set_title("Rating Distribution by Genre")
# ax.set_xlabel("Genre")
# ax.set_ylabel("Rating (out of 10)")
# ax.tick_params(axis="x", rotation=15)

# plt.tight_layout()
# plt.savefig("chart4_rating_by_genre.png", dpi=150)
# plt.show()
# print("Chart 4 saved.")

# ── Chart 5 · Yearly Content Trend ──────────────────
# fig, ax = plt.subplots()

# yearly = (
#     df_clean[df_clean["release_year"] >= 2018]
#     .groupby("release_year")
#     .agg(total_titles=("title", "count"), avg_rating=("rating", "mean"))
#     .reset_index()
# )

# color_bar = "steelblue"
# color_line = "#E50914"

# bars = ax.bar(
#     yearly["release_year"],
#     yearly["total_titles"],
#     color=color_bar,
#     alpha=0.7,
#     label="Total Titles",
# )

# ax2 = ax.twinx()
# ax2.plot(
#     yearly["release_year"],
#     yearly["avg_rating"],
#     color=color_line,
#     marker="o",
#     linewidth=2.5,
#     markersize=7,
#     label="Avg Rating",
# )

# ax.set_title("Yearly Content Volume vs Average Rating (2018-2024)")
# ax.set_xlabel("Release Year")
# ax.set_ylabel("Number of Titles", color=color_bar)
# ax2.set_ylabel("Average Rating", color=color_line)
# ax.set_xticks(yearly["release_year"])

# lines1, labels1 = ax.get_legend_handles_labels()
# lines2, labels2 = ax2.get_legend_handles_labels()
# ax.legend(lines1 + lines2, labels1 + labels2, loc="upper left")

# plt.tight_layout()
# plt.savefig("chart5_yearly_trend.png", dpi=150)
# plt.show()
# print("Chart 5 saved.")

# ── Chart 6 · Platform Engagement Boxplot ───────────
# fig, ax = plt.subplots()

# platform_order = (
#     df_clean.groupby("platform")["engagement_score"]
#     .median()
#     .sort_values(ascending=False)
#     .index
# )

# sns.boxplot(
#     data=df_clean,
#     x="platform",
#     y="engagement_score",
#     order=platform_order,
#     palette=["#00A8E1", "#E50914", "#1DB954"],
#     ax=ax,
# )

# medians = df_clean.groupby("platform")["engagement_score"].median()
# for i, platform in enumerate(platform_order):
#     ax.text(
#         i,
#         medians[platform] + 20,
#         f"Median: {medians[platform]:.0f}",
#         ha="center",
#         va="bottom",
#         fontsize=9,
#         fontweight="bold",
#         color="white",
#     )

# ax.set_title("Engagement Score Distribution by Platform")
# ax.set_xlabel("Platform")
# ax.set_ylabel("Engagement Score")

# plt.tight_layout()
# plt.savefig("chart6_platform_engagement.png", dpi=150)
# plt.show()
# print("Chart 6 saved.")

# ── Chart 7 · Rating vs Popularity Scatter ──────────
# fig, ax = plt.subplots()

# sns.scatterplot(
#     data=df_clean,
#     x="rating",
#     y="popularity_score",
#     hue="platform",
#     palette=["#E50914", "#00A8E1", "#1DB954"],
#     alpha=0.6,
#     s=40,
#     ax=ax,
# )

# corr = df_clean["rating"].corr(df_clean["popularity_score"])

# ax.set_title(f"Rating vs Popularity Score (Correlation: {corr:.2f})")
# ax.set_xlabel("Rating")
# ax.set_ylabel("Popularity")
# ax.legend(title="Platform", loc="upper left")

# plt.tight_layout()
# plt.savefig("char7_rating_vs_popularity.png", dpi=150)
# plt.show()
# print("Chart 7 saved.")

# ── Chart 8 · Correlation Heatmap ───────────────────
fig, ax = plt.subplots(figsize=(9, 7))

numeric_cols = [
    "rating",
    "votes",
    "weighted_rating",
    "engagement_score",
    "popularity_score",
    "trending_score",
]

corr_matrix = df_clean[numeric_cols].corr()

sns.heatmap(
    corr_matrix,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    center=0,
    square=True,
    linewidths=0.5,
    ax=ax,
)

ax.set_title("Correlation Heatmap - Key Metrics")

plt.tight_layout()
plt.savefig("chart8_correlation_heatmap.png", dpi=150)
plt.show()
print("Chart 8 saved.")
