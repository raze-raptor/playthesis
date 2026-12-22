# Tellspot · Visual inspection routes

Select a route by the artifact. Follow the intended audience and art direction. A useful review can conclude that the design already works.

## Roblox · From spawn to first reward

1. Capture the first playable frame, the first actionable prompt, its response and the return to play. Record viewport, input type and camera distance. Look for an objective hidden behind a shop prompt or competing HUD.
2. Compare a narrow phone, desktop and controller view where supported. Check cutouts, Roblox controls, thumb reach, visible selection, scrolling and closing a modal. Rotate a phone or resize mid-dialog. Retest with long translated text.
3. For a clipped control, start at its visible bounds. Walk ancestors for clipping, layout, size constraints and scale. Inspect ScreenGui.ScreenInsets, DisplayOrder and local ZIndex before changing position. Trace the template that created runtime copies. Avoid moving every screen to repair one child.
4. For world art, compare two neighbouring assets at gameplay distance. Inspect silhouette, material, texel density, avatar scale and ground contact. Repeat in another lighting condition. Distinguish a deliberate landmark from an accidental mismatch.
5. Compare reward effects with the next required action. A beautiful burst that hides the next target needs a timing or placement change. Check reduced-motion behaviour when offered.

[ScreenGui reference](https://create.roblox.com/docs/reference/engine/classes/ScreenGui)

## Web and app UI · Complete a task

Use the product's real audience. Trace the primary task across loading, empty, populated, error and success states. Test narrow and wide layouts, keyboard navigation, zoom and long content when available. Inspect the component and computed styles before blaming a framework. Check hierarchy with accent colours removed. Keep necessary error emphasis and visible focus.

**Example** — A billing form uses the same bright fill for Cancel and Save. If the primary action is unclear, demote Cancel to an outlined button while preserving contrast, keyboard focus and button order. Recheck the destructive confirmation dialog before changing a shared button token.

## Documents and presentations · Read at delivery size

Identify the intended takeaway before zooming in. Compare title hierarchy, line wrapping, chart labels, captions and page rhythm. Inspect the exported file for font substitutions and clipped footnotes. Do not invent interaction tests for a static artifact.

## Calibrate the review

| Evidence | Defensible conclusion | Next check |
| --- | --- | --- |
| One phone screenshot cuts off a label | Label is clipped in this capture | Reproduce at the recorded width |
| Source contains a fixed width | Possible overflow | Render the longest supported label |
| Rare item intentionally glows | Deliberate exception | Check whether it obscures the price |
| Two cards use the same template | Repetition alone is insufficient | Check whether different actions are distinguishable |

Separate observed defects from plausible causes and optional taste changes. Never infer conversion rates or player behaviour from a still image.
