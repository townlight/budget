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

The packaged Windows beta 1.13.0.3 uses `townlight-core==1.3.0.dev4`. The standalone API serves workpapers. The Windows suite runtime supplies the adoption workflow.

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

Set `CIVICBUDGET_WORKPAPER_DB_URL` to enable local SQLAlchemy-backed narrative and hearing packet workpaper records. If the variable is not set, Townlight Budget keeps deterministic stateless behavior and retrieval endpoints return actionable configuration guidance.

## Supporting Architecture

![Townlight Budget architecture](docs/architecture-civicbudget.svg)

The architecture is intentionally local and conservative in v0.2.0. Staff provide budget facts from official systems. Townlight Budget creates reviewable drafts, checklists, and optional local workpaper records. Finance staff approve outputs. Future releases can add read-only ERP imports, Townlight Meetings packet handoffs, and Townlight Data transparency publishing without changing the boundary that official decisions remain with municipal staff.
