import pandas as pd

# Constants
DATA_FILE = "datasets/netflix_data.csv"
CONTENT_TYPE = 'Movie'
START_YEAR = 1990
END_YEAR = 1999
ACTION_GENRE = 'Action'
MAX_SHORT_MOVIE_DURATION = 90

def load_data(file_path: str) -> pd.DataFrame:
    """Loads data from a CSV file into a pandas DataFrame."""
    return pd.read_csv(file_path)

# Load the data
netflix_df = load_data(DATA_FILE)

# Filter and analyze
filtered_df = netflix_df[
    (netflix_df['type'] == CONTENT_TYPE) & 
    (netflix_df['release_year'].between(START_YEAR, END_YEAR))
]
print(len(filtered_df))

# Get the most common duration for movies released between START_YEAR and END_YEAR
duration = filtered_df['duration'].mode().iloc[0]  

# Add filter on genre and duration
short_movie_count = len(filtered_df[
    (filtered_df['genre'] == ACTION_GENRE) & 
    (filtered_df['duration'] < MAX_SHORT_MOVIE_DURATION)
])
print(short_movie_count)
