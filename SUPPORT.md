# Compatibility and troubleshooting

The core is Markdown. Hosts must load a directory containing SKILL.md and allow relative files. Only local utilities require a runtime. Capability varies by host and enabled tools.

| Surface | What is available | Verification status |
| --- | --- | --- |
| Agent Skills hosts, including Codex and Claude Code | Single entry point and referenced workflows | Local folder installation tested. Host activation and CLI installation need separate tests |
| Other agents | Load SKILL.md explicitly and provide the project and referenced files | No automatic tool integration assumed |
| Python 3.10+ | Memory, scene diffs, economy, frame summaries, funnel, audio, ledger and benchmark scoring | Local tests on Python 3.12 |
| Pillow | Mask and screenshot comparison | Local fixture passed |
| Roblox Studio | Selected subtree export and Studio test procedure | Requires Studio verification |
| Blender | Evaluated scene inventory | Factory scene tested on 4.3.2 |
| Godot 4 | Packed scene inventory | Included scene tested on 4.8 |
| Web and Three.js | Scene adapter, browser capture and frame intervals | Node fixture tested. Live browser and Three.js verification pending |
| Unity | Editor menu export | Requires Unity verification |

## Problems to check first

- **Skill missing** — Verify the path ends in playthesis/SKILL.md, avoid double nesting and restart the host. Do not register each module as another skill.
- **Upgrade** — Save customisations, move the old copy outside the skills directory and install into a clean folder. Roll back by moving the previous copy back. Keep project memory separate.
- **No evidence** — Provide a compatible build, small redacted export or recording. A screenshot supports visual observations only.
- **Module import fails** — Run from the repository root. Use the same Python environment for dependencies and tools. The screenshot and mask scripts need Pillow. Browser capture needs Playwright and its Chromium binary.
- **Noisy comparisons** — Match canvas, build settings and camera first. Inspect IDs after node reordering.
- **Memory not found** — Run the optional project init on the intended project directory. Never point it inside the installed skill.
- **Reporting bugs** — Use the issue templates. Replace personal examples, credentials, project names and player records with minimal public fixtures.
