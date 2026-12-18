
INSERT INTO rejected_records (
    pipeline_run_id,
    source_endpoint,
    raw_data,
    rejection_reason
)
VALUES (%s, %s, %s, %s);
