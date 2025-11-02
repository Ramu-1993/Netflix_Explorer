# src/data_loader.py
import pandas as pd
from typing import Optional

def load_data(path: str) -> pd.DataFrame:
    """Load CSV with sensible defaults and show basic info."""
    df = pd.read_csv(path, low_memory=False)
    print(f"Loaded {len(df)} rows, columns: {list(df.columns)}")
    return df



