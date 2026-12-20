"""A diagonal of bounded range: the reduction and its checks.

The piece: a rook that also attacks along a diagonal at distance at most h.
  mode = 1: only the diagonal of direction c - r;   mode = 2: both diagonals.
h = 0 is a rook; h >= n - 1 is a rook with one diagonal (mode 1) or a queen (mode 2).

Problem B_h (blocked squares): given an N x N board and a set of blocked squares, can N pieces be placed
on the allowed squares so that no two attack each other?

The reduction: perfect matching with conflict pairs (CPM) -> strict normal form ->
a board on which two allowed squares attack each other along a diagonal if and only if
they form a conflict pair.

    python3 range_reduction.py verify     all checks
    python3 range_reduction.py example    the smallest example: the formula (x) and (not x), h = 1
"""
import os
import random
import sys
from collections import defaultdict
from math import gcd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
import cform as F  # noqa: E402
from cform import Builder  # noqa: E402
from reduction import sat_to_cpm, sat_brute, cpm_count, random_cpm  # noqa: E402


# ---------- strict normal form ----------

def normalize_strict(k, edges, pairs):
    """An edge (x, y) that lies in p pairs is replaced by a path with 2p new rows and 2p new columns
    (the new vertex number t is both row t and column t):
        A1 = (x, n0), B1 = (n0, n0), A2 = (n0, n1), B2 = (n1, n1), ..., A(2p) = (n(2p-2), n(2p-1)),
        B(2p) = (n(2p-1), n(2p-1)), A(2p+1) = (n(2p-1), y).
    Every perfect matching takes either all A or all B.  The q-th pair of the edge moves to
    the square A(2q).  Its row n(2q-2) and its column n(2q-1) have degree 2, and the other squares of this row and
    this column lie in a column and a row that carry no conflicts.
    Pairs of edges with a common vertex are dropped.  -> (s, squares, conflicts [(square, square)])."""
    pairs = sorted({(min(a, b), max(a, b)) for a, b in pairs
                    if a != b and edges[a][0] != edges[b][0] and edges[a][1] != edges[b][1]})
    deg = defaultdict(int)
    for a, b in pairs:
        deg[a] += 1
        deg[b] += 1
    s = k
    cells, carrier = [], {}
    for i, (x, y) in enumerate(edges):
        p = deg[i]
        if p == 0:
            cells.append((x, y))
            continue
        new = list(range(s, s + 2 * p))
        s += 2 * p
        carrier[i] = []
        row = x
        for t in range(2 * p):
            if t % 2 == 1:
                carrier[i].append(len(cells))
            cells.append((row, new[t]))        # A(t+1)
            cells.append((new[t], new[t]))     # B(t+1)
            row = new[t]
        cells.append((row, y))                 # A(2p+1)
    nxt = defaultdict(int)
    conflicts = []
    for a, b in pairs:
        ca, cb = carrier[a][nxt[a]], carrier[b][nxt[b]]
        nxt[a] += 1
        nxt[b] += 1
        conflicts.append((ca, cb))
    return s, cells, conflicts


def check_strict(s, cells, conflicts):
    """Properties of the strict normal form."""
    rowdeg, coldeg = defaultdict(list), defaultdict(list)
    for i, (x, y) in enumerate(cells):
        rowdeg[x].append(i)
        coldeg[y].append(i)
    car = [c for pr in conflicts for c in pr]
    assert len(car) == len(set(car)), 'a square in two pairs'
    crow = {cells[c][0] for c in car}
    ccol = {cells[c][1] for c in car}
    assert len(crow) == len(car) and len(ccol) == len(car), 'carrier squares share a row or a column'
    for c in car:
        x, y = cells[c]
        assert len(rowdeg[x]) == 2 and len(coldeg[y]) == 2
        other_in_row = [i for i in rowdeg[x] if i != c][0]
        other_in_col = [i for i in coldeg[y] if i != c][0]
        assert cells[other_in_row][1] not in ccol and cells[other_in_col][0] not in crow
    return True


# ---------- placement on the board ----------

def layout_range(s, cells, conflicts, h):
    """The rows and columns of the graph get numbers on the board.  A block has width M = h + 2.
    Pair number j: the rows of its squares are M*j and M*j + 1, the columns M*j and M*j + 1 (diagonally adjacent squares).
    The other rows and columns get one per block.  -> (rho, gamma, W, g)."""
    M = h + 2
    rho, gamma = {}, {}
    for j, (a, b) in enumerate(conflicts):
        (xa, ya), (xb, yb) = cells[a], cells[b]
        rho[xa], rho[xb] = M * j, M * j + 1
        gamma[ya], gamma[yb] = M * j, M * j + 1
    m = len(conflicts)
    rest_r = [x for x in range(s) if x not in rho]
    rest_c = [y for y in range(s) if y not in gamma]
    for t, x in enumerate(rest_r):
        rho[x] = M * (m + t)
    for t, y in enumerate(rest_c):
        gamma[y] = M * (m + t)
    W = M * (s - m) + h + 1                    # margin: the last h + 1 lines of the zone are free
    while (W - s) < (h + 1) ** 2 + h + 1 or gcd(W - s, h + 1) != 1:
        W += 1
    return rho, gamma, W, W - s


