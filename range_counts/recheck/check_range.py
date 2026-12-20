#!/usr/bin/env python3
"""The second check of the numbers T(n, h) of ../range_all.txt by two newly written programs
(full recheck of 20 Dec 2026): trange.c (a dynamic program over rows) and brute.c (backtracking).

    python3 check_range.py small      all n <= 14, exact counting: about 9 minutes on two cores
    python3 check_range.py big        n from 15 to 22, comparison modulo 2^64: about 40 minutes, up to 4.5 GB of memory
    python3 check_range.py big 23     the same including n = 23 (needs more than 8 GB of memory; these two values
                                      are also checked by check_dense.py, which needs 3.2 GB)

n <= 14: for h <= 4 the dynamic program in 128 bits, otherwise backtracking. n >= 15: the dynamic program, values modulo 2^64.
The programs are built here (gcc with OpenMP is needed).  Exit code 0 means no discrepancies.
"""
import math
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
stage = sys.argv[1] if len(sys.argv) > 1 else 'small'
nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 22
cc = os.environ.get('CC', 'gcc')
for out, src, extra in (('trange', 'trange.c', []), ('trange_exact', 'trange.c', ['-DEXACT']), ('brute', 'brute.c', [])):
    subprocess.run([cc, '-O3', '-march=native', '-fopenmp'] + extra + ['-o', os.path.join(HERE, out), os.path.join(HERE, src)], check=True)

rows = []
for line in open(os.path.join(HERE, '..', 'range_all.txt'), encoding='utf-8'):
    if line.startswith('#') or not line.strip():
        continue
    d, n, h, t = line.split()
    rows.append((int(d), int(n), int(h), int(t)))


def run(prog, n, h, d, threads=None):
    cmd = [os.path.join(HERE, prog), str(n), str(h), str(d)] + ([str(threads)] if threads else [])
    return subprocess.run(cmd, capture_output=True, text=True)


ok = bad = skipped = 0
t00 = time.time()
for d, n, h, t in rows:
    if (stage == 'small') != (n <= 14):
        continue
    t0 = time.time()
    if h == 0:
        good, how = (t == math.factorial(n)), 'n!'
    elif n <= 14 and h <= 4:
        good, how = (int(run('trange_exact', n, h, d, 2).stdout.split()[3]) == t), 'dynamic program, exact'
    elif n <= 14:
        good, how = (int(run('brute', n, h, d).stdout.split()[3]) == t), 'backtracking'
    elif n > nmax:
        print('skipped     dirs=%d n=%d h=%d: needs more memory (run: check_range.py big %d)' % (d, n, h, n), flush=True)
        skipped += 1
        continue
    else:
        r = run('trange', n, h, d, 2)
        out = r.stdout.split()
        if len(out) < 4:
            print('NOT COMPUTED dirs=%d n=%d h=%d: %s' % (d, n, h, r.stderr.strip()), flush=True)
            bad += 1
            continue
        good, how = (int(out[3]) == t % (1 << 64)), 'dynamic program modulo 2^64, %s' % out[5]
    ok += good
    bad += not good
    if not good or n >= 13:
        print('%s dirs=%d n=%d h=%d T=%d [%s, %.0f s]' % ('agree      ' if good else 'DISCREPANCY', d, n, h, t, how, time.time() - t0), flush=True)
print('TOTAL %s: agree %d, discrepancies %d, skipped %d, time %.0f s' % (stage, ok, bad, skipped, time.time() - t00), flush=True)
sys.exit(1 if bad else 0)
