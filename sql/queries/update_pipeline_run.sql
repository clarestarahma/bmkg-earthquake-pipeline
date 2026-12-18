
UPDATE pipeline_runs
SET
    finished_at = CURRENT_TIMESTAMP,
    records_received = %s,
    records_loaded = %s,
    records_rejected = %s,
    status = %s,
    error_message = %s
WHERE id = %s;