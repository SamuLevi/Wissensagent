# Runbook: API 5xx error rate high

Alert: `ApiHighErrorRate` (5xx ratio > 2% for 5m).

## First checks
1. Grafana "Wartio Platform / Overview": is it all routes or one? Which tenants?
2. Deploy annotations: did `wartio-api` or `wartio-sync` deploy in the last hour? **If yes, roll back first.**
3. Logs: `logcli query '{app="wartio-api"} |= "level=error"' --since=15m --output=jsonl | tail -50`.

## Common causes
- **DB connection pool exhaustion** (`QueuePool limit ... connection timed out`, `remaining connection slots`):
  usually a config change to `DB_POOL_SIZE` / `DB_MAX_OVERFLOW` or a slow query holding connections. Check the
  values that deployed. Fix: restore pool settings (see INC-2026-09) and/or scale down noisy workers.
- **Statement timeout** (`canceling statement due to statement timeout`): a slow/un-indexed query. See
  `search-slow.md`.
- **Downstream** (object storage, SMTP, IdP): check the dependency.

## Mitigate
- Roll back the offending deploy (`helm rollback`).
- Temporarily raise `DB_POOL_SIZE` **only** if the database has headroom (`PostgresConnectionsHigh` not firing).
