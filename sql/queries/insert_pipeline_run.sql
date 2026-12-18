INSERT INTO pipeline_runs (endpoint)
VALUES (%s)
RETURNING id;