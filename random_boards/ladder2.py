"""The queens ladder, second pass: the torus, excluded diagonals, a step between d = 3 and d = 4,
growth at d = 4, stronger checks on the blind layer.

    python3 ladder2.py check                  checks of the builders and statement T0
    python3 ladder2.py torus out.csv
    python3 ladder2.py exdiag out.csv [n] [d]
    python3 ladder2.py between out.csv
    python3 ladder2.py scaling4 out.csv [n]
    python3 ladder2.py probe out.csv

The predictions were recorded before the run: PREDICTIONS2.md.  p is the share of allowed squares.
"""
import csv
import os
import random
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
import cform as F  # noqa: E402
from cform import Builder, Inst  # noqa: E402

XC_LIMIT = 2000000
XC_LIMIT_BIG = 20000000
CONF_BIG = 2000000
CONF_EX = 300000       # added after the first attempt at exdiag: without a limit the run did not fit in time


def board2(n, allowed, diag=None, anti=None, torus=False):
    """An n x n board with the allowed squares allowed.
    diag, anti: None means the diagonals of this direction are ignored; True means all are taken into account;
    a set means only the listed ones are taken into account (for anti: the sums r + c).
    torus=False: the diagonals r - c and r + c, at most one piece on each.
    torus=True:  the diagonals (c - r) mod n and (c + r) mod n, exactly one piece on each."""
    b = Builder()
    for r in range(n):
        b.e(('R', r))
    for c in range(n):
        b.e(('C', c))
    if torus:
        for i in range(n):
            if diag:
                b.e(('D', i))
        for i in range(n):
            if anti:
                b.e(('A', i))
    for r, c in sorted(allowed):
        els = [b.e(('R', r)), b.e(('C', c))]
        dk = (c - r) % n if torus else r - c
        ak = (c + r) % n if torus else r + c
        if diag is True or (diag and dk in diag):
            els.append(b.e(('D', dk), torus))
        if anti is True or (anti and ak in anti):
            els.append(b.e(('A', ak), torus))
        b.opt((r, c), els)
    return b.build()


def cells(n, p, rng):
    return {(r, c) for r in range(n) for c in range(n) if rng.random() < p}


def make(job):
    mode, rung, n, par, extra, seed = job
    rng = random.Random('%s-%s-%d-%s-%s-%d' % (mode, rung, n, par, extra, seed))
    if mode == 'torus':
        return board2(n, cells(n, par, rng), True, rung == 'd4t', True)
    if mode == 'exdiag':
        lines = [('D', i) for i in range(-(n - 1), n)]
        if rung == 4:
            lines += [('A', i) for i in range(2 * n - 1)]
        ex = set(rng.sample(lines, round(par * n)))
        allowed = {(r, c) for r in range(n) for c in range(n)
                   if ('D', r - c) not in ex and ('A', r + c) not in ex}
        return board2(n, allowed, True, rung == 4)
    if mode == 'between':
        active = {i for i in range(2 * n - 1) if rng.random() < extra}
        return board2(n, cells(n, par, rng), True, active)
    if mode in ('scaling4', 'probe'):
        return board2(n, cells(n, par / n if mode == 'scaling4' else par, rng), True, True)
    raise ValueError(mode)


def cadical(inst, budget=None):
    from pysat.solvers import Solver
    s = Solver(name='cadical153', bootstrap_with=F.to_cnf(inst))
    if budget is None:
        sat = s.solve()
    else:
        s.conf_budget(budget)
        sat = s.solve_limited()
    conf = s.accum_stats()['conflicts']
    s.delete()
    return sat, conf


def cpsat(inst, tlimit):
    """CP-SAT with linear relaxation, one thread. -> True | False | None (out of time)."""
    from ortools.sat.python import cp_model
    m = cp_model.CpModel()
    x = [m.NewBoolVar('') for _ in range(inst.m)]
    for e, lst in enumerate(inst.occ()):
        if e < inst.np:
            m.AddExactlyOne([x[i] for i in lst])
        elif len(lst) > 1:
            m.AddAtMostOne([x[i] for i in lst])
    sv = cp_model.CpSolver()
    sv.parameters.num_workers = 1
    sv.parameters.linearization_level = 2
    sv.parameters.max_time_in_seconds = tlimit
    r = sv.Solve(m)
    return True if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) else False if r == cp_model.INFEASIBLE else None


