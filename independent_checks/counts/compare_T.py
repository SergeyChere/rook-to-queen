#!/usr/bin/env python3
"""Compare the independent brute force with the repository tables (arguments: brute output, range_all.txt, b-file)."""
import sys

mine = {}
for line in open(sys.argv[1]):
    d, n, h, v = map(int, line.split())
    mine[(d, n, h)] = v
repo = {}
for line in open(sys.argv[2]):
    if line.startswith('#') or not line.strip():
        continue
    d, n, h, v = map(int, line.split())
    repo[(d, n, h)] = v
nmax = max(n for (_, n, _) in mine)
checked = bad = 0
for key, v in mine.items():
    if key in repo:
        checked += 1
        if repo[key] != v:
            bad += 1
            print('DIFFERENT', key, v, repo[key])
    else:
        print('not in the repository table:', key)
missing = [k for k in repo if k[1] <= nmax and k not in mine]
print('T(n,h): %d values compared (n <= %d), %d differences, %d repository entries with n <= %d that I did not compute'
      % (checked, nmax, bad, len(missing), nmax))
# A099152 (one diagonal, full range) against the b-file, and the queens A000170 (two diagonals, full range)
bfile = {}
for line in open(sys.argv[3]):
    if line.strip() and not line.startswith('#'):
        n, v = line.split()
        bfile[int(n)] = int(v)
ok = all(mine[(1, n, n - 1)] == bfile[n] for n in range(2, nmax + 1))
print('A099152 b-file, n = 2..%d: %s' % (nmax, 'all agree' if ok else 'DIFFERENT'))
queens = {1: 1, 2: 0, 3: 0, 4: 2, 5: 10, 6: 4, 7: 40, 8: 92, 9: 352, 10: 724, 11: 2680, 12: 14200}   # A000170
ok = all(mine[(2, n, n - 1)] == queens[n] for n in range(1, nmax + 1) if n in queens)
print('queens A000170, n = 1..%d: %s' % (min(nmax, 12), 'all agree' if ok else 'DIFFERENT'))
# h = 1: successions (A000255-type) and Hertzsprung (A002464)
herz = {1: 1, 2: 0, 3: 0, 4: 2, 5: 14, 6: 90, 7: 646, 8: 5242, 9: 47622, 10: 479306, 11: 5296790}
ok = all(mine[(2, n, 1)] == herz[n] for n in range(2, nmax + 1) if n in herz)
print('Hertzsprung A002464 (two diagonals, h = 1), n = 1..%d: %s' % (min(nmax, 11), 'all agree' if ok else 'DIFFERENT'))
