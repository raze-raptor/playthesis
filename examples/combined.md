# One review, one backlog

**Fictional brief** — A player taps Hatch. Confetti and a chime fire immediately, then the server rejects the request. The developer wants more players to try again.

**Ask once** — Which state confirms the grant? Is there a capture with sound and a matching event trace? If the answer is unknown, inspect the handlers before claiming a timing defect.

| Pass | Contribution |
| --- | --- |
| Playthesis | Separate failed requests from successful hatches when measuring repeat play. |
| Reelwise | If recordings exist, align input, first feedback and final outcome. Treat captions separately from audible evidence. |
| Claylock | Skip unless the incubator shape or reference match is part of the problem. |
| Tellspot | Reserve confetti for confirmed grants. Check pending and rejection text at phone width. |
| Cueprint | Use a neutral tap while pending. Play the reward phrase once per confirmed grant. |
| Iterforge | Once verified, repeat the delayed-response test on a shop purchase before saving the checklist. |

**P0 story** — As a player on a slow connection, I want to know whether my hatch succeeded so I can safely decide what to do next.

1. Given a pending request, when the response is delayed, show pending feedback without success effects.
2. Given a rejected request, show a reason and a usable recovery action, including when muted.
3. Given duplicate confirmations for the same grant, show one reward and play at most one success cue.
4. Verify with an event trace, a recording and an independent listener. Keep unavailable checks marked untested.

**Next decision** — Recheck successful hatches per eligible starter before attributing any change in repeat play to the fix.

## Optional local utilities

Run from the Playthesis root. Python 3.8+ is sufficient except for the image comparison, which also needs Pillow. Review scripts before use. Use unused output paths.

```sh
python scripts/funnel.py examples/funnel.csv
python modules/reelwise/scripts/check.py modules/reelwise/examples/ledger.csv
python modules/cueprint/scripts/listen.py listening-test
python modules/claylock/scripts/compare.py reference.png model.png difference.png
```

For Claylock supply your own aligned white-on-black masks with equal dimensions. For transparent cutouts add `--alpha`. Cueprint creates six WAV files and an answer key.

## More examples

[Stock counts](../modules/iterforge/examples/stock-counts.md) · [Shop visuals](../modules/tellspot/examples/shop.md) · [Shop audio](../modules/cueprint/examples/shop.md) · [Video research](../modules/reelwise/examples/trials.md) · [3D lantern](../modules/claylock/examples/review.md)
