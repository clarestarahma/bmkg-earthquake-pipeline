# BMKG Earthquake Pipeline

A Python-based ETL pipeline that collects earthquake data from BMKG, transforms and validates the records, and stores them in PostgreSQL. The project also provides a REST API using FastAPI to access and retrieve processed earthquake data.

**Tech Stack:** Python, PostgreSQL, Docker Compose, FastAPI, Pytest

## Project Overview

This project aims to build a data pipeline for collecting and managing Indonesian earthquake data published by BMKG.

The pipeline is designed to:

- Extract earthquake data from BMKG public JSON endpoints.
- Transform raw records into structured data.
- Validate records before loading them into the database.
- Store earthquake records in PostgreSQL.
- Prevent duplicate records through idempotent database operations.
- Track pipeline execution history and rejected records.
- Provide REST API endpoints to retrieve earthquake data and statistics.

## Features

### ETL Pipeline

- Extract earthquake data from multiple BMKG endpoints.
- Transform raw JSON records into structured Python objects.
- Validate required fields, coordinate ranges, magnitude, depth, and duplicate records.
- Load valid records into PostgreSQL.
- Store rejected records with their rejection reasons.
- Track pipeline execution status and record counts.

### REST API

- Retrieve earthquake records with pagination.
- Filter earthquake records by minimum magnitude.
- Filter earthquake records by province.
- Retrieve earthquake details by ID.
- Retrieve earthquake statistics.
- Validate request parameters using FastAPI and Pydantic.

### Database

- PostgreSQL relational database.
- Separate tables for earthquake events, provinces, pipeline runs, and rejected records.
- Unique constraints to prevent duplicate earthquake events.
- Indexes to support common data retrieval queries.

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
├── api/
│   ├── __init__.py
│   ├── main.py
│   ├── dependencies.py
│   ├── routes/
│   │   ├── __init__.py
│   │   └── earthquakes.py
│   └── schemas/
│       ├── __init__.py
│       └── earthquake.py
├── docs/
│   ├── schema.dbml
│   └── schema.png
├── etl/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   └── load.py
├── objects/
│   ├── __init__.py
│   └── earthquake.py
├── sql/
│   ├── schema.sql
│   └── queries/
│       ├── insert_province.sql
│       ├── insert_earthquake.sql
│       ├── insert_pipeline_run.sql
│       ├── update_pipeline_run.sql
│       └── insert_rejected_record.sql
├── tests/
│   └── test_api.py
├── utils/
│   ├── __init__.py
│   └── database.py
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

Start the database using Docker Compose:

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

## Usage

### 1. Run the ETL Pipeline

Execute the pipeline:

```bash
python pipeline.py
```

The pipeline will:

1. Fetch earthquake data from BMKG endpoints.
2. Transform raw JSON records into structured objects.
3. Validate the transformed records.
4. Load valid records into PostgreSQL.
5. Store rejected records and pipeline execution information.

### 2. Run the FastAPI Application

Start the API server:

```bash
uvicorn api.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation is available through Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## API Documentation

Base URL:

```text
http://127.0.0.1:8000
```

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API health status |
| GET | `/earthquakes/` | Retrieve earthquake records |
| GET | `/earthquakes/stats` | Retrieve earthquake statistics |
| GET | `/earthquakes/{earthquake_id}` | Retrieve earthquake details by ID |

### Query Parameters

The earthquake list endpoint supports the following query parameters:

| Parameter | Type | Default | Description |
|---|---|---|---|
| `limit` | Integer | 10 | Maximum number of records to return (1–100) |
| `offset` | Integer | 0 | Number of records to skip |
| `min_magnitude` | Float | None | Minimum earthquake magnitude |
| `province` | String | None | Filter records by province name |

### Example Requests

Retrieve the latest earthquake records:

```http
GET /earthquakes/
```

Retrieve earthquake records with a minimum magnitude of 4.0:

```http
GET /earthquakes/?min_magnitude=4.0
```

Filter earthquake records by province:

```http
GET /earthquakes/?province=Jawa%20Timur
```

Combine filters with pagination:

```http
GET /earthquakes/?min_magnitude=4.0&province=Jawa%20Timur&limit=10&offset=0
```

Retrieve earthquake details by ID:

```http
GET /earthquakes/1
```

Retrieve earthquake statistics:

```http
GET /earthquakes/stats
```

## Database Schema

The database consists of four main tables:

| Table | Description |
|---|---|
| `provinsi` | Stores province reference data. |
| `gempa_bumi` | Stores earthquake event records. |
| `pipeline_runs` | Tracks pipeline execution history. |
| `rejected_records` | Stores records that fail validation. |

The `gempa_bumi` table uses a unique constraint on event time, latitude, and longitude to prevent duplicate earthquake records.

See [`docs/schema.png`](docs/schema.png) for the database ERD.

## Testing

The API is tested using Pytest and FastAPI TestClient.

Run the test suite:

```bash
python -m pytest -v
```

The tests cover:

- API health check.
- Earthquake list retrieval.
- Earthquake detail retrieval.
- Handling of non-existent earthquake records (404).
- Earthquake statistics retrieval.
- Invalid pagination parameters (422).
- Invalid magnitude parameters (422).

Database dependencies are mocked during API testing to avoid requiring a live database connection for these tests.

**Latest test result: 7 passed.**

## Project Status

Core implementation completed.

- [x] Database schema design
- [x] PostgreSQL Docker Compose configuration
- [x] BMKG data extraction
- [x] Data transformation
- [x] Data validation
- [x] PostgreSQL data loading and duplicate handling
- [x] Pipeline execution logging
- [x] Rejected record tracking
- [x] FastAPI REST endpoints
- [x] API testing
- [x] Basic project documentation

## License

This project is developed for personal learning and portfolio purposes.