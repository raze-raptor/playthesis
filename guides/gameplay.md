# Gameplay changes in an existing project

Use only the sections touched by the change. For a new project start at the design decision. Keep one short working record per risk with the initial state, action, expected outcome, observed outcome and evidence. Reuse it in the final review.

## Trace the existing loop

Follow one real input through local feedback, authority, persistence and presentation. Find who owns ongoing actions and who can reset them. Inspect listeners, remounts, timers and disconnect handlers. Run the unmodified path with a fixed save and seed. While an action is held, trigger an unrelated state refresh. Then interrupt it deliberately. Expect the first action to continue and the second to cancel once without granting a reward. Check a rapid follow-up under latency.

Classify failures as existing, introduced or uncertain. Fix a reproduced in-scope blocker before layering features over it. Keep the failing case as a regression test. Report unrelated defects separately. If the baseline cannot run, trace a concrete sequence through source and label the prediction.

## Choose a mechanic

For open design work identify the player's fantasy, current verb, distinctive asset and missing decision. Consider three materially different actions, including a small change to the existing loop. Compare each on thematic fit, choice on repetition, accessibility, implementation cost and failure risk. If changing nouns makes the idea fit any game, use an existing world rule to change how it plays. Keep the simplest strong candidate and give one reason the runner-up lost. Skip ideation for specified fixes.

Example — in a sailing game, compare a timed button challenge, predicting wind from flags and sharing a tow line. Wind prediction lets a solo captain learn a skill from scenery already visible. Prefer towing if cooperation is the goal and the solo fallback is proven. Test whether a new player can predict the second gust without another prompt.

Write one story with a visible consequence. What changes on attempt five? What unfinished choice would invite a voluntary return after a break? Remove rewards temporarily to expose busywork. Treat return intent as a hypothesis. Define a cohort, return window and harm signal such as abandonment before testing a retention claim. For market-sensitive decisions use the market guide and identify an observation that would reverse the choice.

## Exercise the intersections

For missed beats, compare solo and crowded play with the same cue schedule. Capture local and remote listener output separately. End one attempt early and verify each listener’s prior settings.

Run applicable paths against production handlers with controlled dependencies. Keep assertions independent of implementation. A fake service may change delivery order or fail. It must never implement the game rule being tested.

| Trigger | Inject during real action | Required observation |
| --- | --- | --- |
| Persistent progress | Failed load, then leave | Unknown data stays protected. No default overwrite. New profile requires confirmed absence. |
| Reward or spend | Drop acknowledgement after commit, replay request, reconnect | Reconcile by stable operation ID. Exactly one durable effect, verified by fresh read. |
| Concurrent sessions | Delay old write past a newer save and simulate shutdown | Stale writer cannot replace newer progress. Bound retries, preserve pending state and expose recovery. |
| Input | Short tap, repeated press, delayed response and focus loss | Count accepted, rejected and pending actions. No silent loss or stuck controls. Distinct valid taps remain distinct. |
| Multiplayer sound | Start a neighbour's loop mid-cue, interrupt, then respawn | Listener can identify local cue. Restore prior mix on all exits. Equivalent timing information survives mute. |
| Responsive UI | Narrow phone, platform insets, large text and reopen | Check actual interactive bounds against usable area and hit-test edge controls. Preserve focus and a reachable exit. |

On Roblox trace LocalScript to server validation and back. Use isolated stores and two test clients where available. Check PlayerGui after respawn, device safe areas and local audio separately. Compare Rojo source with the target place before recommending sync. Never test failures against production player data. For other engines map the same responsibilities to their input, network, persistence and scene lifecycle.

## Play and measure

Replay a common seed with a novice who misses the first cue, an impatient player who taps twice, a competitive player who optimises the shortest route and a returning player with partial progress. Record first meaningful choice, first failure, recovery, repeat decision and time to the next distinct action. Separate waiting from decisions. Compare identical scripts across builds. Simulations cannot establish enjoyment.

Before changing a hot path choose a target device, scene, player count and budget from project requirements. Otherwise use baseline variability from repeated runs as a provisional tolerance and label it. Compare warm runs with equal duration and load. Inspect p95 frame time, update count, network calls or retained connections as appropriate. Repeat open/close or respawn cycles and check counts return to baseline. Investigate regressions before adding polish. Without a profiler report operation counts and leave frame rate unverified.

## Challenge the result

Review the diff from a fresh starting state without relying on the implementation summary. Try to disprove the highest-risk claim with a different sequence. Verify an adjacent unchanged path. For failures reduce to a minimal reproduction, fix within scope and rerun both. Preserve clear hierarchy, readable next actions, accessible cues and skippable celebrations. Stop expanding scope once acceptance checks hold. Report unresolved risks and the exact next engine check.

### Optional trace check

Run `python scripts/check_trace.py examples/session.jsonl` from the skill root. Replace the [synthetic example](../examples/session.jsonl) with a chronological JSON Lines export from a test fixture. Use one profile and opaque IDs. Log one start per logical action, then cancelled, rejected or accepted. An accepted action must produce one applied event from the authoritative effect handler. Omit transport retries. Record refresh after unrelated rendering with the actual list of active IDs. Record loaded for confirmed reads or confirmed new profiles, load_failed for unknown state and saved for actual durable commits with increasing integer revisions.

The checker rejects missing resolutions, duplicate effects, unexpected cancellations during refresh and stale revisions. It checks supplied events only. A missing event stream, a dishonest logger or an unobserved backend write cannot establish safety. Use fresh reads and separate assertions for balances and ownership.
