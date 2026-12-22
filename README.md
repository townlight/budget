# Townlight Budget

Townlight Budget Windows package, package `townlight-budget` `0.2.0`. Packaged with Windows beta 1.13.0.2; not a standalone software release. See the [GitHub release](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.2).

Depends on exact `townlight-core==1.3.0.dev4`.

## Windows 1.13.0.2 current release

Townlight for Windows 1.13.0.2 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.2) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.2/ACCEPTANCE-Windows-1.13.0.2.md).

Townlight Windows 1.13.0.2 is a signed Suite package; Data, Budget, and Grants were first bundled in Windows 1.9.3.1 and remain in the current signed 1.13.0.2 Windows beta.

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.2](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.2).

Townlight for Windows 1.13.0.2 was tested on the exact signed installer: a fresh installation and upgrades from 1.10.0.1, 1.11.0.1, 1.12.0.1 and 1.13.0.1 passed, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

## Scope

Uses existing roles and records:

- Profile labeled Townlight Inspections candidate (it installs all 22 modules)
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
