# Validation · 3.1.0

| Check | Result |
| --- | --- |
| Python with Pillow | 15 tests passed, including a clean install and static checks of metadata, routing priority and section links |
| Node 24 web fixture | Scene inventory and simulated callbacks passed |
| Economy demo | New players reaching the target increased from 0 to 971 in 1,000 matched synthetic trials |
| Chromium gate | Reported passing separately on 3.0.0. Local 3.1.0 rerun blocked by a missing browser binary |
| Model activation, quality and cost | Awaiting a fresh installed-arm run |

[Reproduce package checks](../README.md#verification). Static checks cannot prove that a model invokes the skill, reads the right section or fixes a live game.

## Installed-arm comparison

Freeze the commit. Use the same 15 prompts from [original](cases.json) and [regression](regressions.json), three fresh sessions each. Match the previous host, model revision, medium effort, tool permissions and empty project state. Disable plugins and memory. Install a clean copy with grading materials excluded. Send only the unchanged prompt without a slash command. Record host invocation events, guide reads, tool availability and actual use separately. Keep all failures.

Report activations across all 45 sessions for comparability. Also report the 42 relevant prompts separately and count false activations on the three unrelated rewrites. For audio interference and bot comparisons distinguish a gameplay guide read from a correct direct answer. Blind both graders and give them accurate per-run tool availability. Preserve raw defects and document corrections separately. Compare mean total tokens to the same baseline and flag overhead at or above 10%.

This rerun measures a change on known written tasks. Reserve unseen tasks and real project fixtures for independent validation before drawing conclusions about generalisation.
