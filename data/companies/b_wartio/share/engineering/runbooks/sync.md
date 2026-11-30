# Runbook: Mobile sync problems

Alerts: `SyncRateLimitedHigh`, or customers report the app not syncing.

## Background
The app keeps a persistent op queue and pushes batches to `/sync/v2/batch`. Since 4.6.3 the server protects itself
with a per-device rate limit (429 + `Retry-After`) and a max batch size (413). **The client retries failed
batches** — historically with no backoff, which caused the 2025-03 retry storm (PM-2025-03). The server-side
limits are the backstop.

## Checks
1. `SyncRateLimitedHigh`: many clients hitting 429. Is one app version misbehaving? Check the `client_version`
   label / `sync_devices.client_version`.
2. Sync 5xx → `api-errors.md` (sync shares the DB pool).
3. Queue backlog in the app: ask the customer to use "send sync log" (app ≥ 3.4.3).

## Mitigate
- Do **not** raise `SYNC_RATE_PER_DEVICE` to make 429s disappear — that re-opens the retry-storm risk. Find the
  misbehaving client/version first.
- If the DB is the bottleneck, scale `wartio-sync` and check for a missing index.
