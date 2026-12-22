# Game feel and cinematic direction

Choose the relevant checks for a focused request. For a full game review cover all ten, marking each observed, proposed, untested or inapplicable with a reason. Use actual timestamps for footage and label suggested timings as proposals. Ask about a missing goal, intended emotion or repeat frequency only if it changes the design.

## Five gameplay checks

### 1. Make the first 30 seconds understandable

Record launch to first control separately from the first 30 seconds of control. Observe a new player without coaching. At spawn, what draws their eye? By 10 seconds, what have they tried? By 30 seconds, can they show the next action and explain its purpose? These are diagnostic checkpoints, not platform targets.

Use framing, contrast, an inviting object and a safe first attempt before a compulsory tutorial. Offer contextual help if needed. Test on a small touch screen and the intended alternative inputs. Separate slow loading from confusion. Record time to first purposeful action and whether help was needed.

### 2. Make progress worth pursuing

Show a near goal, progress towards it and what reaching it changes. Connect the first payoff to a new decision, ability, mastery challenge or creative possibility. Check the next session as well as the first. Ask “What are you working towards, and why?” Watch whether players choose to continue without a reminder. For a finite game, a satisfying ending can be the goal.

### 3. Remove dead time

Time the path from action to response, failure to retry and reward to regained control. Identify loading, networking, queues, repeated animations and empty travel. For each pause state what the player learns, chooses or feels. Shorten or remove pauses without a purpose. Permit useful interaction during unavoidable waits, show honest pending states and provide recovery on failure. Compare the first run with the tenth. Keep meaningful tension and rest.

### 4. Give players a reason to play together

Design a concrete shared decision, cooperative role, friendly challenge or invitation to join a friend. Explain what changes when another person arrives. For example, two explorers might combine different clues or race their own best times on the same route. Test an empty Roblox server, late join, uneven skill, opt-out and friend departure. Preserve a viable solo path where promised. For deliberately solo work, explain why multiplayer would dilute the design and skip it.

### 5. Make important actions satisfying

List the main actions. Map each to immediate input acknowledgement, visible movement or animation, a sound where useful, and a readable result. Vary intensity by importance and repetition. Keep ordinary taps quiet enough for the big moment to stand out. Separate pending, confirmed and failed outcomes. Use [Cueprint](../modules/cueprint/workflow.md) for sound timing and [Tellspot](../modules/tellspot/workflow.md) for visibility. Test muted, reduced motion, rapid input and delayed confirmation. Check that feedback never obscures the next action.

## Five cutscene checks

Start with the emotion and the new information the audience should leave with. For each beat record time, framing, motion, sound, environmental response and who has control.

### 6. Build anticipation

Hint at the event before revealing it. For an egg, try a small wobble followed by roughly half a second of complete stillness. For a boss, shift weight before the landing. Compare with a direct reveal and keep the pause only if it strengthens the moment.

### 7. Change the camera angle with purpose

Start close on the character reacting, then cut wide to show what they see. Keep gaze direction and screen geography consistent. Check the subject remains legible on narrow screens and the camera avoids walls. In first-person or reduced-motion modes use a stable composition and redirect attention through staging.

### 8. Vary timing

Avoid identical one-second camera moves. Contrast a fast snap with a longer hold that lets the next shot breathe. Set durations around readable action, dialogue and reaction. Watch once without sound to check whether the sequence is clear. Compress or skip repeated reveals.

### 9. Make the world react

Tie secondary movement to the contact frame. A heavy landing might throw dust outward and displace nearby stones. Match direction, material, scale and weight. Check the effect at low graphics quality. Keep decorative debris local and non-colliding, cap its lifetime and avoid changing authoritative gameplay state.

### 10. Use silence before impact

Compare the same cut with continuous music and with the score briefly ducked or cut just before the peak. Keep essential dialogue and warnings audible. Align the transient with visible contact, leave room for the tail and restore the prior mix. Respect mute and volume preferences. Do not claim an audio comparison from silent footage.

## Worked timing sheet · First hatch

Illustrative timings for an already confirmed hatch. The inventory grant is independent of the animation.

| Time | Shot and action | Audio and world |
| --- | --- | --- |
| 0.00–0.35 s | Close on the keeper noticing movement | Shell ticks. Nearby leaves stir. |
| 0.35–0.50 s | Snap wide to reveal the egg wobbling | Short rattle follows the motion. |
| 0.50–1.00 s | Hold still. Keep the egg readable. | Pull the music down just before the crack. |
| 1.00–1.85 s | Shell opens. Hold the wide shot for recognition. | Crack on contact, shell pieces scatter, then the creature calls. |
| 1.85–2.20 s | Return control and show the next choice | Restore the previous mix and clear effects. |

**Repeat version** — Show the confirmed creature and its next action immediately with a brief accent. Allow a replay of the full reveal. Test whether players recognise the result without watching the long version.

**Implementation check** — Use a shared timeline or animation markers for camera, effects and audio. On Roblox, capture the local camera mode, subject, field of view, input ownership and mix before taking control. On completion, skip, respawn, interruption or error, cancel outstanding callbacks and restore valid state once. Rebind to the current character after respawn. Other clients must retain their own cameras. Apply equivalent lifecycle checks in other engines.

**Story** — As a returning player, I want to skip a familiar hatch so I can choose my next action immediately.

- Given a confirmed grant, when I skip during the pause, then I see exactly one creature, regain control and hear no delayed burst.
- Given the character respawns mid-shot, then the new character is controllable and the original volume settings survive.
- Given a rejected request, then no celebratory sequence starts and the player can recover.

## Report

For each material issue give a timestamp or location, player consequence, smallest edit and replay check. Prioritise lost control and misleading feedback ahead of polish. When implementing, compare the same sequence before and after at normal speed, muted and on a repeat run. Report missing footage, listener evidence or device tests explicitly.
