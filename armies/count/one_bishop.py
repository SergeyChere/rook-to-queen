"""One bishop and n − 1 rooks: the exact formula and the limit of the share.

A placement is a permutation (n rooks) in which one rook is replaced by a bishop. A bishop on the square (i, j)
is admissible if there are no other rooks on its two diagonals. The number of permutations of the rest of the board
(n − 1)×(n − 1) avoiding the squares of these diagonals is given by inclusion-exclusion:

    sum over k from 0: (−1)^k · r_k · (n − 1 − k)!,

where r_k is the number of ways to place k non-attacking rooks on the squares of the two diagonals (the rook
polynomial of the "cross"). There are up to four squares of the cross at distance t from the bishop; two squares of one
diagonal stand in different rows and columns, and a square of one diagonal and a square of the other at the same
distance share a row or a column. Squares at different distances share no lines. So the rook polynomial
of the cross is the product over t of the polynomials 1 + (a + c)x + (C(a,2) + C(c,2))x², where a and c are the numbers
of squares at distance t on one and on the other diagonal.

    M(n, 1) = the sum over the squares (i, j) of the number of such permutations.

  python3 one_bishop.py [folder]    # a check against the tables of step 1 (results/ by default) and the share for large n
"""
import math
import os
import sys
from fractions import Fraction

import numpy as np


def arms(n, i, j):
    """The lengths of the four rays of the cross from the square (i, j)."""
    return min(i, j), min(n - 1 - i, n - 1 - j), min(i, n - 1 - j), min(n - 1 - i, j)


def segments(n, i, j):
    """A list (a, c, how many distances t have these a and c)."""
    nw, se, ne, sw = arms(n, i, j)
    cuts = sorted(set([0, nw, se, ne, sw]))
    out = []
    for lo, hi in zip(cuts, cuts[1:]):
        t = lo + 1
        out.append(((t <= nw) + (t <= se), (t <= ne) + (t <= sw), hi - lo))
    return out


def exact(n):
    """M(n, 1) exactly, in integers."""
    total = 0
    for i in range(n):
        for j in range(n):
            poly = [1]
            for a, c, cnt in segments(n, i, j):
                lin, quad = a + c, (a == 2) + (c == 2)
                for _ in range(cnt):
                    new = [0] * (len(poly) + 2)
                    for k, v in enumerate(poly):
                        new[k] += v
                        new[k + 1] += lin * v
                        new[k + 2] += quad * v
                    poly = new
            total += sum((-1) ** k * r * math.factorial(n - 1 - k) for k, r in enumerate(poly) if k <= n - 1)
    return total


def share(n, kmax=90):
    """The share M(n, 1)/(n·n!) in floating point: polynomials in x/(n − 1), truncated at degree kmax."""
    kmax = min(kmax, n - 1)
    s = 1.0 / (n - 1)
    # the factor (n − 1)^k (n − 1 − k)!/(n − 1)! and the sign
    f = np.ones(kmax + 1)
    for k in range(1, kmax + 1):
        f[k] = f[k - 1] / (1.0 - (k - 1) * s)
    f *= (-1.0) ** np.arange(kmax + 1)

    def power(base, e):
        res = np.zeros(kmax + 1)
        res[0] = 1.0
        while e:
            if e & 1:
                res = np.convolve(res, base)[:kmax + 1]
            base = np.convolve(base, base)[:kmax + 1]
            e >>= 1
        return res

    cache = {}
    total = 0.0
    for i in range((n + 1) // 2):                     # symmetries of the board: a triangle is enough
        for j in range(i, (n + 1) // 2):
            key = tuple(sorted(arms(n, i, j)[:2])) + tuple(sorted(arms(n, i, j)[2:]))
            if key not in cache:
                poly = np.zeros(kmax + 1)
                poly[0] = 1.0
                for a, c, cnt in segments(n, i, j):
                    base = np.zeros(kmax + 1)
                    base[0] = 1.0
                    if kmax >= 1:
                        base[1] = (a + c) * s
                    if kmax >= 2:
                        base[2] = ((a == 2) + (c == 2)) * s * s
                    poly = np.convolve(poly, power(base, cnt))[:kmax + 1]
                cache[key] = float(np.dot(poly, f))
            # how many squares of the board map to (i, j) under the symmetries
            orbit = set()
            for (x, y) in ((i, j), (j, i)):
                for (u, w) in ((x, y), (n - 1 - x, y), (x, n - 1 - y), (n - 1 - x, n - 1 - y)):
                    orbit.add((u, w))
            total += len(orbit) * cache[key]
    return total / (n * n)


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    res = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'results')
    known = {}
    for n in range(1, 12):
        path = os.path.join(res, f'armies_{n}.txt')
        if os.path.exists(path):
            known[n] = sum(int(p[4]) for p in (l.split() for l in open(path))
                           if p[0] == 'T' and int(p[1]) == n - 1 and int(p[2]) + int(p[3]) == 1)
    ok = all(exact(n) == known[n] for n in known if n >= 2)
    print('formula against the tables of step 1 for n = 2…11:', 'agree' if ok else 'DISCREPANCY')
    print('M(n, 1) for n = 12…20:', ', '.join(str(exact(n)) for n in range(12, 21)))
    for n in (11, 12, 20, 30):
        e = Fraction(exact(n), n * math.factorial(n))
        print(f'n = {n}: share exactly {float(e):.8f}, in floating point {share(n):.8f}')
    lim = 2 / math.e ** 2
    print(f'estimated limit: 2/e^2 = {lim:.6f}')
    for n in (50, 100, 200, 500, 1000, 2000):
        v = share(n)
        print(f'n = {n}: share {v:.6f}, difference from 2/e^2: {v - lim:+.6f}, difference·n: {(v - lim) * n:+.3f}', flush=True)
