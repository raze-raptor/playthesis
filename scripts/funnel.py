"""Summarise sequential, nested player counts from a CSV. Python 3.8+."""
import argparse
import csv

def rate(n, total):
    return f'{100 * n / total:.1f}%' if total else 'n/a'

def analyse(stream):
    rows = csv.reader(stream)
    names = [s.strip() for s in next(rows, [])]
    if len(names) < 3 or names[0] != 'cohort' or len(set(names)) != len(names) or not all(names):
        raise ValueError('Use cohort and at least two distinct, named stages.')
    seen, output = set(), []
    for line, row in enumerate(rows, 2):
        if not row:
            continue
        row = [s.strip() for s in row]
        key = row[0]
        if not key or key in seen or len(row) != len(names):
            raise ValueError(f'Row {line}: check cohort name, duplicates and column count.')
        seen.add(key)
        if not all(s.isdecimal() for s in row[1:]):
            raise ValueError(f'Row {line}: use nonnegative integer counts.')
        values = list(map(int, row[1:]))
        output.append(f'[{key}]')
        losses = []
        for j, (a, b) in enumerate(zip(values, values[1:]), 1):
            if b > a:
                raise ValueError(f'Row {line}: counts increase at {names[j+1]}. Check nesting.')
            label = f'{names[j]} -> {names[j+1]}'
            losses.append((a-b, label))
            output.append(f'{label}: {b}/{a} ({rate(b,a)}), lost {a-b}')
        output.append('End to end: ' + rate(values[-1], values[0]))
        peak = max(loss for loss, _ in losses)
        if peak:
            output.append('Largest count loss: ' + ', '.join(k for v,k in losses if v == peak))
    if not seen:
        raise ValueError('No cohort rows.')
    return '\n'.join(output)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file')
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding='utf-8-sig', newline='') as stream:
            print(analyse(stream))
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
