# src/clean.py
import pandas as pd

def clean_netflix(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Standardize column names (strip)
    df.columns = [c.strip() for c in df.columns]

    # Remove full-duplicate rows
    df = df.drop_duplicates()

    # Fill basic missing values
    for col in ['director','cast','country','rating','date_added','listed_in','description']:
        if col in df.columns:
            df[col] = df[col].fillna("Unknown")

    # Parse date_added
    if 'date_added' in df.columns:
        df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
        # fallback to release_year if date_added missing:
        if 'release_year' in df.columns:
            df['year_added'] = df['date_added'].dt.year.fillna(df['release_year']).astype('Int64')
        else:
            df['year_added'] = df['date_added'].dt.year
    else:
        # if no date_added, use release_year column if available
        df['year_added'] = df['release_year'] if 'release_year' in df.columns else pd.NA

    # strip whitespace
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].str.strip()

    # create a simple genres column (list)
    if 'listed_in' in df.columns:
        df['genres'] = df['listed_in'].fillna('').str.split(',').apply(lambda lst: [g.strip() for g in lst if g.strip()])

    return df

if __name__ == "__main__":
    import sys
    df = pd.read_csv("C:/Users/ramum/PyProjects/NetFlix_Explorer/data/netflix_titles.csv", low_memory=False)
    cleaned = clean_netflix(df)
    print("After cleaning:", cleaned.shape)
    print(cleaned[['title','year_added','director','genres']].head())
