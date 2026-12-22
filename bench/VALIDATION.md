# Local release checks · 2.0.0

These results cover package behaviour on Linux. They do not measure model performance.

| Check | Observed |
| --- | --- |
| Python unittest suite | 11 tests passed with Pillow present, including a fresh install and refusal to overwrite |
| Node 24 | Scene inventory and simulated frame callbacks passed |
| Blender 4.3.2 factory scene | Camera, light and 12-triangle cube exported |
| Godot 4.8 sample | Root and Door nodes exported |
| Economy demonstration | Of 1,000 matched trials per profile, 0 new players reached 40 coins before the change and 971 after |
| Frame example | 20 intervals, median 16 ms, nearest-rank p95 25 ms, 5 above 16.67 ms |
| Browser gate | Local runner lacked a working Chromium binary. Verify in CI or a configured browser environment |

Run the [documented tests](../README.md#verification) to reproduce the package checks. The demonstration uses the Python 3.12 random generator and integer rewards. The two economy fixtures change one input. A real game needs measured distributions and independent playtesting.

No comparative model scores are available yet. [Prepare matched runs](README.md) and report negative results as well as improvements.
