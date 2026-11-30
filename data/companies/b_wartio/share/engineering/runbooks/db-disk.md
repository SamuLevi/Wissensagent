# Runbook: Postgres disk filling up

Alerts: `PostgresDiskUsageHigh` (>85%), `PostgresDiskAlmostFull` (>95%).

1. What is growing? Usually the `telemetry` hypertable.
2. **Compression policy**: check it is enabled and running:
   `SELECT * FROM timescaledb_information.jobs WHERE proc_name LIKE '%compress%';`
   `SELECT * FROM timescaledb_information.job_stats ORDER BY last_run_started_at DESC;`
   A disabled or failing compression job is the classic cause (INC-2024-10 — the policy was dropped during a
   chunk-interval change and never re-added).
3. Retention: confirm the 2-year retention policy is present.

Mitigate: re-add the compression policy (`add_compression_policy('telemetry', INTERVAL '7 days')`), manually
compress old chunks, extend the volume if truly needed.
