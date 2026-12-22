# Worked case · The hatchery

All counts and observations here are fictional. This illustrates a decision, not evidence about the Roblox market.

**Brief** — A solo developer has a mobile Roblox prototype. Players collect fossils, choose an incubator and hatch a dinosaur. The developer wants to add twenty species because few players hatch twice.

**Ask first** — Does “few” mean a small share of everyone joining, or a small share of people who already hatched once? Is the first hatch recorded when the animation starts or when the server grants the dinosaur? Those answers determine whether to inspect onboarding, telemetry or repeat appeal.

## Evidence and decision

Assume the event is a confirmed grant. In the [sample](funnel.csv), 200 first-time mobile players started, 160 gained control, 64 hatched and 48 voluntarily started another egg within ten minutes. Only 24% of starters repeated, but 75% of successful hatchers did. The largest observed loss is between control and hatch. That does not establish why.

E1 is the funnel. E2 is an illustrative observation of a player circling the incubator looking for a prompt. H1 predicts that a clearer action will help. H2 predicts players simply lack enough fossil pieces. Inspect inventories and observe the route before changing the UI. Defer the species expansion.

## Playable slice

**Promise** — Discover which dinosaur your fossil becomes. Choose a quick hatch for a familiar species or investigate clues before committing to a mystery egg. Test with two outcomes, one plot and no store. Preserve voluntary exploration.

**S1 · P0 · E1, H1** — As a first-time player holding a complete fossil, I want to recognise the incubator I can use so I can start my first hatch without a tutorial.

- Given a complete fossil, when I approach my incubator, then one prompt names the available action and its cost.
- Given missing pieces, when I inspect the incubator, then it shows the shortfall and a route back without spending anything.
- Given touch or controller input, when I focus the prompt, then its label and action remain reachable without hover or audio.
- Verify on a narrow screen and with a controller. Track eligible prompt display separately from accepted activation. Exclude automatic navigation.

**S2 · P0 · depends on S1** — As a player whose connection drops during a hatch, I want my confirmed dinosaur back so I can safely retry.

- Given a grant completed before disconnect, when I rejoin, then I see one dinosaur and one debit.
- Given an unknown result, when I retry the same operation, then the server resolves it once and the UI reports the final state.
- Given muted playback, when the result arrives, then readable text confirms the outcome.
- Verify against a mock ledger and a two-client rejoin test. Exclude trading.

## Experiment X1

Compare the current prompt with a clearer action label. Keep cost, layout and species fixed. Observe new players first. If H2 explains the misses, stop and test the collection route instead. Otherwise compare confirmed first hatches per eligible starter within ten minutes, alongside control-to-hatch conversion. Guard against accidental starts and duplicate debits. Stop immediately on a duplicate debit. Agree a worthwhile lift and sample plan before rollout. No result is claimed.

**Transfer** — In a premium puzzle demo, replace the hatch with the first independently solved puzzle. Observe whether players explain the rule and choose a second puzzle. For a finite demo, ask whether the experience matched the store promise rather than requiring daily returns.
