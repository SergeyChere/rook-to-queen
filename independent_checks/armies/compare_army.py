#!/usr/bin/env python3
"""Compare the output of armies/army_count.c with the rows M(n, b) stored in the repository.

Usage: compare_army.py <army_count output file> [<armies/count/results/analysis.md>]
The output lines look like "n = 8: 40320, 88488, ..."; a line that is cut off (a run that was stopped) is
compared as far as it goes and reported as partial.
"""
import re
import sys


def parse(line):
    m = re.match(r'n = (\d+):\s*(.*)$', line.strip())
    if not m:
        return None
    values = [int(x) for x in re.findall(r'\d+', m.group(2))]
    return int(m.group(1)), values


def rows(path):
    out = {}
    for line in open(path, encoding='utf-8'):
        r = parse(line)
        if r and len(r[1]) == r[0] + 1 and r[0] not in out:   # the rows of M(n, b) have n + 1 numbers
            out[r[0]] = r[1]
    return out


mine = {}
for line in open(sys.argv[1], encoding='utf-8'):
    r = parse(line)
    if r:
        mine[r[0]] = r[1]
repo_path = sys.argv[2] if len(sys.argv) > 2 else 'armies/count/results/analysis.md'
repo = rows(repo_path)
status = 0
for n, vals in sorted(mine.items()):
    if n not in repo:
        print('n = %d: no row in the repository to compare with' % n)
        status = 1
        continue
    ref = repo[n]
    same = vals == ref[:len(vals)]
    kind = 'complete' if len(vals) == n + 1 else 'PARTIAL (%d of %d values)' % (len(vals), n + 1)
    print('n = %d: %s, %s' % (n, kind, 'identical to the repository row' if same else 'DIFFERENT from the repository row'))
    if not same:
        status = 1
sys.exit(status)
