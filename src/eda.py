# src/eda.py
import pandas as pd
from src.data_loader import load_data
from src.clean import clean_netflix

def basic_stats(df: pd.DataFrame):
    print("Total titles:", len(df))
    if 'type' in df.columns:
        print("\nMovies vs TV Shows:")
        print(df['type'].value_counts())

    if 'year_added' in df.columns:
        # drop NA years
        print("\nTop years content was added:")
        print(df['year_added'].value_counts().head(10))

    if 'rating' in df.columns:
        print("\nMost common ratings:")
        print(df['rating'].value_counts().head(10))

    if 'country' in df.columns:
        s = df['country'].replace("Unknown", pd.NA).dropna()
        # country may contain multiple countries separated by comma:
        s = s.str.split(',').explode().str.strip()
        print("\nTop countries by title count:")
        print(s.value_counts().head(10))

if __name__ == "__main__":
    df = load_data("C:/Users/ramum/PyProjects/NetFlix_Explorer/data/netflix_titles.csv")
    df = clean_netflix(df)
    basic_stats(df)
