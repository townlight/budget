# Townlight Budget

Townlight Budget, packaged with the Townlight Windows beta, helps city staff review budgets, prepare hearing packets and record the adopted budget. [A Fork Commons project](https://forkcommons.org/townlight.html#shipping-now).

Townlight Budget Windows package, package `townlight-budget` `0.2.0`. Packaged with Windows beta 1.13.0.3; not a standalone software release. See the [GitHub release](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

Depends on exact `townlight-core==1.3.0.dev4`.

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

## Documentation

- [User manual](USER-MANUAL.md)
- [Documentation index](docs/index.html)
