# Cueprint · Event and playback checks

Use one row per logical action. Track event time, control, operation ID, previous state, new state, cue, playback owner and suppression reason. Use synthetic identifiers and keep the trace local.

## Roblox · Trace the actual path

- Start with the live PlayerGui instance and find its template or component. Inspect GuiButton.Activated, raw input handlers, hover, selection and modal state observers. If several paths report one action, choose one semantic playback owner. Preserve the gameplay handlers.
- Inspect client playback and the actual effects route. For Sound objects check SoundGroup membership and gain. For a routed audio graph trace its existing connections. Do not add a second global mixer. Test whether muting during a long cue silences it.
- Observe two Studio clients if available. A local menu click should stay local. Verify that intended world sounds still reach the correct listeners. Reopen a cloned menu and respawn to expose stale subscriptions.
- For purchases, distinguish prompt dismissal, server acknowledgement and durable grant. Consult the project's grant service. Do not add a receipt callback for sound. Use test doubles for delays, duplicate messages and failures.

[GuiButton](https://create.roblox.com/docs/reference/engine/classes/GuiButton) · [SoundGroup](https://create.roblox.com/docs/reference/engine/classes/SoundGroup)

## Browser · Save an edited document

Route pointer and keyboard actions through one semantic save event. Test a fresh page before and after the first user gesture. Handle blocked playback gracefully without replaying a backlog. Trace a component remount and a background tab returning to the foreground.

| Sequence | Expected result |
| --- | --- |
| Enter produces keydown and submit | One neutral activation at most |
| Change queued offline | Pending status, no server-save chime |
| Server accepts revision 8 twice | One confirmation for revision 8 |
| Revision 7 replies after revision 8 | No stale success for the active revision |
| Validation rejects input | One restrained error cue and an explicit text reason |
| User disables effects | No audible cues, all status and focus feedback preserved |

[Browser autoplay guide](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay)

## Other tools · Decide whether sound belongs

For a desktop exporter, distinguish job submission, successful file finalisation and failure. For a batch of 200 files, prefer one summary over 200 sounds. For a quiet dashboard or text-only CLI, preserve silence unless sound serves a stated need. An optional alert must have a visible equivalent.

## Listening protocol

Start with an unfamiliar listener and record free descriptions before revealing the labels. Then run labelled practice and a fresh shuffled round. Keep those scores separate. Include a silent trial and a pending action. If a listener hears success on failure, fix that confusion before refining subtle hover differences. Record playback device, music level and sample size. One listener does not establish general usability.

For an interrupted transition, cancel the old sound or fade its tail using the existing player. If a result arrives mid-transition, prioritise it. Never queue obsolete events to play later.
