# Proofplay · Verify before closing

For competing audio, interrupted input, save recovery or comparing scripted players, start with [gameplay](gameplay.md). Use this checklist only if further verification is needed.

Assign a stable ID to each requirement. Write an observable precondition, action and expected state before editing. For an existing bug run the failing path on an isolated fixture. If reproduction is unavailable, say why. Preserve player data and use test doubles for purchases.

1. Record commit or build, device, seed, initial save, network conditions and required tools.
2. Pick the cheapest reliable check. Validate data and pure logic first, then scene structure, integration and finally actual player behaviour. No lower layer proves a higher one.
3. For a state change cover success, rejection, retry, duplicate delivery, timeout and recovery. For UI compare first use, repetition, narrow layouts, keyboard or controller and mute. For multiplayer inspect authoritative and each client view independently.
4. Capture commands, exit codes, observed values, evidence references and failed attempts. Rerun the original and a neighbouring case from clean state. A flaky result stays unresolved until characterised.
5. Report pass, fail, blocked or untested per check. If a required check fails, revert the offending change in the working copy when safe, or describe the rollback. Never revert unrelated work.

| ID | Expected | Evidence | Verdict |
| --- | --- | --- | --- |
| G1 | One key opens one gate | Automated fixture asserts the status changes | Pass only after execution |
| G2 | Rejoin preserves state | Requires persistence and a second session | Untested in this fixture |

Run the package checks with `python -m unittest discover -s tests -v`. Use [the adapters](../integrations/README.md) for application checks and [the benchmark](../bench/README.md) for agent behaviour. Never substitute one for another.
