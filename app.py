import streamlit as st
import pandas as pd
from src.data_loader import load_data
from src.clean import clean_netflix
from src.eda import basic_stats
from src.visuals import NetflixVisuals
from src.recommended import recommend_titles
import os

# --- Load and clean data ---
DATA_FILE = "data/netflix_titles.csv"
OUTPUT_DIR = "outputs/plots"
os.makedirs(OUTPUT_DIR, exist_ok=True)

@st.cache_data
def load_clean_data():
    df = clean_netflix(load_data(DATA_FILE))
    return df

df = load_clean_data()

st.title("🎬 Netflix Data Explorer")

# --- Tabs for different sections ---
tab1, tab2, tab3 = st.tabs(["Stats", "Visuals", "Search"])

# --- Tab 1: Stats ---
with tab1:
    st.header("📊 Basic Statistics")
    st.write("Total Titles:", len(df))
    st.write("Movies vs TV Shows")
    st.bar_chart(df['type'].value_counts())

    st.write("Top Ratings")
    st.bar_chart(df['rating'].value_counts().head(10))

    st.write("Top Countries by Titles")
    countries = df['country'].replace("Unknown", pd.NA).dropna().str.split(',').explode().str.strip()
    st.bar_chart(countries.value_counts().head(10))

# --- Tab 2: Visuals ---
with tab2:
    st.header("📈 Visualizations")
    nv = NetflixVisuals(DATA_FILE, OUTPUT_DIR)
    nv.prepare_data()

    st.subheader("Top Genres")
    nv.top_genres_plot()
    st.image(f"{OUTPUT_DIR}/top_genres.png")

    st.subheader("Top Directors")
    nv.top_directors()
    st.image(f"{OUTPUT_DIR}/top_directors.png")

    st.subheader("Trend over Years")
    nv.trend_over_years()
    st.image(f"{OUTPUT_DIR}/trend_over_years.png")

    st.subheader("Movies vs TV Shows")
    nv.movies_vs_tv()
    st.image(f"{OUTPUT_DIR}/movies_vs_tv.png")

# --- Tab 3: Search ---
with tab3:
    st.header("🔍 Search Titles")
    keyword = st.text_input("Enter keyword (e.g., love, action):")
    top_n = st.slider("Number of results:", 1, 20, 5)
    if keyword:
        results = recommend_titles(keyword, df, top_n=top_n)
        st.write(results)
