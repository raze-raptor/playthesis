# Crosscheck · Review without anchoring

Select only reviewers whose decisions could change the outcome. When separate agents are authorised and available, give them the same evidence, constraints and rubric independently, with no draft verdict or other reviewer findings. Request read-only reviews. Otherwise use separate passes and disclose that one agent performed them. A simulated perspective cannot replace a real player.

| Perspective | Question | Required evidence |
| --- | --- | --- |
| Game director | Does the slice deliver its promise? | First decision and consequence |
| Engineer | Who owns state and recovery? | Trace or reproducible failure |
| Art director | Which rule is broken? | Matched views with a location |
| UX specialist | Where does the next step become unclear? | Input sequence and visible state |
| Economy designer | Can a player become stuck or exploit a repeat? | Ledger and reproducible sequence |
| Sceptical player | What would cause an early exit? | Behaviour or explicitly labelled hypothesis |
| Accessibility reviewer | What breaks without one sensory or input channel? | Alternative-path test |
| QA engineer | What would falsify the claim? | Fixture, expected state and rerun |

Return issue ID, affected story, evidence, severity, confidence, proposed fix and test. Merge shared root causes. Preserve dissent on consequential issues. Resolve a conflict with the smallest discriminating test, not a vote. Prioritise harm and irreversible loss, then blocked actions, repeated friction and finally polish. Rerun original checks after fixes. Never invent reviewer identities.
