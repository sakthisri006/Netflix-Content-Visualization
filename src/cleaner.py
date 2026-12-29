import pandas as pd


def load_and_clean_netflix(csv_path: str) -> pd.DataFrame:
    """Clean raw Netflix catalog data and extract date and duration fields."""
    df = pd.read_csv(csv_path)
    df = df.drop_duplicates(subset=["title", "type"]).copy()

    # Fill missing metadata cleanly without fabricating numeric values
    df["director"] = df["director"].fillna("Not Specified")
    df["cast"] = df["cast"].fillna("Not Specified")
    df["country"] = df["country"].fillna("Unknown")
    df["rating"] = df["rating"].fillna("Not Rated")
    df["duration"] = df["duration"].fillna("0 min")

    # Parse date_added into datetime and extract year/month
    df["date_added"] = pd.to_datetime(df["date_added"].astype(str).str.strip(), errors="coerce")
    df["year_added"] = df["date_added"].dt.year
    df["month_added"] = df["date_added"].dt.month_name()

    # Extract numeric duration (minutes for Movies, seasons for TV Shows)
    df["duration_value"] = (
        df["duration"].astype(str).str.extract(r"(\d+)")[0].fillna(0).astype(int)
    )

    return df


def explode_multi_value_column(df: pd.DataFrame, column: str) -> pd.Series:
    """Split comma-separated values (e.g., genres or countries) and return frequency counts."""
    series = (
        df[column]
        .dropna()
        .astype(str)
        .str.split(",")
        .explode()
        .str.strip()
    )
    series = series[(series != "") & (series != "Unknown")]
    return series.value_counts()
