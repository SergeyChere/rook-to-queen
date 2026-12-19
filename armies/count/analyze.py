"""Разбор таблиц armies.c: проверки, главный срез, что помещается, сверка с предсказаниями шага 1.

  python3 analyze.py results            # папка с файлами armies_N.txt (и brute_N.txt, если есть)
Пишет отчёт в stdout (markdown).
"""
import math, os, re, sys

D = sys.argv[1] if len(sys.argv) > 1 else 'results'

# OEIS (проверено 19.12.2026): A002465 — n слонов на доске n×n (OFFSET 0);
# A274106 — k слонов на белых клетках (клетка (0,0) чёрная), строки n = 0..11;
# A378590 — k слонов на доске n×n, строки n = 0..4.
A002465 = [1, 1, 4, 26, 260, 3368, 53744, 1022320, 22522960, 565532992, 15915225216, 496911749920]
A274106 = [[1], [1], [1, 2], [1, 4, 2], [1, 8, 14, 4], [1, 12, 38, 32, 4], [1, 18, 98, 184, 100, 8],
           [1, 24, 188, 576, 652, 208, 8], [1, 32, 356, 1704, 3532, 2816, 632, 16],
           [1, 40, 580, 3840, 12052, 16944, 9080, 1280, 16],
           [1, 50, 940, 8480, 38932, 89256, 93800, 37600, 3856, 32],
           [1, 60, 1390, 16000, 98292, 322848, 540080, 412800, 116656, 7744, 32]]
A378590 = [[1], [1, 1], [1, 4, 4], [1, 9, 26, 26, 8], [1, 16, 92, 232, 260, 112, 16]]
E = {6: 0.305, 7: 0.300, 8: 0.296, 9: 0.293, 10: 0.291}   # оценка Пуассона из PREDICTIONS1.md


def load(n):
    T, W, time = {}, {}, None
    for line in open(os.path.join(D, f'armies_{n}.txt')):
        p = line.split()
        if p[0] == 'T': T[(int(p[1]), int(p[2]), int(p[3]))] = int(p[4])
        elif p[0] == 'W': W[int(p[1])] = (int(p[2]), int(p[3]))
        elif line.startswith('# time'): time = float(p[2])
    return T, W, time


ns = sorted(int(m.group(1)) for f in os.listdir(D) for m in [re.match(r'armies_(\d+)\.txt$', f)] if m)
data = {n: load(n) for n in ns}
fails = []

def check(cond, what):
    if not cond: fails.append(what)

for n in ns:
    T = data[n][0]
    for r in range(n + 1):                                   # одни ладьи
        check(T.get((r, 0, 0), 0) == math.comb(n, r) ** 2 * math.factorial(r), f'n={n} r={r}: ладьи')
    if n < len(A274106):                                     # слоны только на белых
        for k, v in enumerate(A274106[n]):
            check(T.get((0, k, 0), 0) == v, f'n={n} k={k}: A274106')
        check(all(T.get((0, k, 0), 0) == 0 for k in range(len(A274106[n]), n + 2)), f'n={n}: лишние белые')
    if n < len(A002465):                                     # n слонов
        check(sum(v for (r, x, y), v in T.items() if r == 0 and x + y == n) == A002465[n], f'n={n}: A002465')
    if n < len(A378590):                                     # k слонов
        for k, v in enumerate(A378590[n]):
            check(sum(w for (r, x, y), w in T.items() if r == 0 and x + y == k) == v, f'n={n} k={k}: A378590')
    if n % 2 == 0:                                           # симметрия цветов
        check(all(T.get((r, y, x), 0) == v for (r, x, y), v in T.items()), f'n={n}: симметрия цветов')
if 8 in data:
    check(sum(v for (r, x, y), v in data[8][0].items() if r == 5 and x + y == 7) > 0, 'n=8: 5 ладей + 7 слонов')
