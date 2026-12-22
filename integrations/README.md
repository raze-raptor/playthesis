# Playlens · Engine adapters

These tools run locally inside an existing development workflow. They export measurements and scene inventories. They do not install a background bridge or grant an agent access to a running editor. Inspect trusted copies only. Scene names, file paths, screenshots and error logs may contain private information. Keep output out of source control unless reviewed.

## Roblox Studio

1. In a test place select one small model or a running player's UI subtree. Inspect [the Luau adapter](roblox/inspect.luau), then run it in Studio's Command Bar. Save the JSON line from Output as a local file. If output truncates, choose a smaller subtree. Use the same selected root for both runs.
2. Use Play Solo for spawn, actions, modal close, death and respawn. With a local server and two clients, test simultaneous claims, delayed feedback, late join and player departure. Keep each client's output separate. Check the server's authoritative state and avoid live purchases or production stores.
3. Capture matching camera views on phone and desktop. Record actual input, errors, build ID and expected versus observed results. Test reconnects separately. A hierarchy dump alone cannot prove playability.

## Blender

From the skill root run the following with a trusted model and an unused output filename.

```sh
blender -b --disable-autoexec prop.blend --python-exit-code 1 --python integrations/blender/inspect.py -- prop.json
```

Reports evaluated mesh triangles, material slots, transforms and dimensions. Check geometry instances and game export separately. Use matched renders with [Claylock](../modules/claylock/workflow.md) for silhouettes.

## Browser and Three.js

In a local development build expose the scene as window.playthesisScene and the imported [module](web/inspect.mjs) namespace as window.playthesisTools. Never ship debug globals. Use Python Playwright with its installed Chromium build (python -m playwright install chromium) or set PLAYTHESIS_CHROMIUM to a compatible executable. From the skill root serve the included example on loopback. In another terminal run the capture, then stop the server.

```sh
python -m http.server 8765 --bind 127.0.0.1
python integrations/web/playtest.py http://127.0.0.1:8765/examples/web.html capture examples/steps.json
python scripts/inspect_game.py frames capture/frames.json --budget 16.67
```

Inspect steps before running. Use a local sandbox with no production endpoints or sensitive sessions. The harness clicks actual controls. It asserts exact text, captures before/after PNGs and records errors, scene metadata and browser frame intervals. Without the hooks the extra arrays are empty. Frame intervals include scheduling effects. Canvas-only controls need project-specific inputs. The included fixture exercises the interface without a Three.js runtime.

## Godot 4

From the skill root run the command below. Use absolute paths for script and output when substituting a project. The adapter reads serialized nodes without starting gameplay. Nested instances may need their own export.

```sh
godot --headless --path examples/godot -s "$PWD/integrations/godot/inspect.gd" -- res://sample.tscn "$PWD/nodes.json"
```

## Unity

Copy [PlaythesisExport.cs](unity/PlaythesisExport.cs) into Assets/Editor in a test project. Choose Tools → Playthesis → Export active scene and a fresh filename. Check component counts, active flags and world positions. Run the project's Edit Mode and Play Mode suites separately.

## Compare

Run `python scripts/inspect_game.py scene before.json after.json` on two arrays with unique string IDs. The result lists added and removed nodes and changed top-level fields. Index-based names can shift after reordering. Compare only like exports. For images use `python scripts/inspect_game.py pixels before.png after.png --threshold 12 --out changes.png` with Pillow. Match camera, time, viewport and light first. Any colour or alpha channel difference at or above the threshold is counted. Inspect changed regions before declaring a regression.
