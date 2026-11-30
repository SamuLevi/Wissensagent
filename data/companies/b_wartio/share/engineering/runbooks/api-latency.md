# Runbook: API latency high (p95 > 1.5s)

1. Is it read or write heavy? Which route (the `route` label on `wartio_http_request_duration_seconds`)?
2. Check DB: `pg_stat_activity` for long-running queries; `pg_stat_statements` top by total time.
3. Recent deploy? A missing index after a release is the classic cause (INC-2025-11: work order search).
4. Connect telemetry reads can be slow if a compression/retention job is stuck — see `db-disk.md`.

Mitigate: add the missing index `CONCURRENTLY`, roll back, or cache. Do not restart the DB under load.
