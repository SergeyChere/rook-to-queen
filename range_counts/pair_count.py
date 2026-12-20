"""The effect of the diagonal and the count of pairs of squares (Section 5 of the paper).

    python3 pair_count.py [range_all.txt]

The effect of the diagonal: eff(n, h) = ln(n!/T(n, h)).
The count of pairs: lam(n, h) = d * sum_{t=1..h} (n-t)^2 / (n(n-1)) is the mean number of pairs of pieces attacking each
other along a diagonal at distance at most h in a random placement of rooks (d is the number of directions).
There are exactly (n-t)^2 pairs of squares of one diagonal at distance t; a pair is occupied with probability 1/(n(n-1)).
The share lam(n, h)/lam(n, n-1) tends to 1 - (1 - h/n)^3.

Prints: the range at which 90% of the effect and 90% of the pairs are reached (n = 9..14), a table for n = 14,
the ratio T(n, h)/n! to the limit exp(-d*h) (Proposition 3) for small h, and the extrapolation of this
ratio from the exact terms of A396796 (two diagonals, h = 2, n <= 24; the terms are taken from the OEIS).
"""
import math
import sys
from fractions import Fraction

from range_tools import KNOWN


def load(path):
    T = {}
    for line in open(path):
        if line.startswith('#') or not line.strip():
            continue
        d, n, h, v = map(int, line.split()[:4])
        T[(d, n, h)] = v
    return T


def lam(n, h, d):
    return d * sum((n - t) ** 2 for t in range(1, h + 1)) / (n * (n - 1))


def eff(T, d, n, h):
    return math.log(math.factorial(n) / T[(d, n, h)])


def main():
    T = load(sys.argv[1] if len(sys.argv) > 1 else 'range_all.txt')
    for d in (1, 2):
        print("\n=== diagonals: %d ===" % d)
        print(" n  effect  pairs(lam)  effect/lam  h90(measured)  h90(pairs)")
        for n in range(9, 15):
            full, lfull = eff(T, d, n, n - 1), lam(n, n - 1, d)
            hm = min(h for h in range(1, n) if eff(T, d, n, h) >= 0.9 * full)
            hp = min(h for h in range(1, n) if lam(n, h, d) >= 0.9 * lfull)
            print("%2d  %6.3f  %7.3f   %8.3f   %4d (%.2fn)  %3d (%.2fn)"
                  % (n, full, lfull, full / lfull, hm, hm / n, hp, hp / n))
        n = 14
        full, lfull = eff(T, d, n, n - 1), lam(n, n - 1, d)
        print("\nn = 14:  h  effect   lam   effect/lam  share(measured)  share(pairs)  1-(1-h/n)^3")
        for h in range(1, n):
            e, l = eff(T, d, n, h), lam(n, h, d)
            print("        %2d  %6.3f %6.3f   %6.3f     %6.3f      %6.3f      %6.3f"
                  % (h, e, l, e / l, e / full, l / lfull, 1 - (1 - h / n) ** 3))
        print("\nT(n, h)/n! and the limit exp(-%d h):" % d)
        for h in (1, 2, 3, 4):
            ns = sorted(n for (dd, n, hh) in T if dd == d and hh == h and n >= 10)
            row = ["n=%d: %.5f" % (n, T[(d, n, h)] / math.factorial(n)) for n in ns if n in (10, 12, 14, 18, 21)]
            print("  h = %d: %s; limit %.5f" % (h, ", ".join(row), math.exp(-d * h)))
    # Extrapolation to n = infinity: a polynomial in 1/n of degree k through the last k + 1 points.
    seq = KNOWN[(2, 2)][1]
    top = len(seq) - 1
    f = {n: Fraction(seq[n], math.factorial(n)) for n in range(10, top + 1)}
    print("\nProposition 3, two diagonals, h = 2 (A396796, n <= %d): the limit must be exp(-4) = %.6f" % (top, math.exp(-4)))
    print("  T/n! for n = 14, 18, 21, 24: " + ", ".join("%.5f" % float(f[n]) for n in (14, 18, 21, 24)))
    for k in (2, 3, 4, 5):
        ns = list(range(top - k, top + 1))
        xs = [Fraction(1, n) for n in ns]
        val = Fraction(0)
        for i, xi in enumerate(xs):                       # the Lagrange formula at x = 0
            w = Fraction(1)
            for j, xj in enumerate(xs):
                if j != i:
                    w *= -xj / (xi - xj)
            val += w * f[ns[i]]
        print("  polynomial of degree %d in 1/n over n = %d..%d: %.6f" % (k, ns[0], top, float(val)))


if __name__ == '__main__':
    main()
