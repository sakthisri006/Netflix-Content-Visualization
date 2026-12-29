import os
import sys
import pandas as pd
import plotly.express as px
import streamlit as st

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.cleaner import load_and_clean_netflix, explode_multi_value_column

st.set_page_config(page_title="Netflix Content Visualization", layout="wide")
st.title("Netflix Content Catalog Visualization Dashboard")
st.caption("Interactive exploratory analysis of Movies, TV Shows, Genres, Countries, and Release Trends")

uploaded_file = st.sidebar.file_uploader("Upload full Kaggle netflix_titles.csv (optional)", type=["csv"])
if uploaded_file is not None:
    df = load_and_clean_netflix(uploaded_file)
else:
    df = load_and_clean_netflix("data/netflix_titles.csv")

# Sidebar filters
selected_types = st.sidebar.multiselect(
    "Content Format", options=df["type"].unique().tolist(), default=df["type"].unique().tolist()
)
min_year, max_year = int(df["release_year"].min()), int(df["release_year"].max())
year_range = st.sidebar.slider("Release Year Range", min_year, max_year, (min_year, max_year))

filtered_df = df[
    (df["type"].isin(selected_types))
    & (df["release_year"] >= year_range[0])
    & (df["release_year"] <= year_range[1])
]

# KPI Summary Row
k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Titles", len(filtered_df))
k2.metric("Movies", int((filtered_df["type"] == "Movie").sum()))
k3.metric("TV Shows", int((filtered_df["type"] == "TV Show").sum()))
k4.metric("Unique Ratings", filtered_df["rating"].nunique())

st.divider()

# Row 1: Format Pie Chart & Release Year Trend
c1, c2 = st.columns(2)
with c1:
    fig_type = px.pie(
        filtered_df,
        names="type",
        title="Movies vs. TV Shows Distribution",
        hole=0.45,
        color="type",
        color_discrete_map={"Movie": "#E50914", "TV Show": "#221F1F"},
    )
    st.plotly_chart(fig_type, use_container_width=True)

with c2:
    yearly = filtered_df.groupby(["release_year", "type"]).size().reset_index(name="count")
    fig_year = px.bar(
        yearly,
        x="release_year",
        y="count",
        color="type",
        title="Content Releases Over Time",
        color_discrete_map={"Movie": "#E50914", "TV Show": "#564D4D"},
    )
    st.plotly_chart(fig_year, use_container_width=True)

# Row 2: Top Countries & Top Genres
c3, c4 = st.columns(2)
with c3:
    top_countries = explode_multi_value_column(filtered_df, "country").head(10).reset_index()
    top_countries.columns = ["Country", "Titles"]
    fig_country = px.bar(
        top_countries,
        x="Titles",
        y="Country",
        orientation="h",
        title="Top Content-Producing Countries",
        color_discrete_sequence=["#E50914"],
    )
    fig_country.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig_country, use_container_width=True)

with c4:
    top_genres = explode_multi_value_column(filtered_df, "listed_in").head(10).reset_index()
    top_genres.columns = ["Genre", "Titles"]
    fig_genre = px.bar(
        top_genres,
        x="Titles",
        y="Genre",
        orientation="h",
        title="Top Genres in Catalog",
        color_discrete_sequence=["#B81D24"],
    )
    fig_genre.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig_genre, use_container_width=True)

st.subheader("Filtered Catalog Explorer")
st.dataframe(filtered_df[["title", "type", "country", "release_year", "rating", "duration", "listed_in"]])