brute_ns = []                                              # вторая программа: перебор по клеткам
for n in ns:
    path = os.path.join(D, f'brute_{n}.txt')
    if os.path.exists(path):
        B = {}
        for line in open(path):
            p = line.split()
            if p and p[0] == 'T':
                B[(int(p[1]), int(p[2]), int(p[3]))] = int(p[4])
        same = {k: v for k, v in B.items() if v} == {k: v for k, v in data[n][0].items() if v}
        check(same, f'n={n}: armies.c и brute.c расходятся')
        brute_ns.append(n)

print('## Проверки\n')
print('Все проверки прошли.' if not fails else 'НЕ ПРОШЛИ: ' + '; '.join(fails))
if brute_ns:
    print(f'Таблицы armies.c и brute.c сравнены целиком при n = {min(brute_ns)}…{max(brute_ns)}.')


def M(n, r, b):
    return sum(v for (rr, x, y), v in data[n][0].items() if rr == r and x + y == b)


def split(n, r, b):
    return [data[n][0].get((r, x, b - x), 0) for x in range(b + 1)]   # по числу белых слонов 0..b


print('\n## Главный срез: n фигур, r = n − b ладей и b слонов\n')
for n in ns:
    row = [M(n, n - b, b) for b in range(n + 1)]
    f = math.factorial(n)
    print(f'n = {n}: ' + ', '.join(str(v) for v in row))
    print(f'   в долях n!: ' + ', '.join(f'{v / f:.3g}' for v in row))

print('\n## Разбиение слонов по цветам (белые + чёрные), главный срез\n')
for n in ns:
    for b in range(1, n + 1):
        s = split(n, n - b, b)
        print(f'n = {n}, b = {b}: ' + ', '.join(f'{x}+{b - x}: {v}' for x, v in enumerate(s)))

print('\n## П1: M(n, 1) / (n·n!) против оценки Пуассона E(n)\n')
for n in ns:
    if n < 2: continue
    q = M(n, n - 1, 1) / (n * math.factorial(n))
    e = E.get(n)
    tail = f'; E(n) = {e}, отношение {q / e:.3f}, в полосе [0,85; 1,05]: {"да" if 0.85 <= q / e <= 1.05 else "НЕТ"}' if e else ''
    print(f'n = {n}: {q:.4f}{tail}')

print('\n## П2: форма среза\n')
for n in ns:
    row = [M(n, n - b, b) for b in range(n + 1)]
    best = max(range(n + 1), key=lambda b: row[b])
    grow = all(row[b + 1] > row[b] for b in range(0, max(n - 2, 0)))
    print(f'n = {n}: максимум при b = {best} (n − b = {n - best}); рост до b = n − 2: {"да" if grow else "нет"}; '
          f'максимум/n! = {row[best] / math.factorial(n):.4g}; M(n,1) > M(n,0): {row[1] > row[0] if n > 0 else "-"}')

print('\n## П3: какие составы с r + b = n помещаются\n')
for n in ns:
    bad = [b for b in range(n + 1) if M(n, n - b, b) == 0]
    print(f'n = {n}: ' + ('все' if not bad else 'не помещаются b = ' + ', '.join(map(str, bad))))

print('\n## Полная таблица: наибольшее число слонов при r ладьях и наибольшее число фигур\n')
for n in ns:
    T = data[n][0]
    mb = [max([x + y for (rr, x, y) in T if rr == r], default=-1) for r in range(n + 1)]
    tot = max(r + mb[r] for r in range(n + 1))
    arg = [r for r in range(n + 1) if r + mb[r] == tot]
    print(f'n = {n}: наибольшее b при r = 0..n: {mb}; наибольшее число фигур {tot} (при r = {arg})')

print('\n## П4: время и работа по числу ладей\n')
for n in ns:
    T, W, t = data[n]
    print(f'n = {n}: {t} с; расстановок ладей по r: ' + ', '.join(f'{W[r][0]}' for r in range(n + 1)))
    print(f'   шагов динамики слонов по r: ' + ', '.join(f'{W[r][1]}' for r in range(n + 1)))
