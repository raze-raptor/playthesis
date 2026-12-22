# Worked example · The hatchery

The player buys an egg with coins. In this fictional shop, tapping Buy plays a fanfare before the server checks the balance. A rejected order sounds like a win.

**Direction** — Use hollow wooden taps and short marimba notes to match the bamboo stalls. Keep the music running during the test.

| Event | Expected sound | What to verify |
| --- | --- | --- |
| Focus moves onto the stall | Soft wood tick | No extra tick from a stationary pointer |
| Stall opens | Two rising notes | No simultaneous button tap |
| Player taps Buy | One dry knock | Pending text appears, no reward sound |
| Server refuses order A | Two muted low knocks | Balance message remains visible |
| Server grants order B | Three bright notes | One phrase for B, even if the reply repeats |
| Player closes the stall | Two descending notes | No hover sound from a disappearing button |

## Reproduce the tricky case

In a test fixture, hold the result for B, close the shop and reopen it on another egg. Deliver the original grant twice. Expect one acknowledgement for B, no purchase animation on the new egg and no second sound. Repeat with effects muted. Text and inventory updates should still work.

## Listening notes

Ask the listener which order succeeded and when. If they pick A, compare its rejection sound with the success phrase. If they think B succeeded on tap, simplify the press cue. Replay after changing just that cue.

These are expected outcomes. Record actual results separately.