def measure(job):
    """The answer is taken from CaDiCaL; if it hit its limit, from xc; then from the checks (a rejection by L1, counting or
    parity proves that there is no solution); then from CP-SAT (20 s).  The source of the answer is in the column answer_from."""
    mode, rung, n, par, extra, seed = job
    inst = make(job)
    big = mode == 'scaling4'
    sat, conf = cadical(inst, {'scaling4': CONF_BIG, 'exdiag': CONF_EX}.get(mode))
    src = 'cadical'
    l1 = F.l1(inst)[0]
    lp = F.lp(inst)
    par_ok = F.gf2(inst)[0]
    st, _, nodes, _ = F.run_xc(inst, 'first', XC_LIMIT_BIG if big else XC_LIMIT, 0)
    assert st == 'LIMIT' or sat is None or (st == 'SAT') == sat, 'xc and CaDiCaL disagree'
    if sat is None and st != 'LIMIT':
        sat, src = st == 'SAT', 'xc'
    if sat is None and (l1 == 'dead' or not lp or not par_ok):
        sat, src = False, 'check'
    if sat is None:
        sat, src = cpsat(inst, 20), 'cpsat'
    assert not (sat and (l1 == 'dead' or not lp or not par_ok)), 'a check rejected a solvable instance'
    return [mode, rung, n, par, extra, seed, '' if sat is None else int(sat), l1, int(lp), int(par_ok), conf, st, nodes,
            src if sat is not None else 'none']


HEAD = ['mode', 'rung', 'n', 'par', 'extra', 'seed', 'sat', 'L1', 'LP', 'parity_ok', 'cadical_conflicts', 'xc_status', 'xc_nodes',
        'answer_from']


