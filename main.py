from src.cleaner import load_and_clean_netflix, explode_multi_value_column
from src.charts import create_netflix_visual_report


def main():
    print("=== Netflix Content Visualization & EDA ===")
    df = load_and_clean_netflix("data/netflix_titles.csv")

    total = len(df)
    movies = (df["type"] == "Movie").sum()
    tv_shows = (df["type"] == "TV Show").sum()

    print(f"\nTotal Catalog Titles : {total}")
    print(f"Movies               : {movies} ({movies / total * 100:.1f}%)")
    print(f"TV Shows             : {tv_shows} ({tv_shows / total * 100:.1f}%)")
    print(f"Top Country          : {explode_multi_value_column(df, 'country').index[0]}")
    print(f"Top Genre            : {explode_multi_value_column(df, 'listed_in').index[0]}")
    print(f"Most Common Rating   : {df['rating'].mode()[0]}")

    create_netflix_visual_report(df, "outputs/netflix_catalog_dashboard.png")


if __name__ == "__main__":
    main()
