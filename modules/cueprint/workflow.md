# Cueprint

Can a listener distinguish exploring, acting, navigating and receiving a result without looking? Keep visual and text feedback intact for muted play.

## Decide what deserves sound

Identify the user's goal, audience and listening environment. Follow the [platform guide](GUIDE.md) for Roblox, browser or desktop checks. For a quiet product, first decide whether a cue provides useful information. Silence can be correct. For a single reported bug, focus on that event and its neighbours. For an audit, cover every requested surface.

Define what success means for this task. A local draft, a completed upload and a published change are different outcomes. For non-game work translate reward to the actual committed result. Skip roles that have no meaning on this surface. Do not ask for audio on a purely visual task.

## Trace every interaction

Identify the requested scope. Inspect menus, HUD, prompts, tabs, toggles, sliders, scrolling lists, dialogs and dynamically created controls. Follow shared components to their call sites. Include keyboard, gamepad, pointer and touch where supported. Group identical bindings and list exceptions. For each control record its path, semantic action, input, actual state transition, existing cue, volume route and result source. Mark deliberate silence and missing evidence separately.

For source-only work, trace the handlers and flag runtime checks as pending. Screenshots establish layout only. Ask for an audio capture or editable source when needed. Never claim a listening result from names or code.

## Choose one sound family

Derive a material, rhythm and tonal range from the game and existing audio. Preserve effective cues. Use a small set of related sounds with distinct shapes. Start with these roles and adapt them to the theme.

| Role | Trigger | Shape |
| --- | --- | --- |
| Hover or focus | Enter a new enabled target | Quiet, short tick |
| Press | One accepted activation | Dry, neutral tap |
| Open | Panel actually becomes visible | Rising pair |
| Close | Panel actually dismisses | Falling pair |
| Success | Authoritative positive result | Resolved phrase |
| Failure | Confirmed rejection | Low contrasting pulse |

Do not simulate hover on touch. Avoid duplicate playback from focus plus hover or press plus activation. For instant navigation let the transition replace the press. Handle slider steps sparingly. Reserve richer sounds for rare outcomes. Use authorised assets only. If unavailable, supply a mapping and identify missing audio.

## Protect the meaning of a result

Trace the existing authoritative grant path. A click, purchase prompt, elapsed timer or optimistic UI update cannot prove a reward. Keep pending neutral. Treat cancellation quietly and timeouts as unknown. Correlate replies by operation ID, ignore stale UI transitions and deduplicate confirmed outcomes across retries. If a late grant is valid, acknowledge it once in the correct context. Never let the audio layer grant an item or change payment logic.

## Mix and repair

When edits are requested, reuse the existing client audio manager and volume controls. Route cues through the player's UI or effects mix and master mute. Apply effective gain once. Respect settings on startup and during playback. Keep local UI feedback local.

Use one owner per event, suppress repeated focus ticks, replace interrupted transitions and give results priority over navigation and hover. Never debounce the underlying interaction to fix sound. Clean up listeners on menu destruction and respawn. Verify reopening does not multiply cues.

## Test without looking

1. Play an unlabelled, shuffled set of the six roles at comfortable volume. Record the listener's guesses before revealing the key. Note confused pairs. The optional [demo](scripts/listen.py) tests sample tones only.
2. Repeat with the actual game mix. Have a second person or replay operate the UI while the listener identifies action and outcome. Preserve timestamps and actual guesses. If no listener is available, mark recognition untested.
3. Stress rapid focus changes, close during open, repeated taps, duplicate replies, cancellation, delayed results, rejection, mute, volume changes and reopening after respawn. Check quiet devices and regular music levels where available.
4. Resolve misleading rewards first, then overlap and settings, then tonal polish. Retest the failed sequence and an unaffected control.

Return coverage, a compact cue map, prioritised findings with evidence, changes made and outstanding tests. Report recognition as correct guesses over attempts. Never equate a successful synthetic test with a passed live audit. See [shop example](examples/shop.md).

## Separate three kinds of evidence

Report trigger correctness from event traces, audible behaviour from playback and recognisability from listener responses. A fired event does not establish audible playback. A correctly played cue does not establish understanding. If only one layer is available, give the next reproducible check for the others.
