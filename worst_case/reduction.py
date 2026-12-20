"""Reductions to the problem "rooks with one diagonal" and their checks.

The chain: SAT -> perfect matching with conflict pairs (CPM) -> normal form H'
-> board: (T1) blocked squares, (T2) completion of a partial placement.

    python3 reduction.py verify      all checks (several minutes)

Notation: square (r, c); the diagonal of a square is the number c - r; a diagonal holds at most one piece,
every row and every column exactly one.
"""
import os
import random
import sys
from collections import defaultdict

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
import cform as F  # noqa: E402
from cform import Builder  # noqa: E402


# ---------- Sidon sets (all differences distinct) ----------

def sidon_greedy(s):
    a, used, x = [], set(), 0
    while len(a) < s:
        nd = {x - y for y in a}
        if not (nd & used):
            a.append(x)
            used |= nd
        x += 1
    return a


def sidon_erdos_turan(s):
    p = max(s, 3)
    while any(p % q == 0 for q in range(2, int(p ** 0.5) + 1)):
        p += 1
    return [2 * p * i + (i * i) % p for i in range(s)]


def is_sidon(a):
    d = [x - y for x in a for y in a if x != y]
    return len(d) == len(set(d))


# ---------- SAT -> CPM (the construction of Itai, Rodeh, Tanimoto) ----------

def sat_to_cpm(clauses):
    """clauses: lists of nonzero integers (literals). Rows: clauses and extra rows; columns: occurrences of literals.
    A pair: an occurrence of x and an occurrence of not-x in different clauses. -> (k, edges, pairs)."""
    occ = [(j, lit) for j, cl in enumerate(clauses) for lit in cl]
    m, k = len(clauses), len(occ)
    edges = [(j, y) for y, (j, _) in enumerate(occ)]
    edges += [(m + d, y) for d in range(k - m) for y in range(k)]
    pairs = [(a, b) for a in range(k) for b in range(a + 1, k)
             if occ[a][1] == -occ[b][1] and occ[a][0] != occ[b][0]]
    return k, edges, pairs


def sat_brute(nv, clauses):
    return any(all(any((lit > 0) == bool(mask >> (abs(lit) - 1) & 1) for lit in cl) for cl in clauses)
               for mask in range(1 << nv))


# ---------- CPM: independent count by exhaustive search ----------

def cpm_count(k, edges, pairs):
    by_x = defaultdict(list)
    for i, (x, y) in enumerate(edges):
        by_x[x].append(i)
    bad = defaultdict(set)
    for a, b in pairs:
        bad[a].add(b)
        bad[b].add(a)
    chosen, used_y = [], set()

    def rec(x):
        if x == k:
            return 1
        t = 0
        for i in by_x[x]:
            y = edges[i][1]
            if y in used_y or (bad[i] & set(chosen)):
                continue
            chosen.append(i)
            used_y.add(y)
            t += rec(x + 1)
            chosen.pop()
            used_y.discard(y)
        return t
    return rec(0)


# ---------- the normal form H' ----------

def normalize(k, edges, pairs):
    """An edge that lies in p pairs is replaced by the path x - y1 - x1 - y2 - ... - yp - xp - y:
    squares A1=(x,y1), Bq=(xq,yq), A(q+1)=(xq,y(q+1)), the last A(p+1)=(xp,y).  Every perfect
    matching takes either all A or all B.  The q-th pair of the edge moves to the square Aq, whose column
    is new and contains only Aq and Bq.  Pairs of edges with a common vertex are dropped (they forbid nothing).
    -> (number of rows s, squares [(row, column)], conflicts [(square, square)])."""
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
        new = list(range(s, s + p))          # the numbers of both the new rows and the new columns
        s += p
        carrier[i] = []
        row = x
        for q in range(p):
            carrier[i].append(len(cells))
            cells.append((row, new[q]))      # A(q+1)
            cells.append((new[q], new[q]))   # B(q+1): row x(q+1), column y(q+1)
            row = new[q]
        cells.append((row, y))               # the last A
    nxt = defaultdict(int)
    conflicts = []
    for a, b in pairs:
        ca, cb = carrier[a][nxt[a]], carrier[b][nxt[b]]
        nxt[a] += 1
        nxt[b] += 1
        conflicts.append((ca, cb))
    return s, cells, conflicts


