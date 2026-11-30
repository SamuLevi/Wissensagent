# Wartio Platform — Architecture Overview

*Maintained by Platform/SRE. Last substantial update after the 5.4 release. If something here is wrong,
fix it or tell #eng-platform.*

## The product in one paragraph

Wartio is a multi-tenant SaaS for maintenance and field service: work orders, an asset register, maintenance
plans, checklists, a spare-parts module and a technician mobile app with offline sync. **Wartio Connect** is the
telemetry add-on: gateways (WG-200 box, or built into Voßkamp's VOSS-Control 3 pump controller) push sensor data
over MQTT to the cloud, where alarm rules can turn a threshold breach into a work order.

## Repositories

- `wartio-platform` (monorepo): `backend/` (FastAPI), `connect/` (telemetry ingest), `web/` (React),
  `mobile/` (React Native), `deploy/` (Helm chart, auth-proxy), `docs/`.
- `wartio-connect-gateway`: the WG-200 gateway agent (Python 3.8 on the device) + the IO/modem board firmware (C).

## Runtime components

| Component | Image role | What it does |
|---|---|---|
| `wartio-api` | `APP_ROLE=api` | REST API v1/v2, auth, reports, exports, webhooks |
| `wartio-sync` | `APP_ROLE=sync` | `/sync/v2/*` for the mobile offline queue |
| `wartio-worker` | `APP_ROLE=worker` | Celery: exports, scheduled reports, maintenance generation, alarm→work-order |
| `wartio-worker-webhooks` | `APP_ROLE=worker` | Celery, `webhooks` queue (own deployment since 4.8.1) |
| `wartio-beat` | | Celery beat scheduler |
| `connect-ingest` | | MQTT consumer → TimescaleDB, alarm rules, predictive hints |
| `wartio-web` | | nginx serving the built React app |
| `auth-proxy` | | nginx in front of the internal IdP (staff SSO, OIDC bridge, SAML) |

## Data stores

- **PostgreSQL 15 + TimescaleDB** (managed by Wolkenwerk Cloud). One schema per tenant (`tenant_<slug>`),
  shared tables in `public`. Telemetry is a Timescale hypertable `public.telemetry` (compression after 14 days,
  2-year retention).
- **Redis**: Celery broker + rate-limit counters + the portal asset cache.
- **Object storage** (S3-compatible, Wolkenwerk): export files, report archive, mobile attachments.

## Tenancy (read this before touching shared tables)

The dangerous part of our model: everything in `public` (`tenants`, `users`, `devices`, `export_jobs`,
`webhook_subscriptions`, `portal_links`, `marketplace_templates`) is shared across tenants and **must** be filtered
by `tenant_id` in code. Tenant tables are isolated by schema, but numeric IDs are not globally unique, so **cache
keys must contain the tenant slug** (see PM-2026-01). The request context (`get_context`) resolves the tenant from
the JWT `tnt` claim and opens a session bound to that schema.

## Request & deploy flow

ingress-nginx → `wartio-api` / `wartio-sync`; staff/customer SSO goes ingress → `auth-proxy` → IdP. Deploys:
tag → Gitea Actions builds images → migration job → `helm upgrade`. Rolling deploys mean **every migration must be
backwards compatible with the previous release**.

## Observability

Prometheus scrapes `/metrics` (api/sync) and `:9108` (connect-ingest). Logs are JSON on stdout → Loki (query with
`logcli`). Grafana folder "Wartio Platform". Alert rules live in the chart
(`deploy/helm/wartio/templates/prometheusrule.yaml`); every alert links to a runbook under
`share/engineering/runbooks/`.
