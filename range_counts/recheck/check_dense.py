#!/usr/bin/env python3
"""The third check of the row h = 2 (one and two diagonals) by the program trange_dense.c: dense arrays instead of
hash tables, the exact value from two residues (modulo 2^64 and modulo 2^64 - 59).

    python3 check_dense.py           all n from 3 to 23 of ../range_all.txt: about 4 minutes on one core,
                                     up to 3.2 GB of memory (for n = 23)
    python3 check_dense.py 20        only n <= 20

Exit code 0 means no discrepancies.
"""
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 23
exe = os.path.join(HERE, 'trange_dense')
subprocess.run([os.environ.get('CC', 'gcc'), '-O3', '-march=native', '-o', exe, os.path.join(HERE, 'trange_dense.c')], check=True)

M = 2**64 - 59
INV = pow(2**64 % M, -1, M)          # the inverse of 2^64 modulo M


def residue(n, dirs, mod):
    out = subprocess.run([exe, str(n), str(dirs), str(mod)], capture_output=True, text=True, check=True).stdout
    return int(out.split('residue=')[1].split()[0])


ok = bad = 0
t00 = time.time()
for line in open(os.path.join(HERE, '..', 'range_all.txt'), encoding='utf-8'):
    if line.startswith('#') or not line.strip():
        continue
    d, n, h, t = map(int, line.split())
    if h != 2 or n < 3 or n > nmax:
        continue
    t0 = time.time()
    r1, r2 = residue(n, d, 0), residue(n, d, 1)
    value = r1 + 2**64 * ((r2 - r1) * INV % M)        # the only number below 2^64 * M with these residues
    good = (value == t)
    ok += good
    bad += not good
    print('%s dirs=%d n=%d h=2 T=%d [dense arrays, exact, %.0f s]%s' % (
        'agree      ' if good else 'DISCREPANCY', d, n, t, time.time() - t0, '' if good else ' got %d' % value), flush=True)
print('TOTAL: agree %d, discrepancies %d, time %.0f s' % (ok, bad, time.time() - t00), flush=True)
sys.exit(1 if bad else 0)