# ---------- placement on the board ----------

def layout(k, s, cells, conflicts, sidon=sidon_greedy):
    """Rows are even numbers from a Sidon set; columns are clusters at distance L from each other:
    an original column is one column, a pair of conflicting squares is two columns, shifted so that these two
    squares fall on one diagonal.  -> (rho, gamma, W)."""
    rho = [2 * v for v in sidon(s)]
    rg = max(rho) + 2
    L = 4 * rg
    gamma = {y: L * (1 + y) for y in range(k)}
    for j, (ca, cb) in enumerate(conflicts):
        (ra, ya), (rb, yb) = cells[ca], cells[cb]
        assert ya not in gamma and yb not in gamma
        gamma[ya] = L * (1 + k + j)
        gamma[yb] = gamma[ya] + rho[rb] - rho[ra]
    assert len(gamma) == s and len(set(gamma.values())) == s
    W = max(max(gamma.values()), max(rho)) + 2
    return rho, gamma, W


def check_layout(s, cells, conflicts, rho, gamma, strong):
    """A check of the placement property: two squares on one diagonal <=> they form a conflict pair.
    strong: moreover, no pair (row, column) that is not a square lies on the diagonal of a square."""
    assert is_sidon(rho)
    by = defaultdict(list)
    for i, (r, c) in enumerate(cells):
        by[gamma[c] - rho[r]].append(i)
    groups = sorted(tuple(v) for v in by.values() if len(v) > 1)
    assert groups == sorted(tuple(sorted(p)) for p in conflicts), 'extra or missing coincidences of diagonals'
    if strong:
        cs = set(cells)
        non = {gamma[c] - rho[r] for r in range(s) for c in range(s) if (r, c) not in cs}
        assert not (non & set(by)), 'an empty pair on the diagonal of a square'
        return sorted(non)


def padding(used_r, used_c, zp, W):
    """Filling all other rows and columns with forced squares on new diagonals.
    The bottom part [0, zp) contains all occupied rows and columns.  -> (N, squares)."""
    free_r = [r for r in range(zp) if r not in used_r]
    free_c = [c for c in range(zp) if c not in used_c]
    u = len(free_r)
    assert u == len(free_c)
    m = W + (W & 1)
    N = zp + m + u
    p1 = [(r, N - 1 - i) for i, r in enumerate(free_r)]        # diagonals >= m + 1, decreasing
    p2 = [(N - 1 - i, c) for i, c in enumerate(free_c)]        # diagonals <= -(m + 1), increasing
    p3 = [(zp + j, zp + m - 1 - j) for j in range(m)]          # odd diagonals from -(m-1) to m-1
    return N, p1 + p2 + p3


def board_blocked(k, edges, pairs, sidon=sidon_greedy):
    """T1: an N x N board with allowed squares. -> (N, allowed squares, gadget squares)."""
    s, cells, conflicts = normalize(k, edges, pairs)
    rho, gamma, W = layout(k, s, cells, conflicts, sidon)
    check_layout(s, cells, conflicts, rho, gamma, False)
    gad = [(rho[r], gamma[c]) for r, c in cells]
    N, pad = padding(set(rho), set(gamma.values()), W, W)
    return N, gad + pad, gad, (set(rho), set(gamma.values()))


def board_completion(k, edges, pairs, sidon=sidon_greedy):
    """T2: a partial placement on an N x N board. -> (N, placed pieces, gadget squares)."""
    s, cells, conflicts = normalize(k, edges, pairs)
    rho, gamma, W = layout(k, s, cells, conflicts, sidon)
    non = check_layout(s, cells, conflicts, rho, gamma, True)
    gad = [(rho[r], gamma[c]) for r, c in cells]
    Z = 2 * W
    excl = [(Z + i, Z + i + v) for i, v in enumerate(non)]     # one piece on every diagonal of an empty pair
    zp = Z + len(non) + W + 2
    N, pad = padding(set(rho) | {r for r, _ in excl}, set(gamma.values()) | {c for _, c in excl}, zp, W)
    return N, excl + pad, gad


