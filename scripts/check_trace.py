"""Check a completed, single-profile test trace in chronological JSON Lines format."""
import argparse
import json
from pathlib import Path


def check(lines):
    actions = {}
    loaded = False
    revision = -1
    events = 0
    for row, line in enumerate(lines, 1):
        event = json.loads(line)
        if not isinstance(event, dict):
            raise ValueError(f"line {row}: expected an object")
        kind = event.get("event")
        key = event.get("id")
        events += 1

        def require(condition, reason):
            if not condition:
                raise ValueError(f"line {row}: {reason}")

        if kind == "load_failed":
            loaded = False
        elif kind in ("loaded", "saved"):
            rev = event.get("revision")
            require(type(rev) is int and rev >= 0, "invalid revision")
            if kind == "saved":
                require(loaded, "write without verified load")
                require(rev > revision, "stale or repeated write")
            else:
                require(rev >= revision, "progress rolled back")
            revision = rev
            loaded = True
        elif kind == "refresh":
            active = sorted(k for k, state in actions.items() if state == "start")
            actual = event.get("active")
            require(isinstance(actual, list) and all(isinstance(k, str) for k in actual)
                    and sorted(actual) == active, "refresh changed active actions")
        else:
            require(isinstance(key, str) and key.strip(), "missing action id")
            state = actions.get(key)
            if kind == "start":
                require(state is None, "reused action id")
            elif kind in ("accepted", "cancelled", "rejected"):
                require(state == "start", "invalid action resolution")
            elif kind == "applied":
                require(state == "accepted", "unexpected or duplicate effect")
            else:
                raise ValueError(f"line {row}: unknown event")
            actions[key] = kind
    if not events:
        raise ValueError("empty trace")
    pending = [k for k, v in actions.items() if v in ("start", "accepted")]
    if pending:
        raise ValueError(f"unresolved actions: {pending}")
    return {"events": events, "actions": len(actions), "effects": list(actions.values()).count("applied")}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    args = parser.parse_args()
    try:
        with args.trace.open(encoding="utf8") as stream:
            print(json.dumps(check(stream)))
    except (ValueError, OSError) as error:
        parser.error(str(error))
