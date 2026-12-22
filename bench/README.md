# Paired agent evaluation · 3.0.0

The [nine cases](cases.json) are a public calibration set. Freeze the release and add a private holdout before making a performance claim. Keep the case rubrics and grading files outside the tested workspace. For a true holdout, use unpublished tasks and fixtures. Do not give either arm access to grading code or answer keys.

1. Run `python bench/score.py prepare results.csv --runs 3` to create 54 rows. Use a fresh path.
2. Open isolated sessions with identical model version, reasoning effort, tools, time limit and initial project. The baseline has no Playthesis or standalone copies. Install this release only in the skill arm. Disable cross-session memory. Counterbalance execution order. Give both arms exactly the prompt field. Record actual activation separately. Keep forced invocation as a separate study.
3. Save outputs and traces privately. Include timeouts and failed attempts. Use one configuration per file. For each row set model to its exact configuration, evidence to an opaque artifact ID, tokens to measured total input plus output, seconds to elapsed time, defects to confirmed distinct issues and completed to 1 or 0. Never guess missing usage. Leave incomplete data unscored until available.
4. Blind graders to the condition. Score the four checks in order as a string such as 1011. Preserve leading zeros in spreadsheet software. Define defects and completion before grading. Reconcile disagreements against evidence. Track serious failures separately.
5. Run `python bench/score.py score results.csv`. Report all cases, per-case differences, failures, costs and uncertainty. The means are descriptive and do not establish significance. Review screenshots or behavioural traces for production coding tasks. These short cases cannot establish end-to-end engine performance.

**Results status** — No agent comparison has been run for this release. The test suite exercises the score calculator with synthetic records. Publish actual measurements only with model IDs, commit, prompts, repeat count and limitations. Do not publish private projects or personal traces.

## Regression suite

Run the [six scenarios](regressions.json) separately. Three repetitions produce 18 pairs. For a blind study, keep this directory outside both agent workspaces, including the installed skill copy. Give each agent only the prompt. Score each check against observable work. Missing proof earns zero. Use a separate fresh file to compare 2.0 against the same baseline.

```sh
python bench/score.py prepare regression.csv --suite regression --runs 3
# Populate rows using the protocol above before scoring.
python bench/score.py score regression.csv --suite regression
```

For implementation comparisons use an unseen project and the same external tests for every arm. Freeze the build, initial state, input playback, device and fault schedule. Randomise anonymous labels per pair. Preserve all runs including failures. Compare within-pair score differences, median and range. Report unavailable visual or playtest categories separately and use the same applicable weights for both arms. Require live verification before making claims about feel or real persistence.

Suggested full-project targets are 80/100 overall, 8/10 each for originality and reliability, and less than 10% token overhead against baseline. Register these before testing. They are goals, not measured results. The short binary suite cannot establish those project scores.
