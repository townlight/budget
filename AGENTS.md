<a id="civicbudget-agent-instructions"></a>

# Townlight Budget Agent Instructions

Describe the standalone workpapers and Windows suite workflow accurately. The suite records staff review and council adoption against an exact saved revision. Accounting, payroll, and ERP remain external. Run `bash scripts/verify-release.sh` before push.

Agent-Ready Standard v1.0 surfaces live in `townlight_budget/agent_ready.py` with tests in `tests/test_agent_ready.py`, manifest `install-manifest.json`, and docs `docs/AGENT-API.md` / `docs/llms.txt`; run `bash scripts/verify-release.sh` and `python -m pytest tests/test_agent_ready.py -q` before push.

## CHECK TESTS TWICE RULE (Scott, Dec 10 2026) - every project, every agent, every time

Check every test twice before you run it, dispatch it, or build on it. Every time. No exceptions.
- Check 1: re-read the test against the code it tests. At each step: what process is running, what state exists, what happened just before (stops, restarts, in-memory vs saved state, timing, machine load).
- Check 2: confirm it another way before spending CI time, a long run, or money: a local run, a fixture test, or a written step-by-step trace.
- Only then run it. In your report, say what each check covered.
- Why: bad tests cost Scott time, usage, effort and money (Dec 10 2026: two rounds of hour-long CI exit runs failed only because of test mistakes a careful trace would have caught).
- Put this rule in every brief, handoff and prompt that you give to another agent.
