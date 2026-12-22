import csv
import tempfile
import unittest
from pathlib import Path

from bench.score import REGRESSIONS, prepare, score
from scripts.check_trace import check

TRACE = (Path(__file__).resolve().parents[1] / "examples/session.jsonl").read_text().splitlines()


class Gameplay(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(check(TRACE), {"events": 10, "actions": 2, "effects": 1})

    def test_faults(self):
        for reason, lines in [
            ("empty", []),
            ("refresh", TRACE[:2] + ['{"event":"refresh","active":[]}']),
            ("duplicate", TRACE[:5] + [TRACE[4]]),
            ("unexpected", TRACE + ['{"event":"applied","id":"b"}']),
            ("verified load", TRACE[:7] + ['{"event":"saved","revision":6}']),
            ("stale", TRACE + [TRACE[5]]),
            ("rolled back", TRACE + [TRACE[0]]),
            ("unresolved", TRACE[:4]),
            ("unresolved", TRACE[:2]),
        ]:
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, reason):
                check(lines)

    def test_regression_pairs(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "runs.csv"
            prepare(path, 3, REGRESSIONS)
            with path.open() as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(len(rows), 36)
            with path.open("w", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
                writer.writeheader()
                for i, row in enumerate(rows):
                    row.update(model="fixture", evidence=str(i), checks="1101", seconds=10,
                               tokens=105 if row["arm"] == "skill" else 100, defects=0, completed=1)
                    writer.writerow(row)
            result = score(path, REGRESSIONS)
            self.assertEqual(result["pairs"], 18)
            self.assertEqual(result["token_overhead_pct"], 5)
            with self.assertRaises(ValueError):
                score(path)
