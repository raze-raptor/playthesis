# Stagecraft · Milestone decisions

Select the current stage using evidence. A small change can enter at its first affected stage. Do not force every request through planning.

| Stage | Produce | Exit evidence | If blocked |
| --- | --- | --- | --- |
| Discovery | Audience, occasion and constraints | Decision owner confirms material unknowns or delegates them | Ask one concrete trade-off |
| Market | Dated alternatives and counterexample | Reachable audience and falsifiable difference | Narrow the segment |
| Concept | Player promise and rejection condition | Target players can explain the choice unaided | Change the pitch or action |
| Design | Loop, stories, cuts and recovery | One playable path with observable checks | Remove a dependency |
| Architecture | State owners, data lifetime and device budgets | Spike proves the riskiest dependency or exposes its limit | Swap design or technology |
| Prototype | One complete decision and consequence | Reproducible run on target input | Keep temporary art and fix the blocker |
| Playtest | Observations, errors and alternatives | Player behaviour supports or rejects the hypothesis | Revise one variable and rerun |
| Production | Repeatable content pipeline | A second asset or feature meets the same checks at feasible cost | Reduce variety or improve tooling |
| Release | Candidate, monitoring, rollback | Critical paths and migration recovery tested, owner approves | Hold deployment |
| Live | Cohort review and support triage | Named decision tied to a measured change | Pause expansion and investigate |

For each transition record expected evidence, actual artifact, confidence, unresolved risks and the next owner. Use pass, revise, blocked or stop. A deadline is a constraint, not evidence. In parallel work define exclusive file ownership, shared schemas and integration order. Prefer reviewable changes and keep a recovery point before migration.

**Example** — A shared gate works for two players but locks permanently after one disconnects. Stay at prototype. Reproduce with two clients, assign gate state to the server, add an exit transition and retest a late join. Defer decorations until the state machine survives both cases.
