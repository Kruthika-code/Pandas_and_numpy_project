Project Name: movie_ratings_streaming_analyzer.py
(Movie Ratings & Streaming Platform Analyzer Using Pandas)

The Problem (Question):
You are analyzing a catalog of 6 movies across different streaming platforms
and genres. Using Pandas, write a Python program that:

1. Creates a DataFrame with columns: Movie_ID, Title, Genre, Platform,
   Rating (out of 10), and Views_M (views in millions).
2. Creates a new column called Weighted_Score (Rating * Views_M) to measure
   overall popularity and quality combined.
3. Filters and displays only the Top-Rated Movies (Rating >= 8.5).
4. Groups by Platform to calculate Total_Movies, Total_Views_M, and Avg_Rating,
   sorted by Total_Views_M from highest to lowest.
5. Groups by Genre to find the average rating per genre and identifies the
   single highest-scoring movie by Weighted_Score.

import pandas as pd

# 1. Streaming catalog dataset
data = {
    "Movie_ID": [1, 2, 3, 4, 5, 6],
    "Title": ["Inception", "Interstellar", "The Matrix", "Parasite", "Dune", "Spirited Away"],
    "Genre": ["Sci-Fi", "Sci-Fi", "Sci-Fi", "Thriller", "Sci-Fi", "Animation"],
    "Platform": ["Netflix", "Prime", "Netflix", "Hulu", "Max", "Max"],
    "Rating": [8.8, 8.7, 8.7, 8.5, 8.0, 8.6],
    "Views_M": [120, 95, 110, 60, 85, 75]
}

df = pd.DataFrame(data)

# 2. Calculate Weighted_Score (Rating * Views in Millions)
df["Weighted_Score"] = df["Rating"] * df["Views_M"]

# 3. Filter top-rated movies (Rating >= 8.5)
top_rated = df[df["Rating"] >= 8.5].sort_values(by="Rating", ascending=False)

# 4. Platform summary sorted by Total_Views_M (highest to lowest)
platform_summary = df.groupby("Platform").agg(
    Total_Movies=("Movie_ID", "count"),
    Total_Views_M=("Views_M", "sum"),
    Avg_Rating=("Rating", "mean")
).sort_values(by="Total_Views_M", ascending=False).reset_index()

# 5. Genre average rating & top movie overall
genre_summary = df.groupby("Genre")["Rating"].mean().reset_index(name="Avg_Rating")
top_movie = df.loc[df["Weighted_Score"].idxmax()]

# Display Results
print("=== Top-Rated Movies (Rating >= 8.5) ===")
print(top_rated[["Title", "Genre", "Platform", "Rating", "Views_M", "Weighted_Score"]].to_string(index=False))

print("\n=== Platform Summary ===")
print(platform_summary.to_string(index=False))

print("\n=== Average Rating by Genre ===")
print(genre_summary.to_string(index=False))

Expected Output (How It Runs):
=== Top-Rated Movies (Rating >= 8.5) ===
        Title     Genre Platform  Rating  Views_M  Weighted_Score
    Inception    Sci-Fi  Netflix     8.8      120          1056.0
 Interstellar    Sci-Fi    Prime     8.7       95           826.5
   The Matrix    Sci-Fi  Netflix     8.7      110           957.0
Spirited Away Animation      Max     8.6       75           645.0
     Parasite  Thriller     Hulu     8.5       60           510.0

=== Platform Summary ===
Platform  Total_Movies  Total_Views_M  Avg_Rating
 Netflix             2            230        8.75
     Max             2            160        8.30
   Prime             1             95        8.70
    Hulu             1             60        8.50

=== Average Rating by Genre ===
    Genre  Avg_Rating
Animation        8.60
   Sci-Fi        8.55
 Thriller        8.50

Top Movie by Weighted Score: Inception (Netflix) - Score: 1056.0

print(f"\nTop Movie by Weighted Score: {top_movie['Title']} "
      f"({top_movie['Platform']}) - Score: {top_movie['Weighted_Score']:.1f}")
