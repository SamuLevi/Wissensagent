# Deployment Process

## Environments

- **staging** (`wartio-prod` → no; namespace `wartio-staging`): auto-deployed on every push to `main`.
- **production** (`wartio-prod`): deployed from annotated tags `vX.Y.Z`, Tue/Thu mornings 09:00–11:00 by the
  on-call SRE.

## Pipeline (`.gitea/workflows/deploy.yml`)

1. `git describe` → version.
2. Build and push images (`api`, `web`, `connect-ingest`) to `registry.wartio.example`.
3. Run DB migrations as a one-shot job (`alembic upgrade head`). Migrations must be backwards compatible and must
   not take heavy locks; indexes are created `CONCURRENTLY` (`.notx` style, see `0019`).
4. `helm upgrade --install wartio deploy/helm/wartio -f values.yaml -f values-<env>.yaml --set image.tag=...`.
5. Deploy-bot posts the result to #eng-deploys.

## Rules

- **No secrets in the repo.** Production secrets are sealed secrets applied out-of-band; the chart references
  `existingSecret`. (We have slipped on this before — see the security tracker.)
- Config-only changes (Helm values) go through the same pipeline via `workflow_dispatch`.
- After every production deploy, watch the overview dashboard for 30 minutes. Most of our incidents were visible
  within minutes of a deploy (INC-2024-02, INC-2025-03, INC-2025-11, INC-2026-09).
- Hotfix: branch from `main`, label `hotfix`, deploy outside the window with EM or CTO approval.

## Rollback

`helm -n wartio-prod rollback wartio` (keeps the DB migration — ensure migrations are additive!). If a migration
must be reverted, that is a manual DBA task; prefer forward-fixes.
