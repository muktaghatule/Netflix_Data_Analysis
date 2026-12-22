import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create charts folder
os.makedirs("charts", exist_ok=True)

# Function to save charts
def save_chart(filename):
    plt.savefig(
        f"charts/{filename}.png",
        dpi=300,
        bbox_inches="tight"
    )
    print(f"Chart saved: {filename}.png")
    plt.show()
    plt.close()


# Load Netflix dataset
df = pd.read_csv("netflix_titles.csv")

# Display first 5 rows
print(df.head())

import pandas as pd

# Load Netflix dataset
df = pd.read_csv("netflix_titles.csv")

# Display first five rows
print(df.head())

#  Dataset information
print("\nDataset Information:")
print(df.info())

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# Column names
print("\nColumn Names:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

#  Handle missing values

df['director'] = df['director'].fillna('Unknown')

df['cast'] = df['cast'].fillna('Unknown')

df['country'] = df['country'].fillna('Unknown')
# Correct misplaced duration values in rating column
wrong_ratings = ["66 min", "74 min", "84 min"]

df.loc[df["rating"].isin(wrong_ratings), "rating"] = "Not Rated"
df['rating'] = df['rating'].fillna('Not Rated')

df['duration'] = df['duration'].fillna('Unknown')

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print(df['date_added'].isnull().sum())
df['date_added']=df['date_added'].fillna('Unkonwn')
print("\nMissing Values After Final Cleaning:")
print(df.isnull().sum())


# STEP 7: Movies vs TV Shows Analysis

print("\nMovies vs TV Shows:")

content_count = df['type'].value_counts()

print(content_count)

# Calculate percentage of each content type

content_percentage = df['type'].value_counts(normalize=True) * 100

print("\nContent Percentage:")
print(content_percentage.round(2))

# Create a bar chart

import matplotlib.pyplot as plt

content_count.plot(kind='bar')

plt.title('Netflix Movies vs TV Shows')
plt.xlabel('Content Type')
plt.ylabel('Number of Titles')
save_chart('movies_vs_tv_shows')
plt.show()
plt.close()

# Movies are 6131and tv shows are 2676
# movies percentaage is 69.62 and tv shows percentage is 30.38
# so we can say that movies are dominant content category in this dataset

# STEP 8: Top 10 Netflix Genres

genre_count = df['listed_in'].str.split(', ').explode()

top_genres = genre_count.value_counts().head(10)

print("\nTop 10 Netflix Genres:")
print(top_genres)

# STEP 8: Visualize Top 10 Netflix Genres

top_genres.sort_values().plot(kind='barh', figsize=(10, 6))

plt.title('Top 10 Genres on Netflix')
plt.xlabel('Number of Titles')
plt.ylabel('Genre')
plt.tight_layout()
save_chart('top_genres')
plt.show()
plt.close()

#here dramas are on top list
#Dramas                      2427
#Comedies                    1674
#International TV Shows      1351
#Documentaries                869
#Action & Adventure           859
#TV Dramas                    763
#Independent Movies           756
#Children & Family Movies     641
#Romantic Movies              616

# STEP 9: Top 10 Countries on Netflix

country_count = df['country'].str.split(', ').explode()

# Remove Unknown values
country_count = country_count[country_count != 'Unknown']

# Count titles by country
top_countries = country_count.value_counts().head(10)

print("\nTop 10 Countries on Netflix:")
print(top_countries)

# Visualize Top 10 Countries

top_countries.sort_values().plot(
    kind='barh',
    figsize=(10, 6)
)

plt.title('Top 10 Countries Producing Netflix Content')
plt.xlabel('Number of Titles')
plt.ylabel('Country')
plt.tight_layout()
save_chart('top_countries')
plt.show()
plt.close()
# STEP 10: Content Released Over the Years

year_count = df['release_year'].value_counts().sort_index()

print("\nContent Released Over the Years:")
print(year_count.tail(20))

# Visualize Content Released Over the Years

year_count.plot(kind='line', figsize=(12, 6))

plt.title('Netflix Content Released Over the Years')
plt.xlabel('Release Year')
plt.ylabel('Number of Titles')
plt.grid(True)
plt.tight_layout()
save_chart('release_by_year')
plt.show()
plt.close()

# STEP 11: Movies vs TV Shows by Release Year

year_type_count = df.groupby(
    ['release_year', 'type']
).size().unstack()

print("\nMovies vs TV Shows by Release Year:")
print(year_type_count.tail(20))

# Visualize Movies vs TV Shows by Release Year

year_type_count.plot(
    kind='line',
    figsize=(12, 6)
)

plt.title('Movies vs TV Shows by Release Year')
plt.xlabel('Release Year')
plt.ylabel('Number of Titles')
plt.legend(title='Content Type')
plt.grid(True)
plt.tight_layout()
save_chart('movies_vs_tv_shows_by_year')
plt.show()
plt.close()

# STEP 12: Netflix Content Ratings

rating_count = df['rating'].value_counts()

print("\nNetflix Content Ratings:")
print(rating_count)


# Visualize Netflix Content Ratings

rating_count.plot(
    kind='bar',
    figsize=(12, 6)
)

plt.title('Distribution of Netflix Content Ratings')
plt.xlabel('Content Rating')
plt.ylabel('Number of Titles')
plt.xticks(rotation=45)
plt.tight_layout()
save_chart('content_ratings')
plt.show()
plt.close()


# STEP 13: Movies vs TV Shows by Rating

rating_type_count = df.groupby(
    ['rating', 'type']
).size().unstack()

print("\nMovies vs TV Shows by Rating:")
print(rating_type_count)


# Visualize Movies vs TV Shows by Rating

rating_type_count.plot(
    kind='bar',
    figsize=(12, 6)
)

plt.title('Movies vs TV Shows by Content Rating')
plt.xlabel('Content Rating')
plt.ylabel('Number of Titles')
plt.xticks(rotation=45)
plt.legend(title='Content Type')
plt.tight_layout()
save_chart('ratings_comparison')
plt.show()
plt.close()


# STEP 14: Movie Duration Analysis

movies = df[df['type'] == 'Movie'].copy()

# Extract numeric duration in minutes
movies['duration_minutes'] = (
    movies['duration'].str.extract(r'(\d+)').astype(float)
)

print("\nMovie Duration Statistics:")
print(movies['duration_minutes'].describe())

# Visualize Movie Duration Distribution

movies['duration_minutes'].dropna().plot(
    kind='hist',
    bins=30,
    figsize=(10, 6)
)

plt.title('Distribution of Netflix Movie Durations')
plt.xlabel('Duration (Minutes)')
plt.ylabel('Number of Movies')
plt.tight_layout()
save_chart('movies_duration')
plt.show()
plt.close()

# STEP 15: TV Show Seasons Analysis

tv_shows = df[df['type'] == 'TV Show'].copy()

# Extract number of seasons
tv_shows['seasons'] = (
    tv_shows['duration'].str.extract(r'(\d+)').astype(float)
)

print("\nTV Show Seasons Distribution:")
print(tv_shows['seasons'].value_counts().sort_index())

print("\nTV Show Seasons Statistics:")
print(tv_shows['seasons'].describe())

# Visualize TV Show Seasons Distribution

tv_shows['seasons'].value_counts().sort_index().plot(
    kind='bar',
    figsize=(10, 6)
)

plt.title('Distribution of TV Show Seasons on Netflix')
plt.xlabel('Number of Seasons')
plt.ylabel('Number of TV Shows')
plt.xticks(rotation=0)
plt.tight_layout()
save_chart('tv_show_seasons')
plt.show()
plt.close()


# STEP 16: Netflix Content Added by Year

df['date_added'] = pd.to_datetime(
    df['date_added'],
    format='%B %d, %Y',
    errors='coerce'
)

df['year_added'] = df['date_added'].dt.year

year_added_count = df['year_added'].value_counts().sort_index()

print("\nNetflix Content Added by Year:")
print(year_added_count)

# Visualize Netflix Content Added by Year

year_added_count.plot(
    kind='line',
    marker='o',
    figsize=(10, 6)
)

plt.title('Netflix Content Added by Year')
plt.xlabel('Year Added')
plt.ylabel('Number of Titles')
plt.grid(True)
plt.tight_layout()
save_chart('content_added_by_year')
plt.show()
plt.close()



# STEP 17: Most Common Words in Netflix Descriptions

from collections import Counter
import re

# Combine all descriptions into one text
all_descriptions = ' '.join(df['description'].dropna())

# Convert text to lowercase
all_descriptions = all_descriptions.lower()

# Extract individual words
words = re.findall(r'\b[a-z]{3,}\b', all_descriptions)

# Remove common words that don't provide useful meaning
stop_words = {
    "the", "and", "for", "with", "his", "her",
    "there", "from", "that", "this", "when",
    "who", "what", "are", "has", "have",
    "into", "after", "they", "will", "you", "be",
    "she", "him", "out", "but", "not", "all",
    "their", "them", "then", "than", "was", "were",
    "is", "in", "on", "at", "to", "of", "a", "an",
    "as", "by", "it", "its", "he", "we", "our",
    "your", "which", "while", "about", "also",
    "up", "or", "if", "can", "one", "two"
}

filtered_words = [word for word in words if word not in stop_words]

# Count the most common words
common_words = Counter(filtered_words).most_common(15)

print("\nMost Common Words in Netflix Descriptions:")
print(common_words)
word_df = pd.DataFrame(common_words, columns=["Word", "Frequency"])

plt.figure(figsize=(12, 6))

plt.bar(word_df["Word"], word_df["Frequency"], color="skyblue")

plt.title("Most Common Words in Netflix Descriptions")
plt.xlabel("Words")
plt.ylabel("Frequency")
plt.xticks(rotation=45)

plt.tight_layout()

save_chart("common_description_words")
plt.show()
plt.close()


# STEP 18: Top 10 Directors

director_count = df[df['director'] != 'Unknown']['director'].str.split(', ').explode()

top_directors = director_count.value_counts().head(10)

print("\nTop 10 Directors on Netflix:")
print(top_directors)

# Visualization
top_directors.sort_values().plot(
    kind='barh',
    figsize=(10, 6)
)

plt.title('Top 10 Directors on Netflix')
plt.xlabel('Number of Titles')
plt.ylabel('Director')
plt.tight_layout()
save_chart('top_directors')
plt.show()
plt.close()


# STEP 19: Top 10 Actors

actor_count = df[df['cast'] != 'Unknown']['cast'].str.split(', ').explode()

top_actors = actor_count.value_counts().head(10)

print("\nTop 10 Actors on Netflix:")
print(top_actors)

# Visualization
top_actors.sort_values().plot(
    kind='barh',
    figsize=(10, 6)
)

plt.title('Top 10 Actors on Netflix')
plt.xlabel('Number of Titles')
plt.ylabel('Actor')
plt.tight_layout()
save_chart('top_actors')
plt.show()
plt.close()


# STEP 20: Final Project Summary

total_titles = len(df)

movie_total = (df['type'] == 'Movie').sum()
tv_total = (df['type'] == 'TV Show').sum()

movie_percentage = (movie_total / total_titles) * 100
tv_percentage = (tv_total / total_titles) * 100

print("\n========== NETFLIX DATA ANALYSIS SUMMARY ==========")

print("Total Netflix Titles:", total_titles)

print("Total Movies:", movie_total)
print("Total TV Shows:", tv_total)

print("Movies Percentage:", round(movie_percentage, 2), "%")
print("TV Shows Percentage:", round(tv_percentage, 2), "%")

print("\nDominant Content Type:")

if movie_total > tv_total:
    print("Movies dominate Netflix content.")
else:
    print("TV Shows dominate Netflix content.")

print("\n===================================================")



