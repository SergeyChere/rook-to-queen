"""Agreement of the known terms of A099152 with the growth rate from the preprint of Oakwood (certXiv:2612.00063).

    python3 growth_check.py [b099152.txt]

The preprint states a(n) = n! * exp(n V + o(n)), rho = exp(V) = 0.65545318586834740913932260...
(between ...091 and ...093 in the last digits). The preprint is not refereed, so below is a check of
the agreement of our numbers with this value, not a confirmation of the theorem.

Prints for every n:
  ratio        a(n)/a(n-1)
  ratio-n*rho  the difference from n*rho
  k(n)         n^2 * (ratio/(n*rho) - 1)
  C(n)         a(n) / (n! * rho^n)
  eff/n        ln(n!/a(n)) / n      (limit by the preprint: -V = 0.42243)
and the extrapolation of C from neighbouring pairs, assuming C(n) = C + d/n,
and also the forecast a(24)/a(23) = 24*rho*(1 + k/24^2) with k in the given interval.
"""
import sys
from decimal import Decimal, getcontext
from math import factorial

getcontext().prec = 60
RHO = Decimal("0.65545318586834740913932260")
K_LO, K_HI = Decimal("0.22"), Decimal("0.27")      # spread of k(n) for n = 17..23: 0.224..0.258


def load(path):
    a = {}
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        n, v = line.split()[:2]
        a[int(n)] = int(v)
    return a


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'b099152.txt'
    a = load(path)
    top = max(a)
    print("rho = %s, V = ln rho = %.10f" % (RHO, RHO.ln()))
    print("%2s %21s %10s %11s %8s %9s %8s" % ("n", "a(n)", "ratio", "ratio-n*rho", "k(n)", "C(n)", "eff/n"))
    C = {}
    for n in range(4, top + 1):
        r = Decimal(a[n]) / Decimal(a[n - 1])
        C[n] = Decimal(a[n]) / (Decimal(factorial(n)) * RHO ** n)
        k = (r / (n * RHO) - 1) * n * n
        eff = -(Decimal(a[n]) / Decimal(factorial(n))).ln() / n
        print("%2d %21d %10.6f %+11.6f %+8.4f %9.6f %8.5f" % (n, a[n], r, r - n * RHO, k, C[n], eff))
    print("\nextrapolation of C with C(n) = C + d/n from the pairs (n-1, n):")
    for n in range(16, top + 1):
        print("  n = %2d: %.5f" % (n, n * C[n] - (n - 1) * C[n - 1]))
    nxt = top + 1
    lo = nxt * RHO * (1 + K_LO / (nxt * nxt))
    hi = nxt * RHO * (1 + K_HI / (nxt * nxt))
    print("\nforecast: a(%d)/a(%d) from %.5f to %.5f" % (nxt, top, lo, hi))
    print("          a(%d) from %d to %d" % (nxt, int(Decimal(a[top]) * lo), int(Decimal(a[top]) * hi)))
    print("          (without rho, from the increments of the ratios alone: %d*rho = %.5f)" % (nxt, nxt * RHO))


if __name__ == '__main__':
    main()
