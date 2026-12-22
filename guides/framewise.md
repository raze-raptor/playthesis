# Framewise · Performance triage

Define the target hardware, camera route, graphics level, warm-up, player count and frame budget before measuring. Record at least one cold launch and repeat the same warm route. Keep build, simulation seed and input constant. For a target of 60 frames per second, the nominal budget is 1000 / 60 milliseconds. Pick a realistic target per device.

```sh
python scripts/inspect_game.py frames examples/frames.json --budget 16.67
```

Supply an array of positive frame intervals in milliseconds. The summary reports median, nearest-rank p95, peak and count strictly over budget. Tiny samples demonstrate the method only. Inspect outliers against timestamps and do not average away stalls.

- Long CPU frames with idle GPU — isolate scripts, physics, allocations and per-frame hierarchy walks.
- Resolution-sensitive draw time — compare controlled pixel load, effects, shadows and overdraw.
- First-view spike — repeat the route and inspect loading, shader preparation and asset uploads.
- Smooth rendering with snapping actors — inspect server cadence, network jitter and interpolation separately.
- Increasing memory — repeat an open/close cycle and count retained objects after cleanup.

Vary one cause, rerun and compare the same route. Record a visual regression check and memory trade-off alongside any speedup. A scene inventory cannot identify the hardware bottleneck.
