# Continuum · Project memory and context budgets

Use only when project memory is wanted or already in use. Keep it inside the chosen project. Run from the installed skill directory with an explicit target path. Existing files are preserved. Choose an existing trusted workspace.

```sh
python scripts/project.py init /path/to/project
python scripts/project.py note /path/to/project --section decisions --text "D3 | Cooperative door | solo fallback needed | revisit after two-client test"
python scripts/project.py brief /path/to/project --section project --limit 1800
```

The optional .playthesis folder holds project, vision, art-direction, game-design, decisions, constraints and handoff notes. Use research, user-stories, benchmarks and playtests for supporting records. Choose what belongs in version control with the team. Never save player identifiers, tokens, conversation dumps or confidential recordings. Keep private notes out of public commits.

**Start** — Read the latest handoff and the relevant section. Compare the recorded build with the checkout. Treat a clipped brief as an index. Open the full relevant entry before relying on a constraint. Prefer the current owner decision when a record is stale and log the superseded ID.

**During** — Give each decision and experiment an ID. Note the owner if known, affected systems, evidence path, failure condition and next check. Separate observed state from suggestions. Append corrections. When multiple contributors are present, use separate named notes and reconcile conflicts before updating shared decisions.

**Finish** — Record build, changed files, actual checks, blocked checks, next task and rollback. Another developer should be able to resume without the chat. Review-only work can return a proposed note without writing.

## Keep reads small

Quick tasks start with one guide and the matching method. For a full review maintain a compact shared evidence table and request only changed areas. Prefer scene deltas to repeated full exports. Reuse reviewed evidence only if its source and assumptions still hold.

```sh
python scripts/project.py cache /path/to/project --source demo-v1 --text "Local fixture. Input costs changed."
python scripts/project.py lookup /path/to/project --source demo-v1 --days 7
```

The source identifier indexes an append-only local summary. The seven-day default is a convenience. Recheck live platform rules, changing prices and changed builds immediately. A cache hit is never independent corroboration.
