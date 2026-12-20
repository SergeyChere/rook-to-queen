#!/usr/bin/env python3
"""Quick check of the numbers T(n, h) in range_all.txt (about half a minute on two cores).

    python3 range_counts/check.py

T(n, h) is the number of permutations p of {0, ..., n-1} with p(i+t) - p(i) != t for 1 <= t <= h (one
diagonal direction, dirs = 1); with two directions (dirs = 2) also p(i+t) - p(i) != -t. Every check
prints PASS or FAIL; the exit code is 0 when all of them pass.
  1. range_all.txt agrees with the OEIS wherever the row is known: h = 0 (n!); h = 1, computed here from
     the recurrences of A000255 (one diagonal: T(n, 1) = D(n) + D(n-1)) and A002464 (two diagonals);
     two diagonals with h = 2 (A396796, terms copied on 18 December 2026); full range (A099152, A000170);
  2. an exhaustive search (counts_range.c) gives the same values for all n <= 11, all h, both directions;
  3. the dynamic program over rows (counts_range_dp.c) gives the same values for n = 12, 13, 14 and
     h = 1..4, both directions;
  4. the drafts of the new OEIS entries (OEIS_DRAFT.md) contain the same terms as range_all.txt;
  5. the stored logs of the second check by newly written programs (recheck/*.log) report no
     discrepancies: 210 values for n <= 14, 32 for n = 15..22, 42 for the row h = 2 up to n = 23.
The heavier second check itself: python3 range_counts/recheck/check_range.py small (about 9 minutes),
... big (about 40 minutes), python3 range_counts/recheck/check_dense.py (about 4 minutes, 3.2 GB).
Needs gcc and Python 3. The programs are built and run in a temporary folder.
"""
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from range_tools import A000170, A099152, KNOWN  # noqa: E402  (OEIS terms copied on 18.12.2026)

T = {}
for line in open(os.path.join(HERE, 'range_all.txt')):
    if not line.startswith('#'):
        d, n, h, v = map(int, line.split())
        T[(d, n, h)] = v

passed = []


def report(name, ok, detail=''):
    passed.append(ok)
    print('%s  %s%s' % ('PASS' if ok else 'FAIL', name, '  (%s)' % detail if detail else ''))
    sys.stdout.flush()


def table(text):
    """{(n, h): value} from the output "n=…: v0 v1 …" of counts_range and counts_range_dp ("?" skipped)."""
    out = {}
    for n, rest in re.findall(r'^n=(\d+):(.*)$', text, re.M):
        for h, v in enumerate(rest.split()):
            if v != '?':
                out[(int(n), h)] = int(v)
    return out


# 1. known OEIS rows
D = [1, 0]
H2 = [1, 1, 0, 0]                                  # A002464 (Hertzsprung's problem)
for n in range(2, 40):
    D.append((n - 1) * (D[-1] + D[-2]))
for n in range(4, 40):
    H2.append((n + 1) * H2[n - 1] - (n - 2) * H2[n - 2] - (n - 5) * H2[n - 3] + (n - 3) * H2[n - 4])
ref = {}
for (d, n, h) in T:
    if h == 0:
        ref[(d, n, h)] = ('n!', math.factorial(n))
    elif h >= n - 1:
        seq, name = (A099152, 'A099152') if d == 1 else (A000170, 'A000170')
        if n < len(seq):
            ref[(d, n, h)] = (name, seq[n])
    elif h == 1:
        ref[(d, n, h)] = ('A000255', D[n] + D[n - 1]) if d == 1 else ('A002464', H2[n])
    elif (d, h) in KNOWN and n < len(KNOWN[(d, h)][1]):
        ref[(d, n, h)] = KNOWN[(d, h)][0], KNOWN[(d, h)][1][n]
bad = [k for k in ref if ref[k][1] != T[k]]
names = sorted({v[0] for v in ref.values()})
report('range_all.txt agrees with the OEIS where the row is known: %d values (%s)' % (len(ref), ', '.join(names)),
       not bad, 'differ at %s' % bad[:5] if bad else '')

tmp = tempfile.mkdtemp(prefix='range_check_')
try:
    def build(src):
        out = os.path.join(tmp, os.path.splitext(src)[0])
        subprocess.run(['gcc', '-O3', '-march=native', '-o', out, os.path.join(HERE, src)], check=True)
        return out

    brute, dp = build('counts_range.c'), build('counts_range_dp.c')

    # 2. exhaustive search, n <= 11
    bad, cnt = [], 0
    for d in (1, 2):
        got = table(subprocess.run([brute, '11', str(d)], check=True, capture_output=True, text=True).stdout)
        for (n, h), v in got.items():
            cnt += 1
            if T.get((d, n, h)) != v:
                bad.append((d, n, h))
    report('exhaustive search (counts_range.c) gives the same %d values, n <= 11' % cnt, cnt > 0 and not bad,
           'differ at %s' % bad[:5] if bad else '')

    # 3. dynamic program, n = 12..14, h = 1..4
    bad, cnt = [], 0
    for d in (1, 2):
        got = table(subprocess.run([dp, '12', '14', str(d), '1', '4'], check=True, capture_output=True,
                                   text=True).stdout)
        for (n, h), v in got.items():
            cnt += 1
            if T.get((d, n, h)) != v:
                bad.append((d, n, h))
    report('dynamic program (counts_range_dp.c) gives the same %d values, n = 12..14, h = 1..4' % cnt,
           cnt == 24 and not bad, 'differ at %s' % bad[:5] if bad else '')
finally:
    shutil.rmtree(tmp, ignore_errors=True)

# 4. the drafts of the new OEIS entries
draft = re.sub(r'\s+', ' ', open(os.path.join(HERE, 'OEIS_DRAFT.md'), encoding='utf-8').read())
for d, h in ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4)):
    seq, n = [1], 1
    while (d, n, min(h, n - 1)) in T:
        seq.append(T[(d, n, min(h, n - 1))])
        n += 1
    report('OEIS_DRAFT.md: %s, h = %d: terms n = 0..%d as in range_all.txt' % ('one diagonal' if d == 1 else
           'two diagonals', h, len(seq) - 1), ', '.join(map(str, seq)) in draft)

# 5. the stored logs of the second check
for log, pat, count in (('check_small.log', r'TOTAL small: agree (\d+), discrepancies (\d+)', 210),
                        ('check_big.log', r'TOTAL big: agree (\d+), discrepancies (\d+)', 32),
                        ('check_dense.log', r'TOTAL: agree (\d+), discrepancies (\d+)', 42)):
    m = re.search(pat, open(os.path.join(HERE, 'recheck', log), encoding='utf-8').read())
    report('recheck/%s: %s values agree, %s discrepancies' % (log, m.group(1) if m else '?', m.group(2) if m else '?'),
           m is not None and int(m.group(1)) == count and m.group(2) == '0')

print('%d of %d checks passed' % (sum(passed), len(passed)))
sys.exit(0 if all(passed) else 1)
