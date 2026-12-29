import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from src.cleaner import explode_multi_value_column


def create_netflix_visual_report(
    df: pd.DataFrame, output_path: str = "outputs/netflix_catalog_dashboard.png"
):
    """Generate and save a 4-panel visual analysis of the Netflix content library."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.style.use("seaborn-v0_8-whitegrid")

    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle("Netflix Content Catalog Visualization", fontsize=16, fontweight="bold", y=0.98)

    # Panel 1: Movies vs. TV Shows Split (Donut Chart)
    type_counts = df["type"].value_counts()
    colors = ["#E50914", "#221F1F"]  # Netflix Red & Charcoal
    wedges, texts, autotexts = axes[0, 0].pie(
        type_counts.values,
        labels=type_counts.index,
        autopct="%1.1f%%",
        startangle=140,
        colors=colors,
        pctdistance=0.78,
        textprops={"fontsize": 11, "fontweight": "bold"},
    )
    for autotext in autotexts:
        autotext.set_color("white")
    centre_circle = plt.Circle((0, 0), 0.55, fc="white")
    axes[0, 0].add_artist(centre_circle)
    axes[0, 0].set_title("Movies vs. TV Shows Share", fontsize=13, fontweight="bold")

    # Panel 2: Top 8 Producing Countries
    top_countries = explode_multi_value_column(df, "country").head(8)
    sns.barplot(
        x=top_countries.values,
        y=top_countries.index,
        hue=top_countries.index,
        palette="Reds_r",
        legend=False,
        ax=axes[0, 1],
    )
    axes[0, 1].set_title("Top Content-Producing Countries", fontsize=13, fontweight="bold")
    axes[0, 1].set_xlabel("Number of Titles")
    axes[0, 1].set_ylabel("")

    # Panel 3: Top 8 Genres
    top_genres = explode_multi_value_column(df, "listed_in").head(8)
    sns.barplot(
        x=top_genres.values,
        y=top_genres.index,
        hue=top_genres.index,
        palette="flare",
        legend=False,
        ax=axes[1, 0],
    )
    axes[1, 0].set_title("Most Popular Genres on Netflix", fontsize=13, fontweight="bold")
    axes[1, 0].set_xlabel("Number of Titles")
    axes[1, 0].set_ylabel("")

    # Panel 4: Content Maturity Ratings by Type
    rating_order = df["rating"].value_counts().index
    sns.countplot(
        data=df,
        x="rating",
        hue="type",
        order=rating_order,
        palette={"Movie": "#E50914", "TV Show": "#564D4D"},
        ax=axes[1, 1],
    )
    axes[1, 1].set_title("Content Ratings Breakdown", fontsize=13, fontweight="bold")
    axes[1, 1].set_xlabel("Maturity Rating")
    axes[1, 1].set_ylabel("Count")
    axes[1, 1].legend(title="Format")

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig(output_path, dpi=300)
    print(f"Dashboard image saved successfully to '{output_path}'")
    plt.close()
