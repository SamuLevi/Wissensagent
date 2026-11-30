# On-call Guide

We run a light on-call: one primary from Platform/SRE, business hours best-effort plus a paging rota for Sev-1/2
outside hours. On-call is **one week**, handover Monday 10:00 in #eng-platform.

## Severities

- **Sev-1**: product down or data at risk for many tenants (e.g. login broken, sync outage, data leak). Page
  immediately, open an incident channel `#inc-YYYY-MM-DD`, post a status-page entry within 30 min.
- **Sev-2**: significant degradation or a single large tenant down (latency, ingest lag, gateways offline).
- **Sev-3**: minor or cosmetic, handle in business hours.

## When paged

1. Acknowledge the page.
2. Open Grafana "Wartio Platform / Overview". Check the four golden signals (error rate, p95 latency, saturation,
   queue depth) and the deploy annotations — **"what changed in the last hour" is the first question**.
3. Open the runbook linked in the alert.
4. If a recent deploy is the likely cause, roll back first, investigate later: `helm rollback wartio` (production
   history is kept). A tag deploy can be re-pointed to the previous image tag.
5. Communicate: incident channel + status page. Over-communicate.
6. After resolution: write a post-mortem (template in `post-mortems/TEMPLATE.md`) within 3 working days for Sev-1/2.

## Useful commands

```bash
# what deployed recently
kubectl -n wartio-prod rollout history deploy/wartio-api
helm -n wartio-prod history wartio

# logs (Loki)
logcli query '{app="wartio-api"} |= "level=error"' --since=1h --output=jsonl
logcli query '{app="connect-ingest"}' --since=30m | tail

# roll back
helm -n wartio-prod rollback wartio           # previous release
kubectl -n wartio-prod rollout undo deploy/wartio-api

# scale a worker in a pinch
kubectl -n wartio-prod scale deploy/wartio-worker --replicas=6
```

## Escalation

- Backend: Kevin, Nayil, Lilla, Ralf-Peter (lead: Tobias)
- Mobile/sync: Demiriz, Phillip, Tereza
- Connect/firmware: Marta, Eberhardt
- Platform/DB: Arjun (lead), Henni, Bianka
- Security: Elif
- Business-critical decisions / customer comms: Jonas (CEO), Mira (CTO)
