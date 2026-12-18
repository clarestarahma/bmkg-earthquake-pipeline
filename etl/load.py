from pathlib import Path
from utils.database import get_connection
import json
from dataclasses import asdict


# Lokasi folder query SQL
SQL_DIR = Path(__file__).resolve().parent.parent / "sql" / "queries"


def read_query(filename: str):
    query_path = SQL_DIR / filename
    try:
        query = query_path.read_text(encoding="utf-8")
        print(f"Query file loaded: {filename}")
        return query
    except FileNotFoundError as e:
        print(f"Query file not found: {filename}")
        raise
    

def load_data(earthquakes: list):
    insert_province = read_query("insert_province.sql")
    insert_earthquake = read_query("insert_earthquake.sql")

    conn = get_connection()
    records_loaded = 0

    try:
        with conn:
            with conn.cursor() as cursor:
                for earthquake in earthquakes:
                    province_id = None

                    if earthquake.provinsi:
                        cursor.execute(
                            insert_province,
                            (earthquake.provinsi,)
                        )
                        province_id = cursor.fetchone()[0]

                    cursor.execute(
                        insert_earthquake,
                        (
                            province_id,
                            earthquake.waktu,
                            earthquake.latitude,
                            earthquake.longitude,
                            earthquake.magnitude,
                            earthquake.kedalaman_km,
                            earthquake.wilayah,
                            earthquake.potensi,
                            earthquake.dirasakan,
                            earthquake.shakemap
                        )
                    )

                    if cursor.fetchone():
                        records_loaded += 1

        return records_loaded

    finally:
        conn.close()


def create_pipeline_run(endpoint: str):
    query = read_query("insert_pipeline_run.sql")

    conn = get_connection()

    try:
        with conn:
            with conn.cursor() as cursor:
                cursor.execute(query, (endpoint,))
                pipeline_run_id = cursor.fetchone()[0]

        return pipeline_run_id

    finally:
        conn.close()


def update_pipeline_run(
    pipeline_run_id: int,
    records_received: int,
    records_loaded: int,
    records_rejected: int,
    status: str,
    error_message: str = None
):
    query = read_query("update_pipeline_run.sql")

    conn = get_connection()

    try:
        with conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    query,
                    (
                        records_received,
                        records_loaded,
                        records_rejected,
                        status,
                        error_message,
                        pipeline_run_id
                    )
                )

    finally:
        conn.close()
        

def load_rejected_records(rejected_records: list, pipeline_run_id: int):
    query = read_query("insert_rejected_record.sql")

    conn = get_connection()
    records_rejected = 0

    try:
        with conn:
            with conn.cursor() as cursor:
                for rejected in rejected_records:
                    record = rejected["record"]

                    raw_data = asdict(record)

                    # Convert datetime into JSON-compatible string
                    raw_data["waktu"] = raw_data["waktu"].isoformat()

                    cursor.execute(
                        query,
                        (
                            pipeline_run_id,
                            "BMKG",
                            json.dumps(raw_data),
                            rejected["reason"]
                        )
                    )

                    records_rejected += 1

        return records_rejected

    finally:
        conn.close()