def board_range(s, cells, conflicts, h):
    """The board of problem B_h.  -> (N, allowed squares, the squares of the graph on the board, forced squares)."""
    rho, gamma, W, g = layout_range(s, cells, conflicts, h)
    real = [(rho[x], gamma[y]) for x, y in cells]
    used_r, used_c = set(rho.values()), set(gamma.values())
    sr = [r for r in range(W) if r not in used_r]
    sc = [c for c in range(W) if c not in used_c]
    assert len(sr) == len(sc) == g
    tau = [((h + 1) * i) % g for i in range(g)]
    assert sorted(tau) == list(range(g))
    forced = [(sr[i], W + tau[i]) for i in range(g)] + [(W + tau[i], sc[i]) for i in range(g)]
    N = W + g
    return N, real + forced, real, forced


def attacks(a, b, h, mode):
    """Do the squares a and b attack each other along a diagonal (range h, mode 1 or 2)."""
    dr, dc = b[0] - a[0], b[1] - a[1]
    if dr == 0 or abs(dr) > h:
        return False
    return dr == dc or (mode == 2 and dr == -dc)


def check_board(N, allowed, real, forced, conflicts, h, mode):
    """Properties of the board: (1) the forced squares are the only allowed ones in their rows and columns;
    (2) two allowed squares attack each other along a diagonal if and only if they form a conflict pair."""
    assert len(set(allowed)) == len(allowed)
    rows, cols = defaultdict(int), defaultdict(int)
    for r, c in allowed:
        assert 0 <= r < N and 0 <= c < N
        rows[r] += 1
        cols[c] += 1
    for r, c in forced:
        assert rows[r] == 1 and cols[c] == 1
    # a row or a column without allowed squares occurs only for a vertex of the graph without edges (then the answer is "no")
    want = {frozenset((real[a], real[b])) for a, b in conflicts}
    by_d = defaultdict(list)
    for cell in allowed:
        by_d[cell[1] - cell[0]].append(cell)
    got = set()
    for lst in by_d.values():
        for i in range(len(lst)):
            for j in range(i + 1, len(lst)):
                if attacks(lst[i], lst[j], h, 1):
                    got.add(frozenset((lst[i], lst[j])))
    if mode == 2:
        by_a = defaultdict(list)
        for cell in allowed:
            by_a[cell[1] + cell[0]].append(cell)
        for lst in by_a.values():
            for i in range(len(lst)):
                for j in range(i + 1, len(lst)):
                    if attacks(lst[i], lst[j], h, 2):
                        got.add(frozenset((lst[i], lst[j])))
    assert got == want, 'the diagonal attacks differ from the conflict pairs'
    return True


# ---------- the board as a candidate-element instance ----------

def inst_range(N, allowed, h, mode):
    """Rows and columns are required; any h + 1 adjacent squares of a diagonal hold at most one piece."""
    b = Builder()
    for r in range(N):
        b.e(('R', r))
    for c in range(N):
        b.e(('C', c))
    for r, c in sorted(allowed):
        els = [b.e(('R', r)), b.e(('C', c))]
        # a square on the diagonal d = c - r has the number r - max(0, -d) along the diagonal; windows of length h + 1
        d = c - r
        length = N - abs(d)
        pos = r - max(0, -d)
        for st in range(max(0, pos - h), min(pos, max(0, length - h - 1)) + 1):
            els.append(b.e(('D', d, st), False))
        if mode == 2:
            a = c + r
            length = a + 1 if a < N else 2 * N - 1 - a
            pos = r - max(0, a - (N - 1))
            for st in range(max(0, pos - h), min(pos, max(0, length - h - 1)) + 1):
                els.append(b.e(('A', a, st), False))
        b.opt((r, c), els)
    return b.build()


def count_cells(N, allowed, h, mode):
    """An independent search over rows: one piece in each of the N rows and in each of the N columns,
    without diagonal attacks."""
    by_r = defaultdict(list)
    for r, c in allowed:
        by_r[r].append(c)
    rows = sorted(by_r)
    if len(rows) != N or len({c for _, c in allowed}) != N:
        return 0
    placed = []
    used = set()

    def rec(i):
        if i == len(rows):
            return 1
        r, t = rows[i], 0
        for c in by_r[r]:
            if c in used or any(attacks(q, (r, c), h, mode) for q in placed):
                continue
            placed.append((r, c))
            used.add(c)
            t += rec(i + 1)
            placed.pop()
            used.discard(c)
        return t
    return rec(0)


def cadical_sat(inst):
    from pysat.solvers import Solver
    sv = Solver(name='cadical153', bootstrap_with=F.to_cnf(inst))
    r = sv.solve()
    sv.delete()
    return r