def check_board_blocked(N, allowed, gad, lines):
    """Every row and column outside the gadget has exactly one allowed square, whose diagonal coincides with no other.
    lines: the rows and columns of the gadget (some may be empty if the original graph has a vertex without edges)."""
    g = set(gad)
    pad = [x for x in allowed if x not in g]
    gr, gc = lines
    assert {r for r, _ in gad} <= gr and {c for _, c in gad} <= gc
    pr, pc = [r for r, _ in pad], [c for _, c in pad]
    assert len(set(pr)) == len(pr) and len(set(pc)) == len(pc)
    assert not (set(pr) & gr) and not (set(pc) & gc)
    assert set(pr) | gr == set(range(N)) and set(pc) | gc == set(range(N))
    pd = [c - r for r, c in pad]
    assert len(set(pd)) == len(pd) and not (set(pd) & {c - r for r, c in gad})


def check_board_completion(N, pre, gad):
    """The pieces do not attack each other; the free squares under the completion rules are exactly the gadget squares."""
    rows, cols, ds = [r for r, _ in pre], [c for _, c in pre], [c - r for r, c in pre]
    assert len(set(rows)) == len(rows) and len(set(cols)) == len(cols) and len(set(ds)) == len(ds)
    assert all(0 <= r < N and 0 <= c < N for r, c in pre)
    fr = sorted(set(range(N)) - set(rows))
    fc = sorted(set(range(N)) - set(cols))
    dset = set(ds)
    free = {(r, c) for r in fr for c in fc if c - r not in dset}
    assert free == set(gad), 'the free squares differ from the gadget squares'


def inst_cells(cells, N=None, rows=None, cols=None):
    """A candidate-element instance: rows and columns are required, the diagonals c - r are not."""
    b = Builder()
    rows = range(N) if N else rows
    cols = range(N) if N else cols
    for r in rows:
        b.e(('R', r))
    for c in cols:
        b.e(('C', c))
    for r, c in cells:
        b.opt((r, c), [b.e(('R', r)), b.e(('C', c)), b.e(('D', c - r), False)])
    return b.build()


def cadical_sat(inst):
    from pysat.solvers import Solver
    s = Solver(name='cadical153', bootstrap_with=F.to_cnf(inst))
    r = s.solve()
    s.delete()
    return r


# ---------- checks ----------

def random_cpm(rng, k, t, planted):
    edges = {(rng.randrange(k), rng.randrange(k)) for _ in range(rng.randint(k, 3 * k))}
    if planted:
        p = list(range(k))
        rng.shuffle(p)
        edges |= set(enumerate(p))
    edges = sorted(edges)
    rng.shuffle(edges)
    pairs = [tuple(rng.sample(range(len(edges)), 2)) for _ in range(t)] if len(edges) > 1 else []
    return k, edges, pairs


