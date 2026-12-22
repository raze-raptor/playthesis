# From player need to playable slice

## One-page design brief

1. **Player and occasion** — Who is playing, on what device, alone or together, for how long and instead of what?
2. **Fantasy** — Write a sentence the player could repeat to a friend. Name the verb they can try immediately.
3. **Pillars** — Choose two or three observable principles. For each state a feature you would reject because it conflicts.
4. **Decision** — What does the player know? What can they do? What do they give up? What changes because of the choice? If one option always wins, redesign the trade-off.
5. **Feedback** — Show immediate cause and effect, readable consequences, failure recovery and a satisfying stopping point. Make important cues usable muted, without colour alone and with intended inputs.
6. **Scope** — Name the riskiest assumption, smallest complete test, production constraints and explicit exclusions. Check asset volume, server work, content cadence and team capacity.

## Test the experience

Use the [gameplay and cinematic review](game-feel.md) to inspect the first 30 seconds, progression, waits, social opportunities and action feedback. For reveals, plan anticipation, framing, rhythm, environmental response and pre-impact silence. Compare a first viewing with a repeat before locking the pacing.

## Model the loops

| Horizon | Describe | Stress test |
| --- | --- | --- |
| Moment | Input, response, skill or uncertainty | Is the action satisfying with rewards disabled? |
| Round | Goal, choice, outcome and next choice | Can a loss teach something? Is retry optional and quick? |
| Session | How decisions evolve and where to stop | What if a friend leaves or the session is interrupted? |
| Long term | Mastery, creation, collection, relationships or ending | Would a returning player understand what changed? |

Sketch first sight, first control, first meaningful decision, first consequence and next voluntary action. Mark blocking waits and prompts. Use actual timestamps when available. For a puzzle or narrative game preserve intentional discovery. Do not force a daily loop onto a finite experience.

## Systems worth checking

- **Multiplayer** — solo arrival, low population, uneven skill, late join, griefing, disconnection, rejoin and ownership of shared rewards. Trace what the client predicts and what the server confirms.
- **Economy** — map sources, sinks, balances and progression gates. Simulate novice, typical and expert paths. For constant rates, estimate actions to a target as the positive shortfall divided by net gain per action, rounded up. If net gain is nonpositive, flag the blocked path. Simulate variable rewards separately. Check duplicate grants and accidental loss.
- **Difficulty** — distinguish comprehension, dexterity and strategy. Test an expert shortcut, novice recovery and dominant strategies. Preserve meaningful challenge.
- **Community and safety** — design opt-in cooperation, privacy, moderation and reporting appropriate to the audience. Keep payment terms understandable and cancellation easy. Avoid coercive streak loss, misleading scarcity and paid relief for intentionally frustrating design.
- **Platform** — Roblox needs a usable empty server, touch reach and server-confirmed state. Browser games need a playable cold load, focus recovery and network interruption handling. Premium games need an honest store promise, input settings, saves and a representative first session. Choose only relevant checks.

## Story format

Write a story for an observable outcome. Describe the person by situation. Avoid personas invented as research findings.

> S-ID · Priority · Evidence ID or hypothesis · Dependency  
> As a [player in context], I want [capability] so I can [meaningful outcome].

Include a happy path, failure or edge case, and a relevant accessibility or input case. Use **Given** state, **When** action, **Then** observable result. Include a verification method, event if useful, and an explicit exclusion. Write separate tasks for code, art, audio, QA and analytics only where needed. A functional pass cannot prove a feature is fun.

Split work vertically into small playable outcomes. Order by dependencies and risk reduction. P0 proves the promise or prevents harm. P1 improves a proven loop. P2 can wait. Size comparatively and note uncertainty. Do not invent hours or deadlines. Cut scope before cutting recovery, accessibility or verification.

## Milestones

Prototype the uncertain decision with temporary assets. Move to a representative slice when players can make and explain that choice. Expand only after the loop, reliability and production effort are credible. For each milestone list the owner if known, pass criteria, blockers, rollback and what will deliberately remain unfinished.
