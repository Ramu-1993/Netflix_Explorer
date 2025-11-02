# src/visuals.py
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from src.clean import clean_netflix
from src.data_loader import load_data

class NetflixVisuals:
    def __init__(self, file_path: str, output_dir: str):
        self.file_path = file_path
        self.output_dir = output_dir
        self.df = None
        os.makedirs(self.output_dir, exist_ok=True)

    def prepare_data(self):
        self.df = load_data(self.file_path)
        self.df = clean_netflix(self.df)

    def top_genres_plot(self, top_n=10):
        s = self.df['listed_in'].dropna().str.split(',').explode().str.strip()
        top = s.value_counts().head(top_n)
        plt.figure(figsize=(8,6))
        top.sort_values().plot(kind='barh')
        plt.title(f"Top {top_n} Genres")
        plt.xlabel("Number of titles")
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/top_genres.png")
        plt.show()

    def top_directors(self, top_n=10):
        d = self.df['director'].fillna("Unknown").str.split(',').explode().str.strip()
        top = d.value_counts().head(top_n)
        plt.figure(figsize=(8,6))
        top.sort_values().plot(kind='barh')
        plt.title(f"Top {top_n} Directors (most titles)")
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/top_directors.png")
        plt.show()

    def trend_over_years(self):
        years = self.df['year_added'].dropna().astype(int)
        trend = years.value_counts().sort_index()
        plt.figure(figsize=(10,5))
        trend.plot(kind='line', marker='o')
        plt.title("Titles added over years")
        plt.xlabel("Year")
        plt.ylabel("Number of titles added")
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/trend_over_years.png")
        plt.show()

    def movies_vs_tv(self):
        counts = self.df['type'].value_counts()
        plt.figure(figsize=(5,4))
        sns.barplot(x=counts.index, y=counts.values)
        plt.title("Movies vs TV Shows")
        plt.ylabel("Count")
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/movies_vs_tv.png")
        plt.show()

if __name__ == "__main__":
    # Example run (standalone test)
    file_path = "C:/Users/ramum/PyProjects/NetFlix_Explorer/data/netflix_titles.csv"
    output_dir = "C:/Users/ramum/PyProjects/NetFlix_Explorer/outputs/plots"

    nv = NetflixVisuals(file_path, output_dir)
    nv.prepare_data()
    nv.top_genres_plot()
    nv.top_directors()
    nv.trend_over_years()
    nv.movies_vs_tv()
