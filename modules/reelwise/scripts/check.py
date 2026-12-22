"""Check a reviewed-source CSV. No network access or third-party packages."""
import csv
import sys

def check(path):
    seen = set()
    fields = 'source creator title topic start end mode fit demo version observation limitation application'.split()
    with open(path, encoding='utf-8-sig', newline='') as stream:
        rows = csv.DictReader(stream)
        if not set(fields).issubset(rows.fieldnames or []):
            raise ValueError('missing required headers')
        for i, row in enumerate(rows, 2):
            if not all((row[k] or '').strip() for k in fields):
                raise ValueError(f'row {i}: blank field')
            key = row['source'].strip()
            if key in seen:
                raise ValueError(f'row {i}: duplicate source')
            seen.add(key)
            if not 0 <= float(row['start']) < float(row['end']) < float('inf'):
                raise ValueError(f'row {i}: invalid segment')
            if any(row[k] not in ('0','1','2') for k in ('fit','demo','version')):
                raise ValueError(f'row {i}: expected scores 0 to 2')
    if not seen:
        raise ValueError('empty study')
    return len(seen)

if __name__ == '__main__':
    try:
        print(check(sys.argv[1]), 'distinct source IDs')
    except (IndexError, OSError, ValueError) as exc:
        sys.exit(str(exc))
