"""Random boards for armies of rooks and bishops (step 3). Predictions: ../PREDICTIONS2.md.

An n×n board, a square is open with probability p. The problem (n, b): n − b rooks and b bishops on open squares.
For every pair (n, b): a coarse pass over p, then a fine one around the place where half of the boards are solvable.
The boards for the same (n, p, number) are the same for all compositions b.

A change after the first runs (19 Dec 2026): the SAT solver is called only if the check "separately"
(two matchings) passed; otherwise the answer is already known. The reason: on boards where the rooks lack
a matching, the solver spent millions of conflicts (a known difficulty of resolution on matching
problems), and the run took hours. If the solver exhausts a million conflicts, CP-SAT gives the answer.
The second change (from the pairs n = 24, except b = 0 and b = 2, and for all runs with semi-bishops): the solver
is called only if the board also passed the counting check (LP_FIRST); the reason is the same: for b = 1 boards
without a perfect matching of the rooks pass the check "separately", and the solver spends a
million conflicts on them. The answers do not depend on the order of the checks; the number of conflicts in the summary is taken only
over the boards that passed both checks, so pairs computed before and after the change are comparable.

  python3 run.py [folder=data] [threads=2] [sizes separated by commas] [one_dir]
Writes one file data/n{n}_b{b}.csv per pair; finished pairs are skipped.
Environment variables: ARMY_NFINE: boards per point of the fine grid (100 by default);
ARMY_COMPS=edges+half: only the compositions b = 0, n/2, n (for large boards).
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
N_FINE = int(os.environ.get('ARMY_NFINE', 100))           # boards per point of the fine grid
BUDGET = 1_000_000
LP_FIRST = True          # see "changes" in the description
HEAD = ['n', 'b', 'phase', 'p', 'idx', 'open', 'sat', 'rook_match', 'bishop_match', 'sep', 'lp', 'conflicts', 'ms', 'limit']


def compositions(n):
    if os.environ.get('ARMY_COMPS') == 'edges+half':      # for large boards: the edges and the middle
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
    if not sep:                       # the answer is already known: the solver is not called
        return [n, b, phase, p, idx, len(cells), 0, mr, mb, 0, 0, '', 0, 0]
    if LP_FIRST and not A.lp_feasible(cells, r, b, ONE_DIR):
        return [n, b, phase, p, idx, len(cells), 0, mr, mb, 1, 0, '', 0, 0]
    t0 = time.time()
    sat, _, conf = A.solve(cells, r, b, ONE_DIR, BUDGET)
    ms = int(1000 * (time.time() - t0))
    lim = 0
    if sat is None:                   # the conflict limit: CP-SAT gives the answer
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
            break                                   # three points in a row with all boards solvable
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
    for _ in range(8):                              # if the half was not inside the grid, widen it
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
    print(f'n={n} b={b}: {len(rows)} boards, {time.time() - t0:.0f} s, centre {centre}', flush=True)
    return path


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    tasks = [(n, b) for n in SIZES for b in compositions(n)]
    with Pool(THREADS) as pool:
        for _ in pool.imap_unordered(pair, tasks, chunksize=1):
            pass
    print('done', flush=True)