def verify():
    rng = random.Random(20261218)
    # A. the level of the gadget: the number of solutions of the original problem = the number of placements on the gadget squares
    n = bad = sat = multi = withpairs = 0
    for it in range(3000):
        k = rng.choice((2, 3, 4, 5, 6))
        k_, edges, pairs = random_cpm(rng, k, rng.choice((0, 1, 2, 3, k, 2 * k, 3 * k)), rng.random() < 0.7)
        sid = sidon_greedy if it % 2 else sidon_erdos_turan
        s, cells, conflicts = normalize(k, edges, pairs)
        rho, gamma, W = layout(k, s, cells, conflicts, sid)
        check_layout(s, cells, conflicts, rho, gamma, True)
        a = cpm_count(k, edges, pairs)
        b = F.run_xc(inst_cells([(rho[r], gamma[c]) for r, c in cells], rows=rho, cols=sorted(gamma.values())))[1]
        n += 1
        bad += a != b
        sat += a > 0
        multi += a > 1
        withpairs += bool(conflicts)
    print('A. gadget: %d instances (%d with conflict pairs), %d with a solution (%d with more than one), '
          'discrepancies in the number of solutions %d' % (n, withpairs, sat, multi, bad))
    total_bad = bad
    # B. whole boards: the properties of the filling (arithmetic) for T1 and T2
    n = 0
    big = 0
    for it in range(300):
        k = rng.choice((2, 3, 4))
        k_, edges, pairs = random_cpm(rng, k, rng.choice((0, 1, 2, 3, 4)), True)
        sid = sidon_greedy if it % 2 else sidon_erdos_turan
        N, allowed, gad, lines = board_blocked(k, edges, pairs, sid)
        check_board_blocked(N, allowed, gad, lines)
        N2, pre, gad2 = board_completion(k, edges, pairs, sid)
        assert gad2 == gad
        check_board_completion(N2, pre, gad)
        n += 1
        big = max(big, N2)
    print('B. boards: %d instances; the properties of the filling (T1) and of the completion (T2) hold in all; '
          'largest board %d x %d' % (n, big, big))
    # C. the whole board with blocked squares, the answer of CaDiCaL against exhaustive search of the original problem
    n = bad = sat = 0
    big = 0
    for it in range(60):
        k = rng.choice((2, 3))
        k_, edges, pairs = random_cpm(rng, k, rng.choice((0, 1, 2, 3)), rng.random() < 0.6)
        N, allowed, gad, lines = board_blocked(k, edges, pairs)
        check_board_blocked(N, allowed, gad, lines)
        a = cpm_count(k, edges, pairs) > 0
        b = cadical_sat(inst_cells(allowed, N))
        n += 1
        bad += a != b
        sat += a
        big = max(big, N)
    print('C. full board (T1): %d instances, %d with a solution, discrepancies in the answer %d; largest board %d x %d'
          % (n, sat, bad, big, big))
    total_bad += bad
    # D. from a formula to the board: satisfiability of the formula = solvability of the gadget
    n = bad = sat = 0
    for it in range(400):
        nv = rng.choice((2, 3))
        clauses = []
        for _ in range(rng.randint(2, 5)):
            vs = rng.sample(range(1, nv + 1), rng.randint(1, min(2, nv)))
            clauses.append([v if rng.random() < 0.5 else -v for v in vs])
        k, edges, pairs = sat_to_cpm(clauses)
        s, cells, conflicts = normalize(k, edges, pairs)
        rho, gamma, W = layout(k, s, cells, conflicts)
        check_layout(s, cells, conflicts, rho, gamma, True)
        a = sat_brute(nv, clauses)
        b = F.run_xc(inst_cells([(rho[r], gamma[c]) for r, c in cells], rows=rho, cols=sorted(gamma.values())), 'first')[0] == 'SAT'
        n += 1
        bad += a != b
        sat += a
    print('D. formula -> gadget: %d formulas, %d satisfiable, discrepancies %d' % (n, sat, bad))
    total_bad += bad
    # E. counting: without conflict pairs the number of placements equals the number of perfect matchings (the permanent)
    n = bad = 0
    for it in range(300):
        k = rng.choice((3, 4, 5, 6))
        k_, edges, _ = random_cpm(rng, k, 0, rng.random() < 0.7)
        N, pre, gad = board_completion(k, edges, [])
        check_board_completion(N, pre, gad)
        a = cpm_count(k, edges, [])
        b = F.run_xc(inst_cells(gad, rows=sorted(set(range(N)) - {r for r, _ in pre}), cols=sorted(set(range(N)) - {c for _, c in pre})))[1]
        n += 1
        bad += a != b
    print('E. counting: %d instances, discrepancies between the number of placements and the number of matchings %d' % (n, bad))
    total_bad += bad
    print('TOTAL:', 'all checks agree' if not total_bad else 'THERE ARE DISCREPANCIES')
    return total_bad


if __name__ == '__main__':
    if sys.argv[1] == 'verify':
        sys.exit(1 if verify() else 0)
