# BMKG Earthquake Pipeline

A Python-based ETL pipeline that collects earthquake data from BMKG, transforms and validates the records, and stores them in PostgreSQL. The project also provides a REST API using FastAPI to access the processed earthquake data.

**Tech Stack:** Python, PostgreSQL, Docker Compose, FastAPI

## Project Overview

This project aims to build a data pipeline for collecting and managing Indonesian earthquake data published by BMKG.

The pipeline is designed to:
- Extract earthquake data from BMKG public JSON endpoints.
- Transform raw records into structured data.
- Validate records before loading them into the database.
- Store earthquake records in PostgreSQL.
- Prevent duplicate records through idempotent upserts.
- Track pipeline execution history and rejected records.
- Provide REST API endpoints to retrieve earthquake data and statistics.

## Data Source

Earthquake data is collected from the official BMKG public data endpoints:

- Latest Earthquake: https://www.bmkg.go.id/publik/gempa
- Earthquakes with Magnitude 5.0+: https://www.bmkg.go.id/publik/gempa/m5
- Felt Earthquakes: https://www.bmkg.go.id/publik/gempa/dirasakan

**Data source: BMKG**

Requests are limited to a maximum of 60 requests per minute per IP address. The pipeline is designed to respect this limit.

## Project Structure

```text
bmkg-earthquake-pipeline/
├── docs/
│   ├── schema.dbml
│   └── schema.png
├── etl/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   └── load.py
├── sql/
│   ├── schema.sql
│   └── queries.sql
├── .env.example
├── .gitignore
├── config.py
├── docker-compose.yml
├── pipeline.py
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.11 or newer
- Docker and Docker Compose
- Git

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd bmkg-earthquake-pipeline
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows (Git Bash):**

```bash
source .venv/Scripts/activate
```

**Windows (Command Prompt / PowerShell):**

```powershell
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example environment file:

```bash
cp .env.example .env
```

On Windows Command Prompt:

```cmd
copy .env.example .env
```

Update the database credentials in `.env` if necessary.

### 5. Start PostgreSQL

```bash
docker compose up -d
```

Check the container status:

```bash
docker compose ps
```

### 6. Initialize the Database

The database schema is mounted into PostgreSQL's initialization directory and is automatically executed when the database is initialized for the first time.

If the database already exists and the schema needs to be applied manually:

```bash
docker compose exec -T db psql -U postgres -d bmkg_earthquakes < sql/schema.sql
```

## Database Schema

The database consists of four main tables:

| Table | Description |
|---|---|
| `provinsi` | Stores province reference data. |
| `gempa_bumi` | Stores earthquake event records. |
| `pipeline_runs` | Tracks pipeline execution history. |
| `rejected_records` | Stores records that fail validation. |

The earthquake table uses a unique constraint on event time, latitude, and longitude to prevent duplicate records.

See [`docs/schema.png`](docs/schema.png) for the database ERD.

## Usage

Usage instructions for running the ETL pipeline and REST API will be added after their implementation.

## Project Status

Currently under development.

- [x] Database schema design
- [x] PostgreSQL Docker Compose configuration
- [ ] BMKG data extraction
- [ ] Data transformation
- [ ] Data validation
- [ ] PostgreSQL data loading and upsert
- [ ] Pipeline execution logging
- [ ] FastAPI REST endpoints
- [ ] API testing
- [ ] Complete documentation

## License

This project is developed for personal learning and portfolio purposes.