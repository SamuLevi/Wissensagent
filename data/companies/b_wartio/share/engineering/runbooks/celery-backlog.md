# Runbook: Celery queue backlog

Alert: `CeleryQueueBacklog` / `WebhookDeliveryDelayed`.

1. Which queue (`default`, `exports`, `webhooks`)? Webhooks run in their own deployment since 4.8.1 so a slow
   customer endpoint can't starve exports/reports (INC-2025-05).
2. A single failing webhook target retries with backoff; a flood of events (bulk import) can still back the queue
   up.
3. Workers crashed? Check pod restarts and `celery` logs.

Mitigate: scale the relevant worker deployment; if a customer endpoint is dead, the subscription auto-disables
after 50 consecutive failures.
