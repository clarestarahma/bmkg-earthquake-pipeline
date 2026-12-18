from etl.extract import fetch_data
from etl.transform import transform
from etl.validate import validate
from etl.load import (
    load_data,
    load_rejected_records,
    create_pipeline_run,
    update_pipeline_run
)


def get_all_data():
    SOURCES = {
        "latest": "https://www.bmkg.go.id/publik/gempa",
        "m5": "https://www.bmkg.go.id/publik/gempa/m5",
        "felt": "https://www.bmkg.go.id/publik/gempa/dirasakan",
    }
    results = []

    for source, url in SOURCES.items():
        try:
            result = fetch_data(url)
            if result:
                results.append({
                    "source": source,
                    "data": result
                })
        except Exception as e:
            print(f"Fetch {source} failed: {e}")
    
    return results

def transform_all(results: list):
    earthquakes = []

    for response in results:
        data = response['data']

        transformed = transform(data)
        earthquakes.extend(transformed)

    return earthquakes

def validate_all(earthquakes: list):
    valid_records, rejected_records = validate(earthquakes)

    for rejected in rejected_records:
        print(rejected["reason"])

    return valid_records, rejected_records

def load_all(valid_records: list, rejected_records: list, pipeline_run_id: int):
    records_loaded = load_data(valid_records)

    records_rejected = load_rejected_records(
        rejected_records,
        pipeline_run_id
    )

    return records_loaded, records_rejected


def run_pipeline():
    pipeline_run_id = create_pipeline_run("BMKG")

    try:
        raw_data = get_all_data()
        earthquakes = transform_all(raw_data)

        valid_records, rejected_records = validate_all(earthquakes)

        records_loaded, records_rejected = load_all(
            valid_records,
            rejected_records,
            pipeline_run_id
        )

        # Determine pipeline status
        if len(raw_data) == 0:
            status = "failed"
        elif len(raw_data) < 3:
            status = "partial"
        else:
            status = "success"

        update_pipeline_run(
            pipeline_run_id,
            len(earthquakes),
            records_loaded,
            records_rejected,
            status
        )

        print("\nPipeline Summary")
        print(f"Total extracted: {len(earthquakes)}")
        print(f"Valid records: {len(valid_records)}")
        print(f"Rejected records: {records_rejected}")
        print(f"Records loaded: {records_loaded}")
        print(f"Status: {status}")

    except Exception as e:
        update_pipeline_run(
            pipeline_run_id,
            0,
            0,
            0,
            "failed",
            str(e)
        )
        raise

if __name__ == "__main__":
    run_pipeline()