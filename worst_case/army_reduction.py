"""The reduction from 3-SAT to the problem of an army of rooks and bishops with blocked squares (Theorem 5).

The army problem: given an n×n board, a set of allowed squares and numbers r, b. Can r rooks and b bishops
be placed on the allowed squares so that no piece attacks another?

The construction (v variables, m clauses, K the number of occurrences of literals; B = 4v):
  variable i:  squares T_i = (2i, i) and F_i = (2i + 1, i); a rook on T_i means x_i = true;
  literal:     row 2i for the literal "not x_i" (T_i stands in it), row 2i + 1 for the literal x_i (F_i stands in it);
  clause j:    squares (ρ, ρ + B(j + 1)) for the rows ρ of its literals; they lie on one diagonal;
  ballast:     for every column κ with a clause square, the squares (H + wG, κ), w = 0, 1, 2, H = G = B(m + 2);
  r = v rooks and b = m + 3K bishops must be placed; the board side is 3B(m + 2) + 1.

  python3 army_reduction.py verify     # all checks (log in army_verify.log)
  python3 army_reduction.py verify PATH # the same, with the log in another file (as armies/recompute.py does)
  python3 army_reduction.py example    # the example for the formula (x) ∧ (¬x)
"""
import itertools
import os
import random
import sys
from collections import defaultdict

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
import army as A  # noqa: E402


def lit_row(lit):
    """The row of a literal: it is attacked by the rook of the value of the variable that makes the literal false."""
    i = abs(lit) - 1
    return 2 * i + 1 if lit > 0 else 2 * i


def build(v, clauses, W=3):
    """A formula: v variables, clauses are lists of nonzero numbers ±(variable number), 1..3 different
    variables per clause. -> an instance of the army problem."""
    m = len(clauses)
    B = 4 * v
    H = G = B * (m + 2)
    var = {i: ((2 * i, i), (2 * i + 1, i)) for i in range(v)}        # (T_i, F_i)
    csq, ballast = [], []
    for j, cl in enumerate(clauses):
        assert 1 <= len(cl) <= 3 and len(set(abs(x) for x in cl)) == len(cl)
        d = B * (j + 1)
        sq = [(lit_row(x), lit_row(x) + d) for x in cl]
        csq.append(sq)
        for (_, kappa) in sq:
            ballast += [(H + w * G, kappa) for w in range(W)]
    K = sum(len(s) for s in csq)
    cells = [q for i in range(v) for q in var[i]] + [q for s in csq for q in s] + ballast
    n = H + 2 * G + 1
    return dict(n=n, cells=cells, r=v, b=m + W * K, var=var, csq=csq, ballast=ballast, v=v,
                clauses=clauses, W=W, K=K)


def check_geometry(inst, one_dir=False):
    """Properties of the construction that the proof relies on (Lemma 9), by direct enumeration."""
    n, cells = inst['n'], inst['cells']
    assert len(set(cells)) == len(cells) and all(0 <= r < n and 0 <= c < n for r, c in cells)
    varsq = set(q for t in inst['var'].values() for q in t)
    clause_of = {q: j for j, s in enumerate(inst['csq']) for q in s}
    bal = set(inst['ballast'])
    rows, cols = defaultdict(list), defaultdict(list)
    for q in cells:
        rows[q[0]].append(q)
        cols[q[1]].append(q)
    # the columns of the variables: only T_i and F_i
    for i, (t, f) in inst['var'].items():
        assert sorted(cols[i]) == sorted([t, f])
        assert [q for q in rows[t[0]] if q in varsq] == [t] and [q for q in rows[f[0]] if q in varsq] == [f]
    # a clause square lies in the row of its literal; its column holds only it and W ballast squares
    for j, s in enumerate(inst['csq']):
        for x, q in zip(inst['clauses'][j], s):
            assert q[0] == lit_row(x)
            assert sum(1 for z in cols[q[1]] if z in clause_of) == 1
            assert sum(1 for z in cols[q[1]] if z in bal) == inst['W'] and len(cols[q[1]]) == 1 + inst['W']
    # the ballast rows hold only ballast
    for q in bal:
        assert all(z in bal for z in rows[q[0]])
    # diagonals: bishops attack each other only inside one clause; the bishop squares do not see the variable squares

    def diag(a, b):
        return a[1] - a[0] == b[1] - b[0] or (not one_dir and a[0] + a[1] == b[0] + b[1])

    bsq = list(clause_of) + list(bal)
    for a, b in itertools.combinations(bsq, 2):
        same = a in clause_of and b in clause_of and clause_of[a] == clause_of[b]
        assert diag(a, b) == same, (a, b)
    for a in bsq:
        for q in varsq:
            assert not diag(a, q), (a, q)
    return True


def army_from_assignment(inst, val):
    """An army from a satisfying assignment (the direction "the formula is satisfiable => an army exists")."""
    rooks = [inst['var'][i][0 if val[i] else 1] for i in range(inst['v'])]
    bishops = list(inst['ballast'])
    for cl, s in zip(inst['clauses'], inst['csq']):
        k = next(k for k, x in enumerate(cl) if (x > 0) == val[abs(x) - 1])
        bishops.append(s[k])
    return rooks, bishops


def assignment_from_army(inst, rooks):
    """An assignment from an army (the direction "an army exists => the formula is satisfiable")."""
    rs = set(rooks)
    val = []
    for i in range(inst['v']):
        t, f = inst['var'][i]
        assert (t in rs) != (f in rs), 'the column of a variable must hold exactly one rook'
        val.append(t in rs)
    return val


def satisfies(clauses, val):
    return all(any((x > 0) == val[abs(x) - 1] for x in cl) for cl in clauses)


