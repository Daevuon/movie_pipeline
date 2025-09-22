FROM python:3.10-slim AS base

WORKDIR /app

RUN apt-get update && apt-get install -y \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt



RUN apt-get update && apt-get install -y cron 

RUN mkdir -p ./log


COPY scripts/ ./scripts/
COPY data/ ./data/
COPY sql/ ./sql/
COPY run_pipeline.sh . 
COPY pipeline-cron /etc/cron.d/pipeline-cron

# Set proper permissions
RUN chmod +x run_pipeline.sh
RUN chmod 0644 /etc/cron.d/pipeline-cron

# Apply cron job and create log file
RUN crontab /etc/cron.d/pipeline-cron
RUN touch /app/log/netflix_logs.log

CMD ["cron","-f"]
