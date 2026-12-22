# Review at the scale that matters

## Roblox and other games

Compare in Blender and in the target engine at the actual camera distance. Place an avatar beside the asset. Test a side angle, an approach from spawn and the view during interaction. Inspect collision separately from the rendered mesh. Verify pivot, scale, contact, prompt visibility and moving-part clearance. Recheck distant readability after simplifying geometry. Use the project's performance budget.

## Web 3D and product viewers

Test the default product angle, narrow viewport and an orbit around the back. Check framing after responsive resizing. Keep the turntable centre fixed. Compare the exported model after compression and verify that thin parts remain visible at thumbnail size.

## Industrial mock-ups

Use measured drawings for dimensions. Lock interfaces, ports and clearances before changing the outer shell. Check hidden depth with sections or a second drawing. A matching render is insufficient evidence for fit, safety or manufacturing approval.

## Comparing masks

Render separate white foreground masks on black at identical dimensions, or use RGBA cutouts with transparent backgrounds and the alpha option. Remove floor shadows and unrelated objects consistently. Use the same threshold for every revision. Preserve negative spaces.

Intersection over union is the shared foreground area divided by the combined foreground area. A small missing opening can barely affect the score. Compare a named landmark as well, such as handle width divided by body width. Avoid pixel comparisons between incompatible projections.

| Overlay | Meaning | First check |
| --- | --- | --- |
| Pale | Shared area | Check internal features separately |
| Coral | Missing from model | Is the reference contour occluded in the render? |
| Cyan | Extra model area | Is a hole filled or a mass oversized? |
| Dark | Shared background | Verify the crop did not cut off the asset |
