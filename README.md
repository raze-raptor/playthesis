![Playthesis — Game design, playtesting and release tools for AI agents](assets/header.png)

[Install](#install) · [20-second demo](assets/demo.mp4) · [Engine adapters](integrations/README.md) · [Benchmark kit](bench/README.md) · [Release notes](CHANGELOG.md) · [Brand assets](BRAND.md)

Playthesis is a portable agent skill for game developers. Start with a player problem, a build or a research question. The agent selects a focused workflow, asks about decisions that would change the work and identifies the evidence needed to verify a fix.

**Version 3.1.0** · One skill entry point · Five bundled specialist workflows · Optional local tools

## What changes in 3.1

Short bug reports and test-plan requests now have explicit routes. Audio interference and bot comparisons go directly to [gameplay](guides/gameplay.md), even without a project checkout. Automatic selection depends on the host. See [validation and limitations](bench/VALIDATION.md).

## Gameplay workflow

Ask the agent to “improve the first session without breaking existing progress”. It traces the current loop, compares mechanics that fit the world and checks how the chosen change handles interruption, retries and returning players. [See the gameplay workflow](guides/gameplay.md).

[Run the regression suite](bench/README.md) or [download the 2.0 baseline](https://github.com/raze-raptor/playthesis/archive/ce23d49284592e3a34aa88741aea2b14e4efe54a.zip). The new workflow has no measured advantage yet.

## Install

```sh
npx skills add raze-raptor/playthesis
```

For a local copy, download or clone this repository and run the following from its root. Replace the destination with the host's skills directory. The installer refuses to overwrite an existing copy.

```sh
python scripts/install.py /path/to/skills
```

Alternatively, copy the entire repository into a directory named `playthesis` under the host's skill folder. Start a fresh session. Read the [compatibility notes](SUPPORT.md) for requirements, manual updates and troubleshooting.

## Start with a decision

| Goal | Prompt |
| --- | --- |
| Test an idea | Use Playthesis to compare two audiences for a ten-minute co-op game. Ask only about decisions that would change the prototype. |
| Fix a first session | Review this recording and funnel. Separate loading failures from unclear objectives. Return one experiment with a stop rule. |
| Plan a multiplayer feature | Write the smallest playable story for a shared gate. Include simultaneous use, disconnection and recovery. |
| Check a build | Compare these two scene exports and frame captures. Identify changed objects and propose a controlled rerun. |
| Review the full project | Run a full Playthesis review. Combine overlapping findings into a prioritised backlog. Flag missing evidence and keep the project unchanged. |

## A balance problem in 20 turns

A player starts with five coins, pays three to act and earns one to six. Can a newcomer afford a 40-coin upgrade? Run both inputs against the same random draws.

```sh
python scripts/inspect_game.py economy examples/economy.json
python scripts/inspect_game.py economy examples/rebalanced.json
```

![Simulation comparison showing zero of 1,000 runs reaching the target at a cost of three and 971 at a cost of one](assets/experiment.svg)

In the original simulation 315 runs ran out of funds to take another action. Lowering the entry cost to one removed that trap in the fixture. The next question is whether a recovery action would preserve a more interesting choice. These are simulation results, not observed player outcomes or a measure of AI quality.

[Inspect the assumptions](guides/econova.md) · [Watch the silent walkthrough](assets/demo.mp4) · [Try the onboarding example](examples/hatchery.md)

## Choose a workflow

| Work | Resources |
| --- | --- |
| Define the player and opportunity | [Discovery interview](guides/interview.md) · [Market research](guides/market.md) · [Video evidence](modules/reelwise/workflow.md) |
| Design the experience | [Mechanics and stories](guides/design.md) · [Narrative](guides/loreloom.md) · [First 30 seconds and cinematics](guides/game-feel.md) |
| Produce and inspect | [Milestones](guides/stagecraft.md) · [Engine tools](integrations/README.md) · [Frame budgets](guides/framewise.md) |
| Refine presentation | [3D reference checks](modules/claylock/workflow.md) · [Visual UX](modules/tellspot/workflow.md) · [Audio feedback](modules/cueprint/workflow.md) |
| Keep work consistent | [Project memory](guides/continuum.md) · [Workflow development](modules/iterforge/workflow.md) · [Review perspectives](guides/crosscheck.md) |
| Verify and ship | [Testing](guides/proofplay.md) · [Launch](guides/launchpad.md) · [Retention](guides/pulse.md) |

Use one route for a small task. A full review checks applicable areas and shares evidence across them. The specialist modules ship in this repository. No extra skill installations are necessary.

## Verification

Run the checks from the repository root with Python 3.10+ and Node 18+. Install Pillow for pixel and mask tests.

```sh
python -m unittest discover -s tests -v
node tests/web.mjs
```

[Local test record](bench/VALIDATION.md) · [Agent evaluation protocol](bench/README.md) · [Contribute](CONTRIBUTING.md) · [Roadmap](ROADMAP.md)

## Licence

[Zlib](LICENSE) permits commercial use and redistribution. Keep the notice in source distributions, mark altered versions and do not claim authorship of the original. Projects created with this skill retain their own licensing arrangements.
