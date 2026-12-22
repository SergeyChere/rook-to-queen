#!/usr/bin/env python3
"""Recompute the numerical statements of Sections 1.2, 5 and 6 of the paper from the raw data files.
Arguments: range_all.txt, b099152.txt"""
import math
import sys
from fractions import Fraction

T = {}
for line in open(sys.argv[1]):
    if line.startswith('#') or not line.strip():
        continue
    d, n, h, v = map(int, line.split())
    T[(d, n, h)] = v
a = {}
for line in open(sys.argv[2]):
    if line.strip() and not line.startswith('#'):
        n, v = line.split()
        a[int(n)] = int(v)

print('--- Section 5, n = 14')
f1 = T[(1, 14, 0)] / T[(1, 14, 1)]
f2 = T[(2, 14, 0)] / T[(2, 14, 1)]
print('first square reduces the number by %.4f (one diagonal) and %.4f (two)  [text: 2.54 and 7.48]' % (f1, f2))
w1 = T[(1, 14, 0)] / T[(1, 14, 13)]
w2 = T[(2, 14, 0)] / T[(2, 14, 13)]
print('whole diagonal reduces it by a factor %.2f (one) and %.0f (two)  '
      '[text: "237 for one diagonal and of 238 thousand for two"; before 22 Dec 2026 the sentence said "237 and 238 thousand"]'
      % (w1, w2))

print('--- ratio to the limit, n = 17, h = 4')
for d in (1, 2):
    r = T[(d, 17, 4)] / math.factorial(17) / math.exp(-4 * d)
    print('dirs %d: T/n! / e^-%dh = %.3f' % (d, d, r))
print('[text: 1.81 (one diagonal) and 2.72 (two)]')

print('--- the 90% range: smallest h with ln(n!/T(n,h)) >= 0.9 * ln(n!/T(n,n-1))')
for d in (1, 2):
    row = []
    for n in range(9, 15):
        full = math.log(math.factorial(n) / T[(d, n, n - 1)])
        hh = next(h for h in range(0, n) if math.log(math.factorial(n) / T[(d, n, h)]) >= 0.9 * full)
        # smallest range, also as a fraction of n, and the heuristic from the text (one diagonal)
        lam = lambda hh_: sum((n - t) ** 2 / (n * (n - 1)) for t in range(1, hh_ + 1))
        heur = next(h for h in range(0, n) if lam(h) >= 0.9 * lam(n - 1))
        row.append((n, hh, round(hh / n, 2), heur))
    print('dirs %d (n, h90, h90/n, h90 by the counting-pairs heuristic):' % d, row)
print('[text: 90% reached between 0.54n and 0.70n for n = 9..14; for one diagonal it agrees with the heuristic for all n;'
      ' for two: same for n = 9 and one larger for n = 10..14]')

print('--- Section 6.2: ratios')
print('a(23)/a(22) = %.4f   [text: 15.0824; forecast 15.08 +- 0.02]' % (a[23] / a[22]))
print('a(24)/a(23) = %.5f   [text: 15.73770; forecast 15.7369 .. 15.7383]' % (a[24] / a[23]))
print('--- Section 6.3: growth against rho = 0.6554531858683474')
rho = 0.6554531858683474
ks = []
for n in range(17, 25):
    k = n * n * (a[n] / (n * rho * a[n - 1]) - 1)
    ks.append(k)
print('k(n) for n = 17..24: min %.3f max %.3f   [text: between 0.22 and 0.26]' % (min(ks), max(ks)))
for n in (20, 22, 24):
    print('a(n)/(n! rho^n) at n = %d: %.4f' % (n, a[n] / (math.factorial(n) * rho ** n)))
print('[text: grows slowly towards about 1.59]')
print('a(24)/a(23) * 16.3927 -> a(25) ~ %.4e   [text: a(25)/a(24) in 16.3921..16.3934, a(25) ~ 6.3276e20]'
      % (a[24] * 16.3927))
print('a(25) range: %.4e .. %.4e' % (a[24] * 16.3921, a[24] * 16.3934))
print('--- the two new terms: digit count and parity/sign sanity')
print('a(23) =', a[23], ' a(24) =', a[24])
print('a(n) mod 4 for n = 20..24:', [(n, a[n] % 4) for n in range(20, 25)])
