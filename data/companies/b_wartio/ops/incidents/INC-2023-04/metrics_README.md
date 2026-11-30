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

Interval: 1 min. Window: 2023-04-19T06:40:00Z .. 2023-04-19T11:20:00Z.
