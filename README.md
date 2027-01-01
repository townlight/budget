# Townlight Budget

Townlight Budget, packaged with the Townlight Windows beta, helps city staff review budgets, prepare hearing packets and record the adopted budget. [A Fork Commons project](https://forkcommons.org/townlight.html#shipping-now).

Townlight Budget Windows package, package `townlight-budget` `0.2.0`. Packaged with Windows beta 1.13.0.3; not a standalone software release. See the [GitHub release](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

Depends on exact `townlight-core==1.3.0.dev6`.

## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

Townlight Windows 1.13.0.3 is a signed Suite package; Data, Budget, and Grants were first bundled in Windows 1.9.3.1 and remain in the current signed 1.13.0.3 Windows beta.

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

## Scope

Uses existing roles and records:

- Profile labeled Townlight Inspections candidate (it installs all 23 modules)
- CSV draft and original workpaper (a staff working document that is never published)
- City-staff/admin review
- Saved public Meetings packet and clerk/admin adoption record
- Local-admin queue approval and resident export via Data to configured Portal

Accounting, payroll, and ERP remain external.

## Staff Notes API

Standalone namespace `townlight_budget.main:app` for the workpaper API only. Existing endpoint paths are preserved.

## Developer setup (not needed for the Windows installer)

```bash
python -m pip install -e ".[dev]"
python -m uvicorn townlight_budget.main:app --host 127.0.0.1 --port 8139
```

## Agent-Ready Standard v1.0

Townlight Budget implements the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md). The tagged Windows release `townlight-windows-v1.13.0.3` is Level 1 (`install-manifest.json`); unreleased `main` adds Level 3 discovery and operator controls (`docs/AGENT-API.md`).

- Discovery: `GET /robots.txt`, `GET /llms.txt`, `GET /api/v1/public/openapi.json`.
- Public routes: `GET /`, `GET /health`, `GET /civicbudget`, and the public budget helper POST routes `POST /api/v1/civicbudget/line-items`, `POST /api/v1/civicbudget/memo`, `POST /api/v1/civicbudget/resident-summary`, and `POST /api/v1/civicbudget/gfoa-review` (the POST-only routes are excluded from the public OpenAPI schema).
- Operator controls (human operator bearer session only; API-only on unreleased `main`, dedicated UI/CLI pending): `/api/v1/agent/policy`, `/api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `/api/v1/agent/audit`.
- Delegated agent MCP endpoint: `POST /api/v1/agent/mcp` (default off; scoped `Authorization: Bearer tl_agent_...` tokens; tool `budget_health`).
- Human-only gates: the persisted budget narrative and hearing packet workpaper routes (`POST /api/v1/civicbudget/narrative`, `GET /api/v1/civicbudget/narrative/{narrative_id}`, `POST /api/v1/civicbudget/hearing-packet`, `GET /api/v1/civicbudget/hearing-packet/{packet_id}`), Agent Access policy/token/audit controls, and API docs (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`) are blocked for delegated agent Bearer tokens. Agent tokens are blocked on these routes; when `CIVICBUDGET_WORKPAPER_DB_URL` is configured, all four workpaper routes require a bearer token mapped in `CIVICBUDGET_AUTH_TOKEN_ROLES` (POST writes need `budget_admin`; GET retrieval accepts `workpaper_reader` or `budget_admin`), and the POST routes are stateless and need no token when persistence is not configured.
- Turning public agent access off also blocks the shared public routes `/`, `/civicbudget`, and the public budget helper POST routes for human visitors until it is turned back on; `/health` and `/robots.txt` remain available, and the persisted workpaper routes keep working. Public rate limiting uses one shared per-client bucket across discovery and the public routes (default 60 requests per minute, configured by the rate-limit environment variable documented in `docs/AGENT-API.md`).

The existing bearer token contract (`Authorization: Bearer <token>` with the `budget_admin` role mapped in `CIVICBUDGET_AUTH_TOKEN_ROLES`; missing/invalid token returns `401`, insufficient role (including `workpaper_reader`-only tokens) returns `403`, unconfigured auth returns `503`) gates the Agent Access operator routes. These Agent Access controls are part of the unreleased standalone service API on `main`, not the Windows app. See [docs/AGENT-API.md](docs/AGENT-API.md) and [install-manifest.json](install-manifest.json).

## Documentation

- [User manual](USER-MANUAL.md)
- [Documentation index](docs/index.html)
