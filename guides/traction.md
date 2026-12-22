# Diagnose traction before prescribing growth

Platform guidance changes. Open the current primary source for the target platform and record the date. Keep platform-defined metrics separate from custom analytics. Treat every proposed intervention below as a hypothesis.

## Platform differences

- [Roblox discovery](https://create.roblox.com/docs/discovery) describes play-through, early exits, play across days and intentional co-play among its signals. Compare acquisition sources and devices. Check [retention](https://create.roblox.com/docs/production/analytics/retention) and [relevant benchmarks](https://create.roblox.com/docs/cloud/guides/analytics/benchmarks) where accessible. Never claim every signal has equal weight.
- [Steam visibility](https://partner.steamgames.com/doc/marketing/visibility) distinguishes direct visibility signals from useful marketing outcomes. Wishlists generally help reach interested people through notifications, with specific visibility exceptions. Raw traffic and page conversion are not direct visibility factors. Check [tags](https://partner.steamgames.com/doc/store/tags) and [festival requirements](https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest) before proposing a demo campaign.
- [Fortnite Discover](https://dev.epicgames.com/documentation/fortnite/how-discover-works-in-fortnite) describes attraction, engagement and satisfaction. Use its own definitions. For mobile, browser or console verify the actual channel, storefront and campaign objective. Avoid transferring ranking rules between platforms.

## Diagnostic map

| Symptom | Competing explanations | Cheapest useful check |
| --- | --- | --- |
| Few impressions | Small reachable audience, poor classification or ineligible listing | Inspect eligibility, tags and where comparable games are actually found |
| Impressions but few starts | Unclear promise, wrong audience or device mismatch | Ask target players what they expect from the listing before showing gameplay |
| Starts but no control | Loading, crash, permissions or tracking regression | Compare cold load traces and a clean-device recording |
| Control but no first outcome | Confusion, excessive difficulty or uninteresting task | Observe a new player without coaching and ask what they expected |
| Outcome but no replay | Complete experience, weak choice or slow reset | Offer a natural stopping point and observe voluntary replay |
| Repeat play but few returns | Satisfied completion, missing continuity or lost state | Compare returning save state and interview players who stopped |
| Friends leave quickly | Failed joins, mismatched progress or social friction | Test a pair joining late, separating and rejoining |
| More clicks but worse play | Misleading creative or shifted traffic | Compare first outcomes per eligible exposure within the same source |

## Launch plan

Choose one primary audience, their usual discovery surface and one reachable channel. Write two truthful hooks for the same build. Show the playable verb early. Compare each hook with what a player can actually do. Define the next action, attribution method and an affordable pilot. Use creator outreach, community demos or paid tests only where appropriate and authorised.

Before release verify cold start, crash reporting, input support, save recovery, moderation, listing accuracy, telemetry and rollback. During rollout compare cohorts by source, platform and build. After launch prioritise the largest supported obstacle and recheck a later cohort. Avoid expanding spend on a broken first session.

## Measurement contract

Define an eligible population, unit, time zone, time window, event source and deduplication rule. Use minimal pseudonymous data and aggregate reports. Do not collect names, chat content or contact details. For each event record semantic trigger, allowed properties and how to verify it fires once. Test failed, retried and offline paths. Separate missing telemetry from genuine exits.

A custom first-session funnel might count unique eligible starters, control gained, meaningful action completed and voluntary replay within one fixed window. Each stage must be a subset of the preceding stage. Keep separate metrics for exposures, purchases and later returns. For daily retention specify calendar-day or elapsed-time definitions and include only cohorts old enough to return.

The [local checker](../scripts/funnel.py) summarises nested counts. It cannot check event ordering, attribution, randomisation or identity from aggregate inputs.

## Experiment card

- ID and hypothesis, including the strongest rival explanation.
- Target cohort, exclusions, baseline, one intervention and unchanged control.
- Primary metric with numerator, denominator and observation window. Include a quality guardrail such as load failures or accidental purchase attempts.
- Assignment unit, minimum worthwhile effect, sample plan and decision date. If friends affect one another, consider party or server allocation and account for clustering. Avoid stopping on the first positive day.
- Continue, revise and stop rules. A harmful regression can trigger immediate rollback. If traffic is insufficient, run observed sessions instead of promising statistical certainty.

For small playtests recruit intended players with appropriate consent. Give a neutral task, observe silently, then ask what they expected, why they chose an option and when they would stop. Record behaviour separately from interpretation. Avoid treating a few sessions as a population estimate.
