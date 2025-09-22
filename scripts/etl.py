import pandas as pd
from sqlalchemy import create_engine
import datetime
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path="../.env")


def extract(path):
    # ingesting csv
    df = pd.read_csv(path, encoding="utf-8")
    return df

def preprocessing(df):
    # remove columns without title as they would be useless    
    clean_df = df.dropna(subset=['title'])
    # replace values with empty values as "Unknown" 
    cols_to_fill = [
        "director",
        "title",
        "cast",
        "country",
        "rating",
        "duration",
        "listed_in",
        "description"
    ]
    clean_df[cols_to_fill] = clean_df[cols_to_fill].fillna("Unknown")
    clean_df[cols_to_fill] = clean_df[cols_to_fill].astype(str).apply(lambda x: x.str.strip())
    clean_df["release_year"] = clean_df["release_year"].fillna(0).astype(int)
    clean_df["date_added"] = pd.to_datetime(
    clean_df["date_added"], format="%B %d, %Y", errors="coerce"
)
    mask = clean_df["rating"].str.contains(r"(?:min|Season)", na=False)

    # Move those values into duration
    clean_df.loc[mask, "duration"] = clean_df.loc[mask, "rating"]

    # Replace those rating values with "Unknown"
    clean_df.loc[mask, "rating"] = "Unknown"
    
    # splitting the duration column to duration_value and type"   
    clean_df["duration_value"] = clean_df["duration"].str.extract(r'(\d+)')
    clean_df["runtime_type"] = clean_df["duration"].str.extract(r'([a-zA-Z]+)')

    # Convert duration_value to numeric
    clean_df["duration_value"] = pd.to_numeric(clean_df["duration_value"])

    # Normalize type: "Seasons" to  "Season"
    clean_df["runtime_type"] = clean_df["runtime_type"].str.replace("Seasons", "Season", regex=False)
    
    #creating a audience_group column
    def rating_group(x):
        if x in ["TV-Y", "TV-Y7", "TV-G", "G", "TV-Y7-FV"]:
            return "Kids"
        elif x in ["PG", "PG-13", "TV-14" , "TV-PG"]:
            return "Teens"
        elif x in ["R", "TV-MA", "NC-17"]:
            return "Adults"
        return "Unknown"

    clean_df["audience_group"] = clean_df["rating"].apply(rating_group)

    return clean_df

def load(df):
    # Loading to DB
    # DB_PATH = os.getenv("DATABASE_URL")
    # DB_PATH = "postgresql://postgres:admin@localhost:5432/netflix_titles" 
    DB_PATH = "postgresql://myuser:mypassword@host.docker.internal:5431/netflix_db" 
    engine = create_engine(DB_PATH)
    df.to_sql("netflix_movies", engine, if_exists ="replace", index=False)
    return "Upsert Sucessful"


test = extract("data/netflix_titles.csv")
transformed = preprocessing(test)
loaded = load(transformed)

# print(f" Ingeted data values: {test.shape} Transformed data values:{transformed.shape}")
 
