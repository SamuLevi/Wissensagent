# Runbook: Connect ingest lag

Alert: `ConnectIngestLag` (`connect_ingest_lag_seconds` > 120), `ConnectIngestRestarting`.

1. Grafana "Connect / Ingest": lag, rows written/s, queue depth, dedupe entries, pod restarts, memory.
2. **OOM / restart loop**: check memory. The dedupe window is bounded since 2026-04 (INC-2026-04); an unbounded
   in-memory set used to grow until OOM. If memory climbs steadily and pods restart, suspect an in-memory
   structure.
3. **Throughput**: if lag grows but memory is flat, the consumers can't keep up — scale `connect-ingest`
   replicas / `INGEST_WORKERS`, and check DB write latency (`connect_ingest_write_seconds`).
4. **Single-threaded regression** (historic, INC-2023-04): ensure shared subscriptions and the worker pool are
   active.

Mitigate: scale replicas; if OOM, restart to clear and then fix the leak.
