Netflix Movies and TV Shows – Exploratory Data Analysis

1. Project Overview

This project focuses on Exploratory Data Analysis (EDA) of the Netflix Movies and TV Shows dataset using Python.

The objective is to analyze Netflix's content library and identify patterns related to content types, genres, countries, release years, ratings, movie durations, TV show seasons, directors, actors, and description keywords.

2. Dataset Information

- Total Records: 8,807
- Total Columns: 12
- Movies: 6,131
- TV Shows: 2,676

Dataset Columns

1. show_id
2. type
3. title
4. director
5. cast
6. country
7. date_added
8. release_year
9. rating
10. duration
11. listed_in
12. description

3. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Regular Expressions
- Collections (Counter)
- Visual Studio Code

4. Data Cleaning

The original dataset contained missing values in several columns.

Column| Missing Values
Director| 2,634
Cast| 825
Country| 831
Date Added| 10
Rating| 4
Duration| 3

Cleaning Performed

- Handled missing values.
- Replaced missing director, cast, country, rating, and duration values.
- Corrected misplaced duration values in the rating column.
- Converted date information into an appropriate datetime format.
- Removed duplicate records.

Final result: No missing values remained in the cleaned dataset.

5. Exploratory Data Analysis and Key Findings

5.1 Movies vs TV Shows

Content Type| Count| Percentage
Movies| 6,131| 69.62%
TV Shows| 2,676| 30.38%

Insight: Movies represent the majority of Netflix titles in the dataset.

5.2 Top 10 Netflix Genres

Genre| Count
International Movies| 2,752
Dramas| 2,427
Comedies| 1,674
International TV Shows| 1,351
Documentaries| 869
Action & Adventure| 859
TV Dramas| 763
Independent Movies| 756
Children & Family Movies| 641
Romantic Movies| 616

Insight: International Movies is the most frequent genre category.

5.3 Top 10 Countries

Country| Count
United States| 3,689
India| 1,046
United Kingdom| 804
Canada| 445
France| 393
Japan| 318
Spain| 232
South Korea| 231
Germany| 226
Mexico| 169

Insight: The United States has the highest number of country credits, followed by India and the United Kingdom.

5.4 Content Released Over the Years

Release Year| Number of Titles
2016| 902
2017| 1,032
2018| 1,147
2019| 1,030
2020| 953
2021| 592

Insight: 2018 recorded the highest number of releases among the years shown in the analysis.

5.5 Content Ratings

Rating| Count
TV-MA| 3,207
TV-14| 2,160
TV-PG| 863
R| 799
PG-13| 490
TV-Y7| 334
TV-Y| 307
PG| 287
TV-G| 220
NR| 80
Not Rated| 7
TV-Y7-FV| 6
NC-17| 3
UR| 3

Insight: TV-MA is the most frequent content rating.

5.6 Movie Duration Analysis

Statistic| Result
Number of Movies with Valid Duration| 6,128
Average Duration| 99.58 minutes
Median Duration| 98 minutes
Minimum Duration| 3 minutes
Maximum Duration| 312 minutes

Insight: The average movie duration is approximately 100 minutes.

5.7 TV Show Seasons Distribution

Statistic| Result
Total TV Shows| 2,676
Shows with 1 Season| 1,793
Shows with 2 Seasons| 425
Average Seasons| 1.76
Median Seasons| 1
Maximum Seasons| 17

Insight: Most TV shows in the dataset have one season.

5.8 Netflix Content Added by Year

Year| Titles Added
2016| 418
2017| 1,164
2018| 1,625
2019| 1,999
2020| 1,878
2021| 1,498

Insight: 2019 recorded the highest number of titles added, with 1,999 titles.

5.9 Most Common Words in Netflix Descriptions

The analysis used text processing, regular expressions, and stop-word removal.

Word| Frequency
Life| 845
Young| 729
New| 709
Family| 635
World| 570
Man| 538
Love| 504
Woman| 486
Friends| 445
Must| 398
Series| 396
Documentary| 365
Find| 341
School| 339
Father| 317

Insight: Words such as "life", "young", and "new" appear frequently in Netflix descriptions.

5.10 Top 10 Directors

Director| Number of Titles
Rajiv Chilaka| 22
Jan Suter| 21
Raúl Campos| 19
Suhas Kadav| 16
Marcus Raboy| 16
Jay Karas| 15
Cathy Garcia-Molina| 13
Youssef Chahine| 12
Martin Scorsese| 12
Jay Chapman| 12

5.11 Top 10 Actors

Actor| Number of Titles
Anupam Kher| 43
Shah Rukh Khan| 35
Julie Tejwani| 33
Naseeruddin Shah| 32
Takahiro Sakurai| 32
Rupa Bhimani| 31
Akshay Kumar| 30
Om Puri| 30
Yuki Kaji| 29
Amitabh Bachchan| 28

Insight: Anupam Kher appears in the highest number of titles among the actors analyzed.

6. Data Visualizations

The project generates and saves the following charts:

1. Movies vs TV Shows
2. Top 10 Genres
3. Top 10 Countries
4. Content Released by Year
5. Movies vs TV Shows by Release Year
6. Content Ratings
7. Movies vs TV Shows by Rating
8. Movie Duration
9. TV Show Seasons
10. Content Added by Year
11. Common Words in Descriptions
12. Top 10 Directors
13. Top 10 Actors

All chart images are stored in the "charts" folder.

7. Overall Conclusion

The analysis reveals that:

- Movies account for 69.62% of the dataset.
- The United States has the highest country count.
- International Movies is the most frequent genre category.
- TV-MA is the most frequent content rating.
- Average movie duration is approximately 99.58 minutes.
- Most TV shows have one season.
- 2019 recorded the highest number of titles added.
- Anupam Kher has the highest appearance count among the analyzed actors.

This project provided practical experience in Python programming, data cleaning, exploratory data analysis, text processing, statistical analysis, and data visualization.
## Data Visualizations

The following charts show insights from the Netflix dataset using Python, Pandas and Matplotlib.

### 1. Content Added by Year
![Content Added by Year](charts/content_added_by_year.png)

### 2. Content Ratings
![Content Ratings](charts/content_ratings.png)

### 3. Movies Duration
![Movies Duration](charts/movies_duration.png)

### 4. Movies vs TV Shows
![Movies vs TV Shows](charts/movies_vs_tv_shows.png)

### 5. Movies vs TV Shows by Year
![Movies vs TV Shows by Year](charts/movies_vs_tv_shows_by_year.png)

### 6. Ratings Comparison
![Ratings Comparison](charts/ratings_comparison.png)

### 7. Release by Year
![Release by Year](charts/release_by_year.png)

### 8. Top Actors
![Top Actors](charts/top_actors.png)

### 9. Top Countries
![Top Countries](charts/top_countries.png)

### 10. Top Directors
![Top Directors](charts/top_directors.png)

### 11. Top Genres
![Top Genres](charts/top_genres.png)

### 12. Common Description Words
![Common Description Words](charts/common_description_words.png)
