🎬 Movie Pipeline (ETL with PostgreSQL + Docker)

This project is a data engineering pipeline that ingests raw Netflix dataset CSVs, preprocesses them, loads cleaned data into PostgreSQL, and validates it automatically on a schedule using cron jobs.

🚀 Features

Extract: Load raw Netflix data from CSV.

Transform: Handle missing values, normalize formats, clean ratings/durations, and enrich with audience groups (Kids, Adult, Teens Based on Ratings)

Load: Push cleaned data into PostgreSQL database.

Automation: Run pipeline periodically using Linux cron inside Docker.

Validation: SQL queries check data integrity after each load.

⚙️ Setup & Installation
1. Clone the repo
git clone https://github.com/yourusername/movie-pipeline.git
cd movie-pipeline

2. Add environment variables

Create a .env file in the project root:

POSTGRES_USER=myuser
POSTGRES_PASSWORD=mypassword
POSTGRES_DB=netflix-db
DATABASE_URL=postgresql://myuser:mypassword@db:5432/netflix-db


3. Build & run containers
docker compose up --build -d

4. Check logs
docker logs movie_pipeline


or check logs inside /app/log/netflix_logs.log.

🧪 Running Validations

After each pipeline run, SQL validations in sql/validations.sql are executed automatically.

To run manually:

docker exec -it movie_pipeline psql -h db -U myuser -d netflix-db -f /app/sql/validations.sql

📊 Query the Database

List tables:

\dt


Preview data:

SELECT * FROM public.netflix_movies LIMIT 10;


Row count:

SELECT COUNT(*) FROM public.netflix_movies;

🛠 Tech Stack

Python (Pandas, SQLAlchemy, psycopg2) – ETL

PostgreSQL – Data storage

Docker + Docker Compose – Containerization & orchestration

Linux cron – Scheduling

Bash – Pipeline orchestration

📌 Notes

Logs are stored in /app/log/netflix_logs.log.

Use .pgpass or .env for secure Postgres authentication.

Extend validations.sql with more business/data quality checks as needed.
