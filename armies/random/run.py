"""Случайные доски для армий из ладей и слонов (шаг 3). Предсказания: ../PREDICTIONS2.md.

Доска n×n, клетка открыта с вероятностью p. Задача (n, b): n − b ладей и b слонов на открытых клетках.
Для каждой пары (n, b): грубый проход по p, затем точный вокруг места, где разрешима половина досок.
Доски при одних и тех же (n, p, номер) одинаковы для всех составов b.

Изменение после первых запусков (19.12.2026): SAT-решатель вызывается, только если проверка «по
отдельности» (два паросочетания) прошла, — иначе ответ уже известен. Причина: на досках, где ладьям не
хватает паросочетания, решатель тратил миллионы конфликтов (это известная трудность резолюции на задачах
о паросочетаниях), и счёт шёл часами. Если решатель исчерпал миллион конфликтов, ответ даёт CP-SAT.
Второе изменение (с пар n = 24, кроме b = 0 и b = 2, и для всех прогонов с полуслонами): решатель
вызывается, только если доску пропустила и проверка счётом (LP_FIRST); причина та же — при b = 1 доски
без совершенного паросочетания ладей проходят проверку «по отдельности», и решатель тратит на них
миллион конфликтов. Ответы от порядка проверок не зависят; число конфликтов в сводке берётся только
по доскам, которые прошли обе проверки, поэтому пары, посчитанные до и после изменения, сравнимы.

  python3 run.py [папка=data] [потоков=2] [размеры через запятую] [one_dir]
Пишет по файлу data/n{n}_b{b}.csv на пару; готовые пары пропускает.
Переменные окружения: ARMY_NFINE — досок на точку точной сетки (по умолчанию 100);
ARMY_COMPS=edges+half — только составы b = 0, n/2, n (для больших досок).
"""
import csv
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
import army as A  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else 'data'
THREADS = int(sys.argv[2]) if len(sys.argv) > 2 else 2
SIZES = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [12, 16, 20, 24]
ONE_DIR = len(sys.argv) > 4 and sys.argv[4] == 'one_dir'
COARSE = [round(0.02 * k, 3) for k in range(1, 26)]      # 0,02 … 0,50
N_COARSE, STEP = 30, 0.005
N_FINE = int(os.environ.get('ARMY_NFINE', 100))           # досок на точку точной сетки
BUDGET = 1_000_000
LP_FIRST = True          # см. «Изменения» в описании
HEAD = ['n', 'b', 'phase', 'p', 'idx', 'open', 'sat', 'rook_match', 'bishop_match', 'sep', 'lp', 'conflicts', 'ms', 'limit']


def compositions(n):
    if os.environ.get('ARMY_COMPS') == 'edges+half':      # для больших досок: края и середина
        return [0, n // 2, n]
    return sorted(set([0, 1, 2, n // 4, n // 2, 3 * n // 4, n - 2, n - 1, n]))


def board(n, p, idx):
    rng = np.random.default_rng([n, int(round(p * 1000)), idx, 20261219])
    m = rng.random((n, n)) < p
    return [(int(i), int(j)) for i, j in zip(*np.nonzero(m))]


def one(n, b, phase, p, idx):
    cells = board(n, p, idx)
    r = n - b
    mr, mb = A.matching_sizes(cells, ONE_DIR)
    sep = int(mr >= r and mb >= b)
    if not sep:                       # ответ уже известен: решатель не вызывается
        return [n, b, phase, p, idx, len(cells), 0, mr, mb, 0, 0, '', 0, 0]
    if LP_FIRST and not A.lp_feasible(cells, r, b, ONE_DIR):
        return [n, b, phase, p, idx, len(cells), 0, mr, mb, 1, 0, '', 0, 0]
    t0 = time.time()
    sat, _, conf = A.solve(cells, r, b, ONE_DIR, BUDGET)
    ms = int(1000 * (time.time() - t0))
    lim = 0
    if sat is None:                   # лимит конфликтов: ответ даёт CP-SAT
        lim = 1
        sat = A.solve_cpsat(cells, r, b, ONE_DIR, 600.0)
    if LP_FIRST:
        lp = 1
    else:
        lp = 1 if sat else int(A.lp_feasible(cells, r, b, ONE_DIR)) if sat is not None else ''
    return [n, b, phase, p, idx, len(cells), {True: 1, False: 0, None: -1}[sat], mr, mb, sep, lp, conf, ms, lim]


def frac(rows):
    k = [x for x in rows if x[6] >= 0]
    return sum(x[6] for x in k) / max(1, len(k))


def pair(args):
    n, b = args
    path = os.path.join(OUT, f'n{n}_b{b}.csv')
    if os.path.exists(path):
        return path
    t0 = time.time()
    rows, fr = [], {}
    for p in COARSE:
        part = [one(n, b, 'coarse', p, i) for i in range(N_COARSE)]
        rows += part
        fr[p] = frac(part)
        if p >= 0.06 and all(fr.get(round(p - 0.02 * k, 3), 0) == 1.0 for k in range(3)):
            break                                   # три точки подряд разрешимы все доски
    ps = sorted(fr)
    up = next((p for p in ps if fr[p] >= 0.5), ps[-1])
    lo = max([p for p in ps if p < up], default=up)
    if fr[up] > fr[lo]:
        centre = lo + (0.5 - fr[lo]) / (fr[up] - fr[lo]) * (up - lo)
    else:
        centre = up
    centre = round(round(centre / STEP) * STEP, 3)
    fine = {}

    def run_fine(p):
        p = round(p, 3)
        if p <= 0 or p >= 1 or p in fine:
            return
        part = [one(n, b, 'fine', p, 1000 + i) for i in range(N_FINE)]
        rows.extend(part)
        fine[p] = frac(part)

    for k in range(-4, 5):
        run_fine(centre + STEP * k)
    for _ in range(8):                              # если половина не попала в сетку — расширить
        ps = sorted(fine)
        if fine[ps[0]] >= 0.5:
            run_fine(ps[0] - STEP)
        elif fine[ps[-1]] < 0.5:
            run_fine(ps[-1] + STEP)
        else:
            break
    tmp = path + '.tmp'
    with open(tmp, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(HEAD)
        w.writerows(rows)
    os.replace(tmp, path)
    print(f'n={n} b={b}: {len(rows)} досок, {time.time() - t0:.0f} с, центр {centre}', flush=True)
    return path


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    tasks = [(n, b) for n in SIZES for b in compositions(n)]
    with Pool(THREADS) as pool:
        for _ in pool.imap_unordered(pair, tasks, chunksize=1):
            pass
    print('готово', flush=True)
