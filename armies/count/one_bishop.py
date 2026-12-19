"""Один слон и n − 1 ладей: точная формула и предел доли.

Расстановка — это перестановка (n ладей), в которой одну ладью заменили слоном. Слон в клетке (i, j)
годится, если на двух его диагоналях нет других ладей. Число перестановок остальной доски
(n − 1)×(n − 1), обходящих клетки этих диагоналей, даёт формула включений-исключений:

    сумма по k от 0: (−1)^k · r_k · (n − 1 − k)!,

где r_k — число способов поставить k не бьющих друг друга ладей на клетки двух диагоналей (ладейный
многочлен «креста»). Клетки креста на расстоянии t от слона — до четырёх штук; две клетки одной
диагонали стоят в разных строках и столбцах, а клетка одной диагонали и клетка другой на том же
расстоянии делят строку или столбец. Клетки на разных расстояниях линий не делят. Поэтому ладейный
многочлен креста — произведение по t многочленов 1 + (a + c)x + (C(a,2) + C(c,2))x², где a и c — число
клеток на расстоянии t на одной и на другой диагонали.

    M(n, 1) = сумма по клеткам (i, j) от числа таких перестановок.

  python3 one_bishop.py [папка]    # проверка по таблицам шага 1 (по умолчанию results/) и доли при больших n
"""
import math
import os
import sys
from fractions import Fraction

import numpy as np


def arms(n, i, j):
    """Длины четырёх лучей креста из клетки (i, j)."""
    return min(i, j), min(n - 1 - i, n - 1 - j), min(i, n - 1 - j), min(n - 1 - i, j)


def segments(n, i, j):
    """Список (a, c, сколько расстояний t с такими a и c)."""
    nw, se, ne, sw = arms(n, i, j)
    cuts = sorted(set([0, nw, se, ne, sw]))
    out = []
    for lo, hi in zip(cuts, cuts[1:]):
        t = lo + 1
        out.append(((t <= nw) + (t <= se), (t <= ne) + (t <= sw), hi - lo))
    return out


def exact(n):
    """M(n, 1) точно, целыми числами."""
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
    """Доля M(n, 1)/(n·n!) в плавающей точке: многочлены от x/(n − 1), усечённые до степени kmax."""
    kmax = min(kmax, n - 1)
    s = 1.0 / (n - 1)
    # множитель (n − 1)^k (n − 1 − k)!/(n − 1)! и знак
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
    for i in range((n + 1) // 2):                     # симметрии доски: достаточно треугольника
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
            # сколько клеток доски переходят в (i, j) при симметриях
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
    print('формула против таблиц шага 1 при n = 2…11:', 'совпало' if ok else 'РАСХОЖДЕНИЕ')
    print('M(n, 1) при n = 12…20:', ', '.join(str(exact(n)) for n in range(12, 21)))
    for n in (11, 12, 20, 30):
        e = Fraction(exact(n), n * math.factorial(n))
        print(f'n = {n}: доля точно {float(e):.8f}, в плавающей точке {share(n):.8f}')
    lim = 2 / math.e ** 2
    print(f'предел по оценке: 2/e^2 = {lim:.6f}')
    for n in (50, 100, 200, 500, 1000, 2000):
        v = share(n)
        print(f'n = {n}: доля {v:.6f}, разность с 2/e^2: {v - lim:+.6f}, разность·n: {(v - lim) * n:+.3f}', flush=True)
