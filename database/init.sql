CREATE TABLE IF NOT EXISTS ambulances (
    id SERIAL PRIMARY KEY,
    registration VARCHAR(50) NOT NULL UNIQUE,
    status VARCHAR(30) NOT NULL,
    latitude DOUBLE PRECISION NOT NULL,
    longitude DOUBLE PRECISION NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO ambulances
    (registration, status, latitude, longitude)
VALUES
    ('AMB-001', 'available', 36.8065, 10.1815),
    ('AMB-002', 'on_mission', 36.8189, 10.1658),
    ('AMB-003', 'maintenance', 36.8320, 10.1760)
ON CONFLICT (registration) DO NOTHING;
