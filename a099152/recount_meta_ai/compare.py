"""Comparison of the Meta AI recount with our count and with our own runs of the same program.

    python3 a099152/recount_meta_ai/compare.py          (the output is saved in compare.txt)

Part 1. The Meta AI logs against our partial sums. From log_n21.txt, log_n22.txt, log_n23.txt the lines
"join j=... s=... partial=..." are taken. After restarts the lines repeat; we check that repeats give one
value and that the partial sums add up to a(n) from a099152/b099152.txt. For n = 22 and 23 every partial
sum is compared with the sum of the two numbers of the line "SUM j=... s=... ..." of our file a099152/results/result_n.txt
(placements without and with a piece on the main diagonal): the key (j, s) is the same in both programs.

Part 2. Our runs of the same program against its logs: check_n22_full.log (n = 22 in full) and
check_n23_first_layers.log (the first 200 seconds of the run for n = 23). The layer lines (numbers of buckets
and states), the lines of large buckets and the partial sums are compared; times and line order are not.
"""
import os
import re
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
COUNT = os.path.dirname(HERE)

A = {}
for line in open(os.path.join(COUNT, 'b099152.txt')):
    if line.strip() and not line.startswith('#'):
        n, v = line.split()[:2]
        A[int(n)] = int(v)


def read(name):
    return open(os.path.join(HERE, name), encoding='utf-8').read()


def joins(text):
    seen = defaultdict(set)
    for j, s, v in re.findall(r'^join j=(\d+) s=(\d+) partial=(\d+) ', text, re.M):
        seen[(int(j), int(s))].add(int(v))
    return seen


def strip_lines(text, pattern):
    """Lines matching the pattern, without the time at the end; repeats are removed."""
    out = []
    for line in text.splitlines():
        if re.match(pattern, line):
            out.append(re.sub(r',? [\d.]+s$', '', line.strip()))
    return sorted(set(out))


bad = 0
print('Part 1. The Meta AI logs against a099152/results/result_n.txt')
for n in (21, 22, 23):
    seen = joins(read('log_n%d.txt' % n))
    conflict = [k for k, v in seen.items() if len(v) > 1]
    part = {k: next(iter(v)) for k, v in seen.items()}
    total = sum(part.values())
    results = sorted(set(int(x) for x in re.findall(r'RESULT n=%d a\(n\)=(\d+)' % n, read('log_n%d.txt' % n))))
    ok = not conflict and total == A[n] and results == [A[n]]
    bad += not ok
    print('n = %d: buckets %d, repeats with different values %d; the partial sums %s a(%d); RESULT in the log %s'
          % (n, len(part), len(conflict), 'add up to' if total == A[n] else 'DO NOT add up to', n, results))
    path = os.path.join(COUNT, 'results', 'result_%d.txt' % n)
    if not os.path.exists(path):
        print('        our partial sums for n = %d are not in the repository' % n)
        continue
    ours = defaultdict(int)
    for j, s, x, y in re.findall(r'^SUM j=(\d+) s=(\d+) (\d+) (\d+)', open(path).read(), re.M):
        ours[(int(j), int(s))] += int(x) + int(y)
    ours = {k: v for k, v in ours.items() if v}
    theirs = {k: v for k, v in part.items() if v}
    same = sum(1 for k in ours if theirs.get(k) == ours[k])
    differ = len(set(ours) | set(theirs)) - same
    bad += differ > 0
    print('        our nonzero partial sums %d, theirs %d; equal %d, different or present on one side only %d'
          % (len(ours), len(theirs), same, differ))

print()
print('Part 2. Our runs of the program sqcount_indep.c against its logs')
for mine, theirs, n in (('check_n22_full.log', 'log_n22.txt', 22), ('check_n23_first_layers.log', 'log_n23.txt', 23)):
    a, b = read(mine), read(theirs)
    for what, pat in (('layer lines', r'layer d=\d+ done'), ('large buckets', r'\s*d=\d+ bucket j='),
                      ('partial sums', r'join j=')):
        x, y = strip_lines(a, pat), set(strip_lines(b, pat))
        miss = [line for line in x if line not in y]
        bad += len(miss) > 0
        print('n = %d, %s: in our run %d, all present in the Meta AI log: %s'
              % (n, what, len(x), 'yes' if not miss else 'NO, %d differ' % len(miss)))
    m = re.search(r'RESULT n=%d a\(n\)=(\d+)' % n, a)
    if m:
        ok = int(m.group(1)) == A[n]
        bad += not ok
        print('n = %d: total of our run %s %s a(%d)' % (n, m.group(1), 'equals' if ok else 'DOES NOT EQUAL', n))
    else:
        layers = strip_lines(a, r'layer d=\d+ done')
        last = min(layers, key=lambda s: int(re.search(r'd=(\d+)', s).group(1)))
        print('n = %d: run stopped on time; last finished layer: %s' % (n, last))

print()
print('discrepancies: %d' % bad)
