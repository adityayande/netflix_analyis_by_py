import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load Data
df = pd.read_csv("netflix_titles.csv")

# 2. Basic Info
print(df.info())

# 3. Data Cleaning
df = df.dropna(subset=['type', 'release_year', 'rating', 'country'])

# 4. Movies vs TV Shows
type_counts = df['type'].value_counts()

plt.figure(figsize=(6,4))
plt.bar(type_counts.index, type_counts.values)
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("output/movies_vs_tvshows.png")
plt.show()

# 5. Release Year Trend
yearly = df['release_year'].value_counts().sort_index()

plt.figure(figsize=(8,4))
plt.plot(yearly.index, yearly.values)
plt.title("Netflix Content Release Trend")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.savefig("output/yearly_trend.png")
plt.show()

# 6. Country-wise Analysis
top_countries = df['country'].value_counts().head(10)
print("Top 10 Countries:\n", top_countries)

# 7. Ratings Distribution
print("\nRatings Distribution:\n", df['rating'].value_counts())
