"""The ladder by the range of the diagonal (third pass).

The piece: a rook that attacks along a diagonal at distance at most h.
  dirs = 1: one diagonal (c - r);  dirs = 2: both.   h = 0 is a rook, h = n - 1 the full diagonal.
An n x n board, every square allowed independently with probability p; n pieces must be placed.

    python3 ladder3.py check                checks of the builder
    python3 ladder3.py range out.csv [n]    the main run
    python3 ladder3.py summary a.csv b.csv … the summary table

The predictions were recorded before the run: PREDICTIONS3.md.
"""
import csv
import os
import random
import sys
from collections import defaultdict
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
import cform as F  # noqa: E402
from cform import Builder  # noqa: E402
import ladder2 as L2  # noqa: E402

XC_LIMIT = 2000000
CONF = 300000


def board_range(n, allowed, h, dirs):
    """Rows and columns are required; any h + 1 adjacent squares of a diagonal hold at most one piece."""
    b = Builder()
    for r in range(n):
        b.e(('R', r))
    for c in range(n):
        b.e(('C', c))
    for r, c in sorted(allowed):
        els = [b.e(('R', r)), b.e(('C', c))]
        if h > 0:
            d = c - r
            length, pos = n - abs(d), r - max(0, -d)
            for st in range(max(0, pos - h), min(pos, max(0, length - h - 1)) + 1):
                els.append(b.e(('D', d, st), False))
            if dirs == 2:
                a = c + r
                length = a + 1 if a < n else 2 * n - 1 - a
                pos = r - max(0, a - (n - 1))
                for st in range(max(0, pos - h), min(pos, max(0, length - h - 1)) + 1):
                    els.append(b.e(('A', a, st), False))
        b.opt((r, c), els)
    return b.build()


def make(job):
    _, dirs, n, p, h, seed = job
    rng = random.Random('range-%d-%d-%s-%d-%d' % (dirs, n, p, h, seed))
    return board_range(n, L2.cells(n, p, rng), h, dirs)


def measure(job):
    """As in ladder2.measure: the answer from CaDiCaL; at its limit from xc; then from the checks; then from CP-SAT."""
    mode, dirs, n, p, h, seed = job
    inst = make(job)
    sat, conf = L2.cadical(inst, CONF)
    src = 'cadical'
    l1 = F.l1(inst)[0]
    lp = F.lp(inst)
    par_ok = F.gf2(inst)[0]
    st, _, nodes, _ = F.run_xc(inst, 'first', XC_LIMIT, 0)
    assert st == 'LIMIT' or sat is None or (st == 'SAT') == sat, 'xc and CaDiCaL disagree'
    if sat is None and st != 'LIMIT':
        sat, src = st == 'SAT', 'xc'
    if sat is None and (l1 == 'dead' or not lp or not par_ok):
        sat, src = False, 'check'
    if sat is None:
        sat, src = L2.cpsat(inst, 20), 'cpsat'
    assert not (sat and (l1 == 'dead' or not lp or not par_ok)), 'a check rejected a solvable instance'
    return [mode, dirs, n, p, h, seed, '' if sat is None else int(sat), l1, int(lp), int(par_ok), conf, st, nodes,
            src if sat is not None else 'none']


HEAD = ['mode', 'dirs', 'n', 'p', 'h', 'seed', 'sat', 'L1', 'LP', 'parity_ok', 'cadical_conflicts', 'xc_status', 'xc_nodes',
        'answer_from']
def grid(n):
    return tuple(round(0.10 + 0.025 * i, 3) for i in range(21))      # p from 0.10 to 0.60 in steps of 0.025


SEEDS = 100
SIZES = (12, 16, 20, 24)


def ranges(n):
    return tuple(sorted({0, 1, 2, 3, 4, 5, 6, 8, n - 1}))


def jobs_for(only_n=None):
    jobs = []
    for n in SIZES:
        if only_n and n != only_n:
            continue
        for dirs in (1, 2):
            for h in ranges(n):
                if h == 0 and dirs == 2:
                    continue                      # rooks: the direction of the diagonal plays no role
                for p in grid(n):
                    jobs += [('range', dirs, n, p, h, s) for s in range(SEEDS)]
    return jobs


def run(jobs, out):
    with Pool(2) as pool, open(out, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(HEAD)
        for row in pool.imap(measure, jobs, chunksize=10):
            w.writerow(row)
            f.flush()


# ---------- checks ----------

def brute(n, allowed, h, dirs):
    by_r = defaultdict(list)
    for r, c in allowed:
        by_r[r].append(c)
    placed = []

    def ok(r, c):
        for qr, qc in placed:
            if qc == c:
                return False
            dr, dc = r - qr, c - qc
            if dr <= h and (dr == dc or (dirs == 2 and dr == -dc)):
                return False
        return True

    def rec(r):
        if r == n:
            return 1
        t = 0
        for c in by_r[r]:
            if ok(r, c):
                placed.append((r, c))
                t += rec(r + 1)
                placed.pop()
        return t
    return rec(0)


def check():
    rng = random.Random(3)
    # 1. numbers of placements on the full board: range 1 and full range against known sequences
    known = {(1, 1): {4: 11, 5: 53, 6: 309, 7: 2119},                 # permutations without p(i+1) = p(i) + 1
             (2, 1): {4: 2, 5: 14, 6: 90, 7: 646},                    # Hertzsprung's problem, OEIS A002464
             (1, 'full'): {4: 7, 5: 23, 6: 83, 7: 405},               # OEIS A099152
             (2, 'full'): {4: 2, 5: 10, 6: 4, 7: 40}}                 # OEIS A000170
    for (dirs, h), tab in known.items():
        for n, want in tab.items():
            hh = n - 1 if h == 'full' else h
            full = {(r, c) for r in range(n) for c in range(n)}
            inst = board_range(n, full, hh, dirs)
            got = F.run_xc(inst, 'count', 0, 0)[1]
            assert got == want == brute(n, full, hh, dirs), (dirs, h, n, got, want)
    print('1. Numbers of placements on the full board (n = 4..7; range 1 and full; one and two directions) agree with the known ones')
    # 2. random boards: the builder against an independent search
    tot = 0
    for _ in range(400):
        n = rng.randint(4, 7)
        h = rng.randint(0, n - 1)
        dirs = rng.randint(1, 2)
        allowed = L2.cells(n, rng.uniform(0.4, 1.0), rng)
        inst = board_range(n, allowed, h, dirs)
        assert F.run_xc(inst, 'count', 0, 0)[1] == brute(n, allowed, h, dirs)
        tot += 1
    print('2. Random boards: %d, the number of placements of the solver and of the search agree' % tot)
    # 3. at full range the builder agrees with the builder of the second pass
    for _ in range(100):
        n = rng.randint(4, 8)
        dirs = rng.randint(1, 2)
        allowed = L2.cells(n, rng.uniform(0.4, 1.0), rng)
        a = F.run_xc(board_range(n, allowed, n - 1, dirs), 'count', 0, 0)[1]
        b = F.run_xc(L2.board2(n, allowed, True, dirs == 2), 'count', 0, 0)[1]
        assert a == b
    print('3. Full range: 100 boards, agreement with the builder of the second pass')


# ---------- summary ----------

def summary(files):
    rows = []
    for fn in files:
        with open(fn) as f:
            rows += list(csv.DictReader(f))
    by = defaultdict(list)
    for r in rows:
        by[(int(r['n']), int(r['dirs']), int(r['h']), float(r['p']))].append(r)
    keys = sorted({(n, d, h) for n, d, h, _ in by})
    print('| n | directions | range h | threshold p* | grid point near the threshold | unsolvable there | of them invisible | '
          'median search steps there | largest number of CaDiCaL conflicts there | no answer |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for n, d, h in keys:
        ps = sorted(p for (nn, dd, hh, p) in by if (nn, dd, hh) == (n, d, h))
        frac = []
        for p in ps:
            rr = by[(n, d, h, p)]
            known = [r for r in rr if r['sat'] != '']
            frac.append(sum(int(r['sat']) for r in known) / max(1, len(known)))
        thr = None
        for i in range(len(ps) - 1):
            if frac[i] < 0.5 <= frac[i + 1]:
                thr = ps[i] + (0.5 - frac[i]) / (frac[i + 1] - frac[i]) * (ps[i + 1] - ps[i])
                break
        if thr is None:
            thr = ps[0] if frac[0] >= 0.5 else ps[-1]
        near = min(ps, key=lambda p: abs(p - thr))
        rr = by[(n, d, h, near)]
        uns = [r for r in rr if r['sat'] == '0']
        blind = [r for r in uns if r['L1'] != 'dead' and r['LP'] == '1' and r['parity_ok'] == '1']
        nodes = sorted(int(r['xc_nodes']) for r in rr)
        med = nodes[len(nodes) // 2] if len(nodes) % 2 else (nodes[len(nodes) // 2 - 1] + nodes[len(nodes) // 2]) / 2
        noans = sum(1 for p in ps for r in by[(n, d, h, p)] if r['sat'] == '')
        print('| %d | %d | %s | %.3f | %.2f | %d | %d (%s) | %s | %d | %d |' % (
            n, d, 'full' if h == n - 1 else str(h), thr, near, len(uns), len(blind),
            ('%.0f %%' % (100 * len(blind) / len(uns))) if uns else '—',
            ('%g' % med), max(int(r['cadical_conflicts']) for r in rr), noans))


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == 'check':
        check()
    elif mode == 'range':
        run(jobs_for(int(sys.argv[3]) if len(sys.argv) > 3 else None), sys.argv[2])
    elif mode == 'summary':
        summary(sys.argv[2:])
    else:
        print(__doc__)
