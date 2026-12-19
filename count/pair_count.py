"""Эффект диагонали и подсчёт пар клеток (раздел 5.4 статьи).

    python3 pair_count.py [range_all.txt]

Эффект диагонали: eff(n, h) = ln(n!/T(n, h)).
Подсчёт пар: lam(n, h) = d * sum_{t=1..h} (n-t)^2 / (n(n-1)) — среднее число пар фигур, бьющих друг
друга по диагонали на расстоянии не больше h, в случайной расстановке ладей (d — число направлений).
Пар клеток одной диагонали на расстоянии t ровно (n-t)^2; пара занята с вероятностью 1/(n(n-1)).
Доля lam(n, h)/lam(n, n-1) стремится к 1 - (1 - h/n)^3.

Печатает: дальность, на которой набирается 90 % эффекта и 90 % пар (n = 9..14), таблицу при n = 14
отношение T(n, h)/n! к пределу exp(-d*h) (утверждение 3) для малых h и экстраполяцию этого
отношения по точным членам A396796 (две диагонали, h = 2, n <= 24; члены взяты из OEIS).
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
        print("\n=== диагоналей: %d ===" % d)
        print(" n  эффект  пар(lam)  эффект/lam  h90(замер)  h90(пары)")
        for n in range(9, 15):
            full, lfull = eff(T, d, n, n - 1), lam(n, n - 1, d)
            hm = min(h for h in range(1, n) if eff(T, d, n, h) >= 0.9 * full)
            hp = min(h for h in range(1, n) if lam(n, h, d) >= 0.9 * lfull)
            print("%2d  %6.3f  %7.3f   %8.3f   %4d (%.2fn)  %3d (%.2fn)"
                  % (n, full, lfull, full / lfull, hm, hm / n, hp, hp / n))
        n = 14
        full, lfull = eff(T, d, n, n - 1), lam(n, n - 1, d)
        print("\nn = 14:  h  эффект   lam   эффект/lam  доля(замер)  доля(пары)  1-(1-h/n)^3")
        for h in range(1, n):
            e, l = eff(T, d, n, h), lam(n, h, d)
            print("        %2d  %6.3f %6.3f   %6.3f     %6.3f      %6.3f      %6.3f"
                  % (h, e, l, e / l, e / full, l / lfull, 1 - (1 - h / n) ** 3))
        print("\nT(n, h)/n! и предел exp(-%d h):" % d)
        for h in (1, 2, 3, 4):
            ns = sorted(n for (dd, n, hh) in T if dd == d and hh == h and n >= 10)
            row = ["n=%d: %.5f" % (n, T[(d, n, h)] / math.factorial(n)) for n in ns if n in (10, 12, 14, 18, 21)]
            print("  h = %d: %s; предел %.5f" % (h, ", ".join(row), math.exp(-d * h)))
    # Экстраполяция к n = бесконечность: многочлен от 1/n степени k через k + 1 последних точек.
    seq = KNOWN[(2, 2)][1]
    top = len(seq) - 1
    f = {n: Fraction(seq[n], math.factorial(n)) for n in range(10, top + 1)}
    print("\nутверждение 3, две диагонали, h = 2 (A396796, n <= %d): предел должен быть exp(-4) = %.6f" % (top, math.exp(-4)))
    print("  T/n! при n = 14, 18, 21, 24: " + ", ".join("%.5f" % float(f[n]) for n in (14, 18, 21, 24)))
    for k in (2, 3, 4, 5):
        ns = list(range(top - k, top + 1))
        xs = [Fraction(1, n) for n in ns]
        val = Fraction(0)
        for i, xi in enumerate(xs):                       # формула Лагранжа в точке x = 0
            w = Fraction(1)
            for j, xj in enumerate(xs):
                if j != i:
                    w *= -xj / (xi - xj)
            val += w * f[ns[i]]
        print("  многочлен степени %d от 1/n по n = %d..%d: %.6f" % (k, ns[0], top, float(val)))


if __name__ == '__main__':
    main()
