# Townlight Budget 0.2.0 User Manual

Townlight Windows 1.13.0.3 is a signed Suite package; Data, Budget, and Grants were first bundled in Windows 1.9.3.1 and remain in the current signed 1.13.0.3 Windows beta.

## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

Townlight Windows 1.13.0.3 is a signed Suite package; Data, Budget, and Grants were first bundled in Windows 1.9.3.1 and remain in the current signed 1.13.0.3 Windows beta.

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

## Roles

Current roles: city-staff/admin review; clerk/admin records adoption; local-admin approves the queue. Resident export is via configured Portal Datasets.

## Prepare and import

In the profile labeled Townlight Inspections candidate (it installs all 23 modules), select Budget. Existing city-staff/admin users import a UTF-8 CSV with this exact header:

`department,account_code,description,prior_year_amount,proposed_amount`

Example: `0100,05100,Office supplies,1234.50,1250.00`

Use leading zeros where needed and two decimal places. Any row error across the file rejects the whole import.

## Review and revision file

Review amounts in exact cents. City-staff/admin review checks the finance checkbox, then downloads `budget-revision.txt`. The staff workpaper (a staff working document that is never published) is reusable. A standalone API supports narrative and checks.

## Council and public packet

In Meetings, clerk/admin records adoption: selects the public candidate agenda item, includes the unchanged file in the approved public council packet, and records the council motion and roll call. In Budget, select the meeting, approval, and motion; confirm carried with the reviewed public summary.

## Queue and Portal Datasets

A local-admin approves the queue. A resident downloads CSV, JSON, dictionary, and summary from configured Portal Datasets. Queued means pending delivery.

## Correct a draft

Create a new revision with new approval evidence: corrected CSV, new city-staff/admin review, new finance checkbox, new `budget-revision.txt`, new packet/motion/roll call, and new Budget confirmation. Do not reuse prior approval evidence.

## Scope

Budget handles a council adoption record only. Accounting, payroll, and ERP remain external.

## IT / Technical Guide

### Runtime

The standalone API runs as a local Python service on the city host. The Windows suite runtime supplies the adoption workflow.

### Dependency

The packaged Windows beta 1.13.0.3 uses `townlight-core==1.3.0.dev4`. The current source on `main` uses `townlight-core==1.3.0.dev6`. The standalone API serves workpapers. The Windows suite runtime supplies the adoption workflow.

### API Endpoints

- `GET /`
- `GET /health`
- `GET /civicbudget`
- `POST /api/v1/civicbudget/line-items`
- `POST /api/v1/civicbudget/narrative`
- `GET /api/v1/civicbudget/narrative/{narrative_id}`
- `POST /api/v1/civicbudget/memo`
- `POST /api/v1/civicbudget/hearing-packet`
- `GET /api/v1/civicbudget/hearing-packet/{packet_id}`
- `POST /api/v1/civicbudget/resident-summary`
- `POST /api/v1/civicbudget/gfoa-review`

Set `CIVICBUDGET_WORKPAPER_DB_URL` to enable local SQLAlchemy-backed narrative and hearing packet workpaper records; when enabled, those four workpaper routes require a bearer token mapped in `CIVICBUDGET_AUTH_TOKEN_ROLES` (`budget_admin` for writes, `workpaper_reader` or `budget_admin` for retrieval). If the variable is not set, Townlight Budget keeps deterministic stateless behavior and retrieval endpoints return actionable configuration guidance.

## Supporting Architecture

![Townlight Budget architecture](docs/architecture-civicbudget.svg)

The architecture is intentionally local and conservative in v0.2.0. Staff provide budget facts from official systems. Townlight Budget creates reviewable drafts, checklists, and optional local workpaper records. Finance staff approve outputs. Future releases can add read-only ERP imports, Townlight Meetings packet handoffs, and Townlight Data transparency publishing without changing the boundary that official decisions remain with municipal staff.

## Agent-Ready Standard v1.0

### For Non-Technical Users

Townlight Budget publishes a small public discovery surface for automated assistants: `/robots.txt`, `/llms.txt`, and a read-only OpenAPI description at `/api/v1/public/openapi.json`. Public agents can read the root status JSON and the public budget page at `/civicbudget`, and use the public budget helper POST routes (`/api/v1/civicbudget/line-items`, `/memo`, `/resident-summary`, `/gfoa-review`). AI model training crawlers are off by default.

