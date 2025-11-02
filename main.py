# main.py
from src.data_loader import load_data
from src.clean import clean_netflix
from src.eda import basic_stats
from src.visuals import NetflixVisuals
from src.recommended import recommend_titles
import os

def main():
    print("🚀 Starting Netflix Explorer...")

    # File paths
    data_file = "data/netflix_titles.csv"
    output_dir = "outputs/plots"
    os.makedirs(output_dir, exist_ok=True)

    # Step 1: Load data
    df = load_data(data_file)
    print("✅ Data loaded")

    # Step 2: Clean data
    df = clean_netflix(df)
    print("✅ Data cleaned")

    # Step 3: Run EDA (basic statistics)
    print("\n📊 Basic Analysis / EDA:")
    basic_stats(df)
    print("✅ EDA complete")

    # Step 4: Generate Visuals
    print("\n📈 Generating Visuals...")
    nv = NetflixVisuals(data_file, output_dir)
    nv.prepare_data()
    nv.top_genres_plot()
    nv.top_directors()
    nv.trend_over_years()
    nv.movies_vs_tv()
    print(f"✅ Visuals saved to {output_dir}")

    # Step 5: Sample Recommendations
    print("\n🎬 Example Recommendations for keyword='love':")
    print(recommend_titles("love", df))

    print("\n✅ Netflix Explorer finished successfully!")

if __name__ == "__main__":
    main()