# ---------- checks ----------

def verify():
    rng = random.Random(20261218)
    # A. The strict normal form preserves the number of solutions
    bad = tot = with_pairs = solvable = 0
    for _ in range(2000):
        k = rng.randint(2, 5)
        k, edges, pairs = random_cpm(rng, k, rng.randint(0, 4), rng.random() < 0.7)
        want = cpm_count(k, edges, pairs)
        s, cells, conflicts = normalize_strict(k, edges, pairs)
        check_strict(s, cells, conflicts)
        got = cpm_count(s, cells, conflicts)
        tot += 1
        with_pairs += bool(conflicts)
        solvable += want > 0
        bad += want != got
    print('A. Strict normal form: %d instances (%d with conflict pairs, %d solvable), '
          'discrepancies in the number of solutions: %d' % (tot, with_pairs, solvable, bad))
    assert bad == 0
    # B. Properties of the board and the number of placements, h = 1..4, one and two directions
    for mode in (1, 2):
        for h in (1, 2, 3, 4):
            bad = tot = solv = maxn = multi = 0
            for _ in range(300 if h <= 2 else 150):
                k = rng.randint(2, 4)
                k, edges, pairs = random_cpm(rng, k, rng.randint(1, 3), rng.random() < 0.7)
                want = cpm_count(k, edges, pairs)
                s, cells, conflicts = normalize_strict(k, edges, pairs)
                N, allowed, real, forced = board_range(s, cells, conflicts, h)
                check_board(N, allowed, real, forced, conflicts, h, mode)
                got = count_cells(N, allowed, h, mode)
                tot += 1
                solv += want > 0
                multi += want > 1
                maxn = max(maxn, N)
                bad += want != got
            print('B. directions %d, range %d: %d boards (%d solvable, %d with several solutions), '
                  'largest side %d, discrepancies: %d' % (mode, h, tot, solv, multi, maxn, bad))
            assert bad == 0
    # C. The same board through a general solver (windows "at most one piece on h + 1 adjacent squares of a diagonal")
    bad = tot = 0
    for mode in (1, 2):
        for h in (1, 2, 3):
            for _ in range(40):
                k = rng.randint(2, 4)
                k, edges, pairs = random_cpm(rng, k, rng.randint(1, 3), rng.random() < 0.7)
                want = cpm_count(k, edges, pairs)
                s, cells, conflicts = normalize_strict(k, edges, pairs)
                N, allowed, real, forced = board_range(s, cells, conflicts, h)
                inst = inst_range(N, allowed, h, mode)
                tot += 1
                bad += cadical_sat(inst) != (want > 0)
    print('C. Full board through CaDiCaL: %d boards, discrepancies with the search of the original instance: %d' % (tot, bad))
    assert bad == 0
    # D. From a formula to the board
    bad = tot = sat = 0
    for mode in (1, 2):
        for _ in range(120):
            nv = rng.randint(1, 3)
            clauses = [[rng.choice([-1, 1]) * rng.randint(1, nv) for _ in range(rng.randint(1, 2))]
                       for _ in range(rng.randint(1, 3))]
            want = sat_brute(nv, clauses)
            k, edges, pairs = sat_to_cpm(clauses)
            s, cells, conflicts = normalize_strict(k, edges, pairs)
            h = rng.randint(1, 3)
            N, allowed, real, forced = board_range(s, cells, conflicts, h)
            check_board(N, allowed, real, forced, conflicts, h, mode)
            inst = inst_range(N, allowed, h, mode)
            got = cadical_sat(inst)
            tot += 1
            sat += bool(want)
            bad += bool(want) != bool(got)
    print('D. Formula -> board: %d formulas (%d satisfiable), discrepancies: %d' % (tot, sat, bad))
    assert bad == 0
    print('TOTAL: all checks agree')


def example():
    clauses = [[1], [-1]]
    k, edges, pairs = sat_to_cpm(clauses)
    for h in (1, 2, 3):
        s, cells, conflicts = normalize_strict(k, edges, pairs)
        N, allowed, real, forced = board_range(s, cells, conflicts, h)
        check_board(N, allowed, real, forced, conflicts, h, 2)
        print('formula (x) and (not x), range %d: vertices per share s = %d, board side N = %d, '
              'allowed squares %d, placements (one direction) %d, (two directions) %d'
              % (h, s, N, len(allowed), count_cells(N, allowed, h, 1), count_cells(N, allowed, h, 2)))
    clauses = [[1, 2], [-1]]
    k, edges, pairs = sat_to_cpm(clauses)
    s, cells, conflicts = normalize_strict(k, edges, pairs)
    N, allowed, real, forced = board_range(s, cells, conflicts, 1)
    print('formula (x or y) and (not x), range 1: s = %d, N = %d, placements %d'
          % (s, N, count_cells(N, allowed, 1, 1)))


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'verify':
        verify()
    elif len(sys.argv) > 1 and sys.argv[1] == 'example':
        example()
    else:
        print(__doc__)