def run(jobs, out, fn=measure, head=HEAD, chunk=10):
    with Pool(2) as pool, open(out, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(head)
        for row in pool.imap(fn, jobs, chunksize=chunk):
            w.writerow(row)
            f.flush()


def jobs_for(mode, only_n=None, only_rung=None):
    jobs = []
    if mode == 'torus':
        grid = {'d3t': (0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60),
                'd4t': (0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85)}
        for rung in ('d3t', 'd4t'):
            for n in (11, 13, 17, 19, 23):
                for p in grid[rung]:
                    jobs += [(mode, rung, n, p, 0, s) for s in range(100)]
    elif mode == 'exdiag':
        grid = {3: (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9), 4: (0.4, 0.6, 0.8, 0.9, 1.0, 1.1, 1.2, 1.4, 1.6)}
        for rung in (3, 4):
            for n in (12, 16, 20):
                if (only_n and n != only_n) or (only_rung and rung != only_rung):
                    continue
                for x in grid[rung]:
                    jobs += [(mode, rung, n, x, 0, s) for s in range(100)]
    elif mode == 'between':
        for n in (16, 20):
            for q in (0.0, 0.25, 0.5, 0.75, 1.0):
                for p in (0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45):
                    jobs += [(mode, 'q', n, p, q, s) for s in range(100)]
    elif mode == 'scaling4':
        for n in (40, 44, 48, 56, 64):
            if only_n and n != only_n:
                continue
            for c in (6.0, 6.5, 7.0, 7.5):
                jobs += [(mode, 4, n, c, 0, s) for s in range(40)]
    return jobs


# ---------- stronger checks on the blind layer at d = 4 ----------

def restrict(inst, keep):
    return Inst(inst.np, inst.ns, [inst.opts[i] for i in keep])


def probing(inst, check):
    """Probing: fix a candidate and apply the check; if it fails, remove the candidate; up to a fixed point.
    -> ('refuted' | 'open', how many candidates were removed)."""
    alive = list(range(inst.m))
    sets = [set(o) for o in inst.opts]
    removed = 0
    changed = True
    while changed:
        changed = False
        for i in list(alive):
            keep = [i] + [j for j in alive if j != i and not (sets[i] & sets[j])]
            if not check(restrict(inst, keep)):
                alive.remove(i)
                removed += 1
                changed = True
        if not check(restrict(inst, alive)):
            return 'refuted', removed
    return 'open', removed


def projections_ok(n, inst):
    """Is there a matching of the required size in each of the six projections onto two coordinates."""
    import numpy as np
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import maximum_bipartite_matching
    fam = {'R': [], 'C': [], 'D': [], 'A': []}
    labels = inst.labels
    for (r, c) in labels:
        fam['R'].append(r)
        fam['C'].append(c)
        fam['D'].append(r - c + n - 1)
        fam['A'].append(r + c)
    names = 'RCDA'
    for a in range(4):
        for b in range(a + 1, 4):
            x, y = fam[names[a]], fam[names[b]]
            g = csr_matrix((np.ones(len(x)), (x, y)), shape=(2 * n - 1, 2 * n - 1))
            size = int((maximum_bipartite_matching(g, perm_type='column') >= 0).sum())
            if size < n:
                return False
    return True


def measure_probe(job):
    mode, rung, n, par, extra, seed = job
    inst = make(job)
    sat, conf = cadical(inst)
    l1 = F.l1(inst)[0]
    lp = F.lp(inst)
    if sat or l1 == 'dead' or not lp:
        return None
    st, _, nodes, _ = F.run_xc(inst, 'first', XC_LIMIT, 0)
    p1 = probing(inst, lambda z: F.l1(z)[0] != 'dead')
    p2 = probing(inst, F.lp)
    return [n, par, seed, inst.m, int(projections_ok(n, inst)), p1[0], p1[1], p2[0], p2[1], nodes, conf]


def probe(out):
    grid = {12: (0.40, 0.45), 16: (0.33, 0.37), 20: (0.28, 0.32)}
    jobs = [('probe', 4, n, p, 0, s) for n in (12, 16, 20) for p in grid[n] for s in range(150)]
    with Pool(2) as pool, open(out, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['n', 'p', 'seed', 'candidates', 'projections_ok', 'L1_probe', 'L1_removed', 'LP_probe', 'LP_removed', 'xc_nodes', 'cadical_conflicts'])
        for row in pool.imap(measure_probe, jobs, chunksize=5):
            if row:
                w.writerow(row)
                f.flush()


# ---------- checks ----------

def brute_torus(n, anti):
    """An independent counter: search over rows with the sets of occupied lines (without xc and without cform)."""
    cols, ds, as_ = set(), set(), set()

    def rec(r):
        if r == n:
            return 1
        t = 0
        for c in range(n):
            d, a = (c - r) % n, (c + r) % n
            if c in cols or d in ds or (anti and a in as_):
                continue
            cols.add(c); ds.add(d); as_.add(a)
            t += rec(r + 1)
            cols.discard(c); ds.discard(d); as_.discard(a)
        return t
    return rec(0)


def check():
    ok = True
    full = lambda n: {(r, c) for r in range(n) for c in range(n)}
    # 1. the ordinary board: the numbers of placements of queens and agreement with the builder of the first pass
    import ladder as L1mod
    want = {4: 2, 5: 10, 6: 4, 7: 40, 8: 92, 9: 352}
    got = {n: F.run_xc(board2(n, full(n), True, True))[1] for n in want}
    print('queens, number of placements n = 4…9:', got, 'agree' if got == want else 'DO NOT AGREE')
    ok &= got == want
    rng = random.Random(7)
    same = 0
    for _ in range(40):
        n = rng.choice((6, 7, 8, 9))
        al = cells(n, 0.7, rng)
        for d in (2, 3, 4):
            a = F.run_xc(L1mod.board(n, d, al))[1]
            b = F.run_xc(board2(n, al, d >= 3, d >= 4))[1]
            same += a == b
    print('the same answer as the builder of the first pass: %d of 120' % same)
    ok &= same == 120
    # 2. the torus: the number of solutions against an independent search
    for anti, name, ns in ((False, 'd3t', (3, 5, 7, 9, 11)), (True, 'd4t', (5, 7, 11, 13))):
        a = {n: F.run_xc(board2(n, full(n), True, anti, True))[1] for n in ns}
        b = {n: brute_torus(n, anti) for n in ns}
        print('torus, %s, number of solutions:' % name, a, 'agrees with the independent search' if a == b else 'DOES NOT AGREE: %s' % b)
        ok &= a == b
    # 3. T0: even n on the torus, d = 3
    for n in range(2, 41, 2):
        inst = board2(n, full(n), True, False, True)
        l1, lp, par = F.l1(inst)[0], F.lp(inst), F.gf2(inst)[0]
        cnt = F.run_xc(inst)[1] if n <= 12 else None
        # the certificate modulo n: weights r for rows, -c for columns, d for diagonals
        w = {('R', r): r for r in range(n)}
        w.update({('C', c): -c for c in range(n)})
        w.update({('D', d): d for d in range(n)})
        cert = all((r - c + (c - r) % n) % n == 0 for r in range(n) for c in range(n)) and sum(w.values()) % n != 0
        good = l1 == 'open' and lp and (par is False) == (n % 4 == 2) and cert and cnt in (0, None)
        ok &= good
        print('T0, n = %2d: solutions %s, L1 %s, counting %s, parity %s, certificate modulo n %s%s' % (
            n, '-' if cnt is None else cnt, l1, 'admits' if lp else 'rejects',
            'rejects' if not par else 'blind', 'yes' if cert else 'NO', '' if good else '   <-- DISCREPANCY'))
    print('TOTAL:', 'all checks agree' if ok else 'THERE ARE DISCREPANCIES')
    return ok


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'check':
        sys.exit(0 if check() else 1)
    if mode == 'probe':
        probe(sys.argv[2])
    else:
        run(jobs_for(mode, int(sys.argv[3]) if len(sys.argv) > 3 else None, int(sys.argv[4]) if len(sys.argv) > 4 else None),
            sys.argv[2], chunk=2 if mode in ('scaling4', 'exdiag') else 10)
