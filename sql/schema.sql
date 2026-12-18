
-- Provinsi
CREATE TABLE IF NOT EXISTS provinsi (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE
);

-- gempa_bumi events
CREATE TABLE IF NOT EXISTS gempa_bumi (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    waktu TIMESTAMPTZ NOT NULL,

    latitude NUMERIC(9, 6) NOT NULL,
    longitude NUMERIC(9, 6) NOT NULL,

    magnitude NUMERIC(3, 1) NOT NULL,
    kedalaman_km NUMERIC(7, 2) NOT NULL,

    wilayah TEXT NOT NULL,

    provinsi_id INTEGER REFERENCES provinsi(id),

    potensi TEXT,
    dirasakan TEXT,
    shakemap TEXT,

    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT uq_gempa_bumi_event
        UNIQUE (waktu, latitude, longitude),

    CONSTRAINT chk_magnitude
        CHECK (magnitude >= 0 AND magnitude <= 10),

    CONSTRAINT chk_latitude
        CHECK (latitude >= -90 AND latitude <= 90),

    CONSTRAINT chk_longitude
        CHECK (longitude >= -180 AND longitude <= 180),

    CONSTRAINT chk_kedalaman
        CHECK (kedalaman_km >= 0)
);

-- Pipeline execution history
CREATE TABLE IF NOT EXISTS pipeline_runs (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    started_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    finished_at TIMESTAMPTZ,

    endpoint VARCHAR(100) NOT NULL,

    records_received INTEGER NOT NULL DEFAULT 0,
    records_loaded INTEGER NOT NULL DEFAULT 0,
    records_rejected INTEGER NOT NULL DEFAULT 0,

    status VARCHAR(20) NOT NULL DEFAULT 'running',
    error_message TEXT,

    CONSTRAINT chk_pipeline_status
        CHECK (status IN ('running', 'success', 'failed', 'partial'))
);

-- Rejected records
CREATE TABLE IF NOT EXISTS rejected_records (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    pipeline_run_id BIGINT REFERENCES pipeline_runs(id),

    source_endpoint VARCHAR(100) NOT NULL,
    raw_data JSONB NOT NULL,
    rejection_reason TEXT NOT NULL,

    rejected_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for API queries
CREATE INDEX IF NOT EXISTS idx_gempa_bumi_waktu
    ON gempa_bumi(waktu DESC);

CREATE INDEX IF NOT EXISTS idx_gempa_bumi_magnitude
    ON gempa_bumi(magnitude);

CREATE INDEX IF NOT EXISTS idx_gempa_bumi_provinsi
    ON gempa_bumi(provinsi_id);

CREATE INDEX IF NOT EXISTS idx_pipeline_runs_started_at
    ON pipeline_runs(started_at DESC);
