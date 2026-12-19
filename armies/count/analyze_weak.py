"""Слабые слоны: полуслоны (results_semi) и слоны ограниченной дальности (results_range).

  python3 analyze_weak.py [папка]       # в папке — results/, results_semi/, results_range/ (по умолчанию эта)
Проверки и главные срезы; печатает отчёт (markdown).
"""
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = sys.argv[1] if len(sys.argv) > 1 else HERE
# OEIS A187235 (проверено 19.12.2026): n полуслонов на доске n×n, n = 1…12
A187235 = [1, 5, 51, 769, 15345, 381065, 11323991, 391861841, 15476988033, 687029386845, 33861652925595,
           1834814222811361]


def load(path):
    T = {}
    for line in open(path):
        p = line.split()
        if p and p[0] == 'T':
            T[(int(p[1]), int(p[2]), int(p[3]))] = int(p[4])
    return T


def slice_(T, n):
    return [sum(v for (r, x, y), v in T.items() if r == n - b and x + y == b) for b in range(n + 1)]


fails = []
semi = {}
for f in sorted(os.listdir(os.path.join(BASE, 'results_semi'))):
    m = re.match(r'semi_(\d+)\.txt$', f)
    if m:
        semi[int(m.group(1))] = load(os.path.join(BASE, 'results_semi', f))
full = {int(m.group(1)): load(os.path.join(BASE, 'results', f)) for f in os.listdir(os.path.join(BASE, 'results'))
        for m in [re.match(r'armies_(\d+)\.txt$', f)] if m}
for n, T in semi.items():
    if sum(v for (r, x, y), v in T.items() if r == 0 and x + y == n) != A187235[n - 1]:
        fails.append(f'A187235 n={n}')
    for r in range(n + 1):
        if T.get((r, 0, 0), 0) != math.comb(n, r) ** 2 * math.factorial(r):
            fails.append(f'ладьи n={n} r={r}')
    for key, v in full[n].items():                    # полуслон слабее слона: расстановок не меньше
        if T.get(key, 0) < v:
            fails.append(f'полуслоны < слоны n={n} {key}')

rng = {}
for f in sorted(os.listdir(os.path.join(BASE, 'results_range'))):
    m = re.match(r'range_n(\d+)_d(\d)_h(\d+)\.txt$', f)
    if m and os.path.getsize(os.path.join(BASE, 'results_range', f)) > 0:
        n, d, h = map(int, m.groups())
        rng[(n, d, h)] = slice_(load(os.path.join(BASE, 'results_range', f)), n)
for (n, d, h), row in rng.items():
    if row[0] != math.factorial(n):
        fails.append(f'дальность: ладьи n={n}')
    if h == n - 1:
        ref = slice_(full[n] if d == 2 else semi[n], n)
        if row != ref:
            fails.append(f'дальность: полная n={n} d={d}')
    if (n, d, h + 1) in rng and any(a < b for a, b in zip(row, rng[(n, d, h + 1)])):
        fails.append(f'дальность: монотонность n={n} d={d} h={h}')

print('## Проверки\n')
print('Все проверки прошли.' if not fails else 'НЕ ПРОШЛИ: ' + '; '.join(fails))
print('\n## Полуслоны: главный срез (n − b ладей и b полуслонов), b = 0…n\n')
for n in sorted(semi):
    print(f'n = {n}: ' + ', '.join(map(str, slice_(semi[n], n))))
print('\n## Отношение «полуслоны / слоны» на главном срезе\n')
for n in sorted(semi):
    a, b = slice_(semi[n], n), slice_(full[n], n)
    print(f'n = {n}: ' + ', '.join('—' if y == 0 else f'{x / y:.2f}' for x, y in zip(a, b)))
print('\n## Слоны ограниченной дальности h: главный срез, b = 0…n\n')
for (n, d, h) in sorted(rng):
    print(f'n = {n}, направлений {d}, h = {h}: ' + ', '.join(map(str, rng[(n, d, h)])))
