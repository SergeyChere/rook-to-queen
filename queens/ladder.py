"""Лестница по ферзям: от ладей (d = 2) к ферзям (d = 4), запрещённые клетки и достройка.

Запуск: python3 ladder.py blocked|completion|scaling|completion2 out.csv
Для каждого экземпляра: ответ (CaDiCaL), локальная проверка L1, счёт (LP), шаги перебора xc.
"""
import csv
import os
import random
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'goals', 'form'))
import cform as F  # noqa: E402
from cform import Builder  # noqa: E402

XC_LIMIT = 2000000


def board(n, d, allowed):
    b = Builder()
    for r in range(n):
        b.e(('R', r))
    for c in range(n):
        b.e(('C', c))
    for r, c in sorted(allowed):
        els = [b.e(('R', r)), b.e(('C', c))]
        if d >= 3:
            els.append(b.e(('D', r - c), False))
        if d >= 4:
            els.append(b.e(('A', r + c), False))
        b.opt((r, c), els)
    return b.build()


def attacks(d, a, b):
    (r1, c1), (r2, c2) = a, b
    return r1 == r2 or c1 == c2 or (d >= 3 and r1 - c1 == r2 - c2) or (d >= 4 and r1 + c1 == r2 + c2)


def blocked_cells(n, p, rng):
    return {(r, c) for r in range(n) for c in range(n) if rng.random() < p}


def preplaced(n, d, k, rng):
    cells = [(r, c) for r in range(n) for c in range(n)]
    while True:
        placed = []
        free = cells[:]
        while len(placed) < k and free:
            q = rng.choice(free)
            placed.append(q)
            free = [x for x in free if not attacks(d, q, x)]
        if len(placed) == k:
            return set(placed) | set(free)


def measure(job):
    mode, d, n, par, seed = job
    from pysat.solvers import Solver
    rng = random.Random('%s-%d-%d-%s-%d' % (mode, d, n, par, seed))     # строка даёт один и тот же экземпляр при каждом запуске
    allowed = blocked_cells(n, par, rng) if mode == 'blocked' else preplaced(n, d, par, rng)
    inst = board(n, d, allowed)
    s = Solver(name='cadical153', bootstrap_with=F.to_cnf(inst))
    sat = s.solve()
    conf = s.accum_stats()['conflicts']
    s.delete()
    l1 = F.l1(inst)[0]
    lp = F.lp(inst)
    st, _, nodes, _ = F.run_xc(inst, 'first', XC_LIMIT, 0)
    assert st == 'LIMIT' or (st == 'SAT') == sat, 'xc и CaDiCaL разошлись'
    assert not (sat and (l1 == 'dead' or not lp)), 'проверка отвергла разрешимый экземпляр'
    return [mode, d, n, par, seed, int(sat), l1, int(lp), conf, st, nodes]


def main():
    mode, out = sys.argv[1], sys.argv[2]
    jobs = []
    if mode == 'blocked':
        for d in (2, 3, 4):
            for n in (12, 16, 20):
                for p in (0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60):
                    jobs += [(mode, d, n, p, s) for s in range(100)]
    elif mode == 'scaling':        # добавлено после первого прогона: рост с n у порога
        grid = {3: (0.12, 0.14, 0.16, 0.18, 0.20, 0.22, 0.24), 4: (0.20, 0.22, 0.24, 0.26, 0.28, 0.30, 0.32)}
        for d in (3, 4):
            for n in (24, 28, 32, 36, 40):
                for p in grid[d]:
                    jobs += [('blocked', d, n, p, s) for s in range(60)]
    elif mode == 'completion2':    # добавлено после первого прогона: больше расставленных ферзей
        for n in (16, 24, 32, 40):
            for frac in (0.5, 0.6, 0.7, 0.8, 0.9):
                jobs += [('completion', 4, n, round(frac * n), s) for s in range(60)]
    else:
        for d in (3, 4):
            for n in (16, 24, 32):
                for k in sorted({max(1, round(f * n)) for f in (0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50)}):
                    jobs += [(mode, d, n, k, s) for s in range(60)]
    with Pool(2) as pool, open(out, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['mode', 'd', 'n', 'par', 'seed', 'sat', 'L1', 'LP', 'cadical_conflicts', 'xc_status', 'xc_nodes'])
        for i, row in enumerate(pool.imap(measure, jobs, chunksize=20)):
            w.writerow(row)
            if i % 1000 == 0:
                f.flush()
                print(i, 'из', len(jobs), flush=True)


if __name__ == '__main__':
    main()