def satisfiable(v, clauses):
    return any(satisfies(clauses, val) for val in itertools.product([False, True], repeat=v))


def random_formula(rng, vmax=4, mmax=9):
    v = rng.randint(1, vmax)
    m = rng.randint(1, mmax)
    cls = []
    for _ in range(m):
        k = rng.randint(1, min(3, v))
        cls.append([x if rng.random() < 0.5 else -x for x in rng.sample(range(1, v + 1), k)])
    return v, cls


def verify(out):
    def say(*a):
        line = ' '.join(str(x) for x in a)
        print(line, flush=True)
        out.write(line + '\n')

    rng = random.Random(20261219)
    say('Check of the reduction 3-SAT -> army of rooks and bishops (Theorem 5), 19 Dec 2026')

    # 1. the solver against an independent search
    bad = tot = 0
    for _ in range(3000):
        n = rng.choice([3, 4, 5])
        p = rng.choice([0.3, 0.5, 0.7, 1.0])
        cells = [(i, j) for i in range(n) for j in range(n) if rng.random() < p]
        r, b, od = rng.randint(0, n), rng.randint(0, n + 1), rng.random() < 0.3
        tot += 1
        bad += bool(A.solve(cells, r, b, od)[0]) != A.brute(cells, r, b, od)
    say(f'1. The solver (SAT) against an independent search on random boards 3×3…5×5: {tot} instances, discrepancies {bad}')
    assert bad == 0

    # 2. the reduction: bishops of two directions and semi-bishops
    for od, name in ((False, 'bishops'), (True, 'semi-bishops (one diagonal direction)')):
        nsat = nuns = bad = 0
        sizes = []
        for _ in range(1500):
            v, cls = random_formula(rng)
            inst = build(v, cls)
            check_geometry(inst, od)
            want = satisfiable(v, cls)
            got, army, _ = A.solve(inst['cells'], inst['r'], inst['b'], od)
            if bool(got) != want:
                bad += 1
            if got:
                val = assignment_from_army(inst, army[0])
                assert satisfies(cls, val), 'the army gave a non-satisfying assignment'
            if want:
                val = next(x for x in itertools.product([False, True], repeat=v) if satisfies(cls, x))
                rooks, bishops = army_from_assignment(inst, val)
                assert len(rooks) == inst['r'] and len(bishops) == inst['b'] and A.is_army(rooks, bishops, od)
                assert set(rooks) | set(bishops) <= set(inst['cells'])
            nsat += want
            nuns += not want
            sizes.append((inst['n'], len(inst['cells'])))
        say(f'2. Reduction, {name}: 1500 random formulas (up to 4 variables and 9 clauses): {nsat} satisfiable, '
            f'{nuns} unsatisfiable, discrepancies {bad}; board side up to {max(s[0] for s in sizes)}, '
            f'allowed squares up to {max(s[1] for s in sizes)}')
        assert bad == 0

    # 3. without ballast and with less ballast
    for W in (0, 1, 2):
        fp = nuns = fn = 0
        for _ in range(1500):
            v, cls = random_formula(rng)
            inst = build(v, cls, W)
            want = satisfiable(v, cls)
            got = bool(A.solve(inst['cells'], inst['r'], inst['b'])[0])
            nuns += not want
            fp += got and not want
            fn += want and not got
        say(f'3. Ballast W = {W}: {nuns} unsatisfiable formulas, of which with an army (a false "yes") {fp}; '
            f'satisfiable without an army {fn}')
        assert fn == 0

    # 4. Proposition 4: the algorithm for a small number of pieces of one kind
    bad = tot = 0
    for _ in range(1500):
        n = rng.choice([4, 5, 6])
        p = rng.choice([0.3, 0.5, 0.8])
        cells = [(i, j) for i in range(n) for j in range(n) if rng.random() < p]
        if rng.random() < 0.5:
            r, b = rng.randint(0, n), rng.randint(0, 2)
        else:
            r, b = rng.randint(0, 2), rng.randint(0, n + 2)
        od = rng.random() < 0.3
        tot += 1
        bad += A.few_pieces(cells, r, b, od) != bool(A.solve(cells, r, b, od)[0])
    say(f'4. The algorithm of Proposition 4 (at most two pieces of one kind) against the solver: {tot} instances, discrepancies {bad}')
    assert bad == 0

    # 5. example
    inst = build(1, [[1], [-1]])
    check_geometry(inst)
    say(f'5. Example (x) ∧ (¬x): board {inst["n"]}×{inst["n"]}, allowed squares {len(inst["cells"])}, '
        f'rooks {inst["r"]}, bishops {inst["b"]}; army exists: {bool(A.solve(inst["cells"], inst["r"], inst["b"])[0])}')
    inst0 = build(1, [[1], [-1]], 0)
    got, army, _ = A.solve(inst0['cells'], inst0['r'], inst0['b'])
    say(f'   without ballast: rooks {inst0["r"]}, bishops {inst0["b"]}; army exists: {bool(got)}; rooks {army[0]}, bishops {army[1]}')
    say('All checks passed.')


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'verify'
    here = os.path.dirname(os.path.abspath(__file__))
    if mode == 'verify':
        log = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, 'army_verify.log')
        with open(log, 'w', encoding='utf-8') as f:
            verify(f)
    elif mode == 'example':
        inst = build(1, [[1], [-1]])
        print('board', inst['n'], 'rooks', inst['r'], 'bishops', inst['b'])
        print('squares of the variable:', inst['var'][0])
        print('squares of the clauses:', inst['csq'])
        print('ballast:', inst['ballast'])
