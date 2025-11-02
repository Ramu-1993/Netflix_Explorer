# src/recommend.py
import pandas as pd
from src.data_loader import load_data
from src.clean import clean_netflix

def recommend_titles(keyword: str, df: pd.DataFrame, top_n: int = 5, columns=None):
    """Search in description, title, and genres. Case-insensitive."""
    if columns is None:
        columns = ['title', 'description', 'listed_in']
    kw = str(keyword).strip()
    mask = pd.Series(False, index=df.index)
    for col in columns:
        if col in df.columns:
            mask = mask | df[col].astype(str).str.contains(kw, case=False, na=False)
    result = df[mask].copy()
    # optionally sort by year_added so recent appear first (if available)
    if 'year_added' in df.columns:
        result = result.sort_values(by='year_added', ascending=False)
    return result[['title','type','year_added','rating']].head(top_n)

if __name__ == "__main__":
    df = load_data("C:/Users/ramum/PyProjects/NetFlix_Explorer/data/netflix_titles.csv")
    df = clean_netflix(df)
    # example
    print(recommend_titles("love", df, top_n=5))
    # simple interactive:
    while True:
        kw = input("Keyword to search (or q to quit): ").strip()
        if kw.lower() in ('q','quit','exit'):
            break
        print(recommend_titles(kw, df, top_n=10).to_string(index=False))