Staff can turn public-agent access on or off and set a per-minute rate limit through the authenticated Agent Access API (`/api/v1/agent/policy`). These Agent Access controls are part of the unreleased standalone service API on `main`, not the Windows app. Turning public-agent access off also pauses the shared public routes (`/`, `/civicbudget`, and the public budget helper POST routes) for human visitors until it is turned back on; `/health` and `/robots.txt` stay available, and the persisted workpaper routes keep working. Delegated agent access is off until a staff operator mints a scoped token and enables it. The persisted budget narrative and hearing packet workpaper routes (`POST /api/v1/civicbudget/narrative`, `GET /api/v1/civicbudget/narrative/{narrative_id}`, `POST /api/v1/civicbudget/hearing-packet`, `GET /api/v1/civicbudget/hearing-packet/{packet_id}`), Agent Access controls, and API documentation pages are blocked for delegated agent tokens. Agent tokens are blocked on these routes. When `CIVICBUDGET_WORKPAPER_DB_URL` is configured, all four workpaper routes require a bearer token mapped in `CIVICBUDGET_AUTH_TOKEN_ROLES` (POST writes need `budget_admin`; GET retrieval accepts `workpaper_reader` or `budget_admin`), and the POST routes are stateless and need no token when persistence is not configured; Agent Access controls require `budget_admin`.

### For IT and Technical Staff

- Discovery endpoints: `GET /robots.txt`, `GET /llms.txt`, `GET /api/v1/public/openapi.json`.
- Public routes (policy and shared per-client rate limit): `GET /`, `GET /civicbudget`, and `POST /api/v1/civicbudget/line-items`, `POST /api/v1/civicbudget/memo`, `POST /api/v1/civicbudget/resident-summary`, `POST /api/v1/civicbudget/gfoa-review`; `GET /health` and `GET /robots.txt` are exempt.
- Persisted workpaper routes (agent tokens blocked; not public and not rate-limited): `POST /api/v1/civicbudget/narrative`, `GET /api/v1/civicbudget/narrative/{narrative_id}`, `POST /api/v1/civicbudget/hearing-packet`, `GET /api/v1/civicbudget/hearing-packet/{packet_id}`. Agent tokens are blocked on all four. When `CIVICBUDGET_WORKPAPER_DB_URL` is configured, all four routes require a bearer token mapped in `CIVICBUDGET_AUTH_TOKEN_ROLES` (POST writes require `budget_admin`; GET retrieval accepts `workpaper_reader` or `budget_admin`); the POST routes persist a workpaper when configured (stateless otherwise) and need no token when persistence is not configured.
- Operator controls (human operator bearer session: `Authorization: Bearer <token>` with the `budget_admin` role mapped in `CIVICBUDGET_AUTH_TOKEN_ROLES`; missing/invalid token 401, insufficient role (including `workpaper_reader`-only tokens) 403, unconfigured auth 503; API-only on unreleased `main`, dedicated UI/CLI pending): `GET/PUT /api/v1/agent/policy`, `GET/POST /api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `GET /api/v1/agent/audit`.
- API docs and docs assets (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`): agent tokens blocked.
- Delegated MCP endpoint: `POST /api/v1/agent/mcp` (JSON-RPC 2.0; default off; scoped `Authorization: Bearer tl_agent_...` tokens; tool `budget_health`).
- Environment defaults: `CIVICBUDGET_PUBLIC_AGENTS_ENABLED` (default `true`), `CIVICBUDGET_AI_TRAINING_ALLOWED` (default `false`), `CIVICBUDGET_DELEGATED_AGENTS_ENABLED` (default `false`), the rate-limit variable documented in `docs/AGENT-API.md` (default `60`), `CIVICBUDGET_AGENT_ACCESS_PATH` (sidecar path). Invalid boolean values fail closed; invalid rate-limit values fall back to 60; once the sidecar exists, it wins over environment defaults.
- See [docs/AGENT-API.md](docs/AGENT-API.md) for the full route and policy reference, and [install-manifest.json](install-manifest.json) for the Windows 1.13.0.3 Level 1 manifest.

### Architecture

```mermaid
flowchart LR
  Agent["Public agent or delegated MCP agent"] --> Discovery["Discovery: /robots.txt, /llms.txt, /api/v1/public/openapi.json"]
  Agent --> Public["Public routes: /, /health, /civicbudget, public budget helper POST routes"]
  Operator["Human operator (budget_admin bearer role)"] --> Controls["Agent Access API: policy, tokens, audit"]
  Controls --> Store["Agent Access sidecar (policy, tokens, audit log)"]
  Store --> Policy["Public-agent OFF switch and shared rate limit"]
  Policy --> Public
  Agent --> MCP["POST /api/v1/agent/mcp (scoped Bearer, default off)"]
  Store --> MCP
```
