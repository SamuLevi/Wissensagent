# metrics.csv

Per-minute platform metrics around the incident (UTC). Columns:

- `p50`,`p95`: HTTP request latency (ms)
- `err`: HTTP 5xx error ratio (0..1)
- `rps`: requests/s
- `cpu`,`mem`: pod CPU / memory utilisation (%)
- `queue`: Celery queue depth
- `dbconn`: used DB connections
- `mqtt_lag`: Connect ingest lag (s)
- `ingest_rows`: telemetry rows/s

Interval: 2 min. Window: 2026-07-07T00:00:00Z .. 2026-07-09T15:00:00Z.
