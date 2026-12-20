"""Согласие известных членов A099152 с показателем роста из препринта Oakwood (certXiv:2612.00063).

    python3 growth_check.py [b099152.txt]

В препринте заявлено a(n) = n! * exp(n V + o(n)), rho = exp(V) = 0.65545318586834740913932260...
(между ...091 и ...093 в последних знаках). Препринт не рецензирован, поэтому ниже — проверка
согласия наших чисел с этим значением, а не подтверждение теоремы.

Печатает для каждого n:
  ratio        a(n)/a(n-1)
  ratio-n*rho  отличие от n*rho
  k(n)         n^2 * (ratio/(n*rho) - 1)
  C(n)         a(n) / (n! * rho^n)
  eff/n        ln(n!/a(n)) / n      (предел по препринту: -V = 0.42243)
и экстраполяцию C по соседним парам в предположении C(n) = C + d/n,
а также прогноз a(24)/a(23) = 24*rho*(1 + k/24^2) при k из заданного интервала.
"""
import sys
from decimal import Decimal, getcontext
from math import factorial

getcontext().prec = 60
RHO = Decimal("0.65545318586834740913932260")
K_LO, K_HI = Decimal("0.22"), Decimal("0.27")      # разброс k(n) при n = 17..23: 0.224..0.258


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
    print("\nэкстраполяция C при C(n) = C + d/n по парам (n-1, n):")
    for n in range(16, top + 1):
        print("  n = %2d: %.5f" % (n, n * C[n] - (n - 1) * C[n - 1]))
    nxt = top + 1
    lo = nxt * RHO * (1 + K_LO / (nxt * nxt))
    hi = nxt * RHO * (1 + K_HI / (nxt * nxt))
    print("\nпрогноз: a(%d)/a(%d) от %.5f до %.5f" % (nxt, top, lo, hi))
    print("         a(%d) от %d до %d" % (nxt, int(Decimal(a[top]) * lo), int(Decimal(a[top]) * hi)))
    print("         (без rho, по одним приращениям отношений: %d*rho = %.5f)" % (nxt, nxt * RHO))


if __name__ == '__main__':
    main()
