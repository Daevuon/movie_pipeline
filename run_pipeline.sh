#!/bin/bash
echo "=== Pipeline started at $(date) ===" >> "/app/log/netflix_logs.log" 
cd /app
# Run preprocessing and load data
/usr/local/bin/python3 /app/scripts/etl.py

export PGPASSWORD="mypassword"
psql -h db -p 5432 -U "myuser" -d "netflix_db" -f /app/sql/validation.sql >> "/app/log/netflix_logs.log" 2>&1

# Run validation queries on Postgres
# psql -h db -U myuser -d moviesdb -f sql/queries.sql

echo "Pipeline executed successfully at $(date)" >> "/app/log/netflix_logs.log" 2>&1