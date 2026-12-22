#!/usr/bin/env python3
"""Independent check of the constructions of Appendices A and B of the paper.

Written from the TEXT of the paper only; no code of the repository is used.
For random small instances of Problem CPM (matching with conflict pairs) it
 1. computes the answer by an exhaustive search over the source instance;
 2. builds the board exactly as the text of the appendix describes;
 3. solves the board with a generic solver that knows nothing about the construction;
 4. compares the two answers.
Usage: indep_reductions.py T4 <instances> [seed] | T2 <instances> [seed] | T3E <instances> [seed]
                           | T3C <instances> [seed] | lemmas
Environment variable INDEP_MUT breaks the construction on purpose, to show what the test can and cannot see:
  M1       Theorem 4 with M = h + 1 instead of h + 2
  PATH1    Theorem 4 with the path of Lemma 2 instead of the path twice as long of Lemma 6
  NOSIDON  Theorem 2: rows 2x instead of a Sidon set
  SQUARE   Theorem 2: rows 2x^2 (a Sidon set only for very small s)
"""
import itertools
import os
import random
import sys
from math import gcd

MUT = os.environ.get('INDEP_MUT', '')   # deliberate breakage of the construction, to show that the test can fail


# ---------------------------------------------------------------- number theory
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def next_prime(n):
    while not is_prime(n):
        n += 1
    return n


# ---------------------------------------------------------------- source problem CPM
def cpm_dfs(nrow, edges, pairs):
    """Is there a perfect matching with at most one edge of each pair? (generic DFS)"""
    adj = {}
    for (x, y) in edges:
        adj.setdefault(x, []).append(y)
    if len(adj) < nrow:
        return False
    partner = {}
    for (a, b) in pairs:
        partner.setdefault(a, []).append(b)
        partner.setdefault(b, []).append(a)
    chosen = set()
    usedy = set()
    order = sorted(adj, key=lambda x: len(adj[x]))

    def rec(i):
        if i == len(order):
            return True
        x = order[i]
        for y in adj[x]:
            if y in usedy:
                continue
            e = (x, y)
            if any(f in chosen for f in partner.get(e, [])):
                continue
            chosen.add(e)
            usedy.add(y)
            if rec(i + 1):
                return True
            chosen.discard(e)
            usedy.discard(y)
        return False

    return rec(0)


def random_cpm(k, rng, max_pairs=5):
    while True:
        p_edge = rng.choice([0.5, 0.65, 0.8])
        edges = [(x, y) for x in range(k) for y in range(k) if rng.random() < p_edge]
        if len(edges) >= 3:
            break
    pairs = set()
    for _ in range(rng.randint(0, max_pairs)):
        a, b = rng.sample(edges, 2)
        pairs.add(tuple(sorted((a, b))))
    return k, edges, sorted(pairs)


# ---------------------------------------------------------------- Lemma 2 / Lemma 6
def normal_form(k, edges, pairs, factor):
    """factor 1: Lemma 2 (path A1,B1,...,A_{p+1}, q-th pair moved to A_q);
    factor 2: Lemma 6 (path twice as long, q-th pair moved to A_{2q}).
    Rows and columns of the new graph are 0..s-1."""
    pr = [(a, b) for (a, b) in pairs if a[0] != b[0] and a[1] != b[1]]  # pairs sharing a vertex forbid nothing
    plist = {}
    for idx, (a, b) in enumerate(pr):
        plist.setdefault(a, []).append(idx)
        plist.setdefault(b, []).append(idx)
    nrow = ncol = k
    new_edges = []
    carrier = {}
    for e in edges:
        lst = plist.get(e, [])
        p = len(lst)
        if p == 0:
            new_edges.append(e)
            continue
        x, y = e
        L = factor * p
        xs = [x] + list(range(nrow, nrow + L))
        nrow += L
        ys = [None] + list(range(ncol, ncol + L))
        ncol += L
        A = {i: (xs[i - 1], ys[i]) for i in range(1, L + 1)}
        A[L + 1] = (xs[L], y)
        B = {i: (xs[i], ys[i]) for i in range(1, L + 1)}
        new_edges += list(A.values()) + list(B.values())
        for q, idx in enumerate(lst, start=1):
            carrier[(idx, e)] = A[q] if factor == 1 else A[2 * q]
    pairs2 = [(carrier[(idx, a)], carrier[(idx, b)]) for idx, (a, b) in enumerate(pr)]
    assert nrow == ncol == k + 2 * factor * len(pr), (nrow, ncol, k, factor, len(pr))
    return nrow, new_edges, pairs2


# ---------------------------------------------------------------- Theorem 4 (range h, Lemmas 6-8)
def board_t4(k, edges, pairs, h):
    s, E2, P2 = normal_form(k, edges, pairs, 1 if MUT == 'PATH1' else 2)
    M = h + 2 - (1 if MUT == 'M1' else 0)
    m = len(P2)
    rho, gam = {}, {}
    for j, (A, A2) in enumerate(P2):
        rho[A[0]] = M * j
        rho[A2[0]] = M * j + 1
        gam[A[1]] = M * j
        gam[A2[1]] = M * j + 1
    t = 0
    for x in range(s):
        if x not in rho:
            rho[x] = M * (m + t)
            t += 1
    t = 0
    for y in range(s):
        if y not in gam:
            gam[y] = M * (m + t)
            t += 1
    assert len(set(rho.values())) == s and len(set(gam.values())) == s
    W = M * (s - m) + h + 1
    while True:
        g = W - s
        if gcd(g, h + 1) == 1 and g >= (h + 1) ** 2 + h + 1:
            break
        W += 1
    used_r, used_c = set(rho.values()), set(gam.values())
    ur = [r for r in range(W) if r not in used_r]
    uc = [c for c in range(W) if c not in used_c]
    assert len(ur) == g and len(uc) == g
    tau = [((h + 1) * i) % g for i in range(g)]
    allowed = {}
    for (x, y) in E2:
        allowed.setdefault(rho[x], []).append(gam[y])
    for i in range(g):
        allowed.setdefault(ur[i], []).append(W + tau[i])
        allowed.setdefault(W + tau[i], []).append(uc[i])
    return W + g, allowed, dict(s=s, m=m, W=W, g=g)


def solve_blocked_range(N, allowed, h, two_sided):
    """Generic: one piece in each row and column, allowed squares only, no attack at range h."""
    if len(allowed) < N:
        return False
    occ, usedc = set(), set()

    def attacked(r, c):
        for t in range(1, h + 1):
            if (r + t, c + t) in occ or (r - t, c - t) in occ:
                return True
            if two_sided and ((r + t, c - t) in occ or (r - t, c + t) in occ):
                return True
        return False

    forced = [r for r in allowed if len(allowed[r]) == 1]
    rest = sorted((r for r in allowed if len(allowed[r]) > 1), key=lambda r: len(allowed[r]))
    for r in forced:
        c = allowed[r][0]
        if c in usedc or attacked(r, c):
            return False
        occ.add((r, c))
        usedc.add(c)

    def rec(i):
        if i == len(rest):
            return True
        r = rest[i]
        for c in allowed[r]:
            if c in usedc or attacked(r, c):
                continue
            occ.add((r, c))
            usedc.add(c)
            if rec(i + 1):
                return True
            occ.discard((r, c))
            usedc.discard(c)
        return False

    return rec(0)


# ---------------------------------------------------------------- Lemmas 3-5 (semi-queen, whole diagonal)
def sidon_a(p):
    return [2 * p * i + (i * i) % p for i in range(p)]


def layout_t2(k, edges, pairs):
    s, E2, P2 = normal_form(k, edges, pairs, 1)
    p = next_prime(max(s, 3))
    assert p < 2 * s + 3
    a = sidon_a(p)
    rho = {x: 2 * a[x] for x in range(s)}
    if MUT == 'NOSIDON':
        rho = {x: 2 * x for x in range(s)}
    if MUT == 'SQUARE':
        rho = {x: 2 * x * x for x in range(s)}
    R = 8 * p * p
    assert max(rho.values()) < R
    L = 4 * R
    pair_cols = set()
    for (A, A2) in P2:
        assert A[0] != A2[0]  # Lemma 2 (c)
        pair_cols.add(A[1])
        pair_cols.add(A2[1])
    clusters = [('col', y) for y in range(s) if y not in pair_cols]
    clusters += [('pair', A, A2) for (A, A2) in P2]
    gam = {}
    for j, cl in enumerate(clusters, start=1):
        g = j * L
        if cl[0] == 'col':
            gam[cl[1]] = g
        else:
            _, A, A2 = cl
            gam[A[1]] = g
            gam[A2[1]] = g + rho[A2[0]] - rho[A[0]]
    assert len(set(gam.values())) == s
    top = max(max(rho.values()), max(gam.values()),
              max(abs(gam[y] - rho[x]) for x in range(s) for y in range(s)))
    W = top + 1
    if W % 2:
        W += 1
    return s, E2, P2, rho, gam, W


def check_lemma4(s, E2, P2, rho, gam, W):
    edge_set = set(E2)
    pair_set = set()
    for (A, A2) in P2:
        pair_set.add(frozenset((A, A2)))
    assert all(v % 2 == 0 and 0 <= v < W for v in list(rho.values()) + list(gam.values()))
    assert len(set(rho.values())) == s and len(set(gam.values())) == s
    diag_of_edge = {}
    for (x, y) in E2:
        diag_of_edge.setdefault(gam[y] - rho[x], []).append((x, y))
    # (1) two different edges on one diagonal  <=>  they form a pair
    for d, lst in diag_of_edge.items():
        for e1, e2 in itertools.combinations(lst, 2):
            assert frozenset((e1, e2)) in pair_set, ('edges share a diagonal but are not a pair', e1, e2)
    for pr in pair_set:
        e1, e2 = tuple(pr)
        assert gam[e1[1]] - rho[e1[0]] == gam[e2[1]] - rho[e2[0]], 'pair is not on one diagonal'
    # (2) a non-edge is on no diagonal of an edge
    for x in range(s):
        for y in range(s):
            if (x, y) not in edge_set:
                assert gam[y] - rho[x] not in diag_of_edge, ('non-edge on a diagonal of an edge', x, y)


def filling(Z, Ur, Uc, m):
    """Lemma 5; returns (N, list of squares F1+F2+F3)."""
    assert m % 2 == 0 and Z >= 1 and len(Ur) == len(Uc)
    u = Z - len(Ur)
    N = Z + m + u
    rows_out = [r for r in range(Z) if r not in Ur]
    cols_out = [c for c in range(Z) if c not in Uc]
    F1 = [(rows_out[i - 1], N - i) for i in range(1, u + 1)]
    F2 = [(N - i, cols_out[i - 1]) for i in range(1, u + 1)]
    F3 = [(Z + j, Z + m - 1 - j) for j in range(m)]
    sq = F1 + F2 + F3
    # claims of Lemma 5
    rows = [r for r, c in sq]
    cols = [c for r, c in sq]
    assert len(set(rows)) == len(rows) == N - len(Ur)
    assert len(set(cols)) == len(cols)
    assert not (set(rows) & set(Ur)) and not (set(cols) & set(Uc))
    diags = [c - r for r, c in sq]
    assert len(set(diags)) == len(diags)
    assert all(c - r >= m + 1 for r, c in F1) and all(c - r <= -(m + 1) for r, c in F2)
    assert sorted(c - r for r, c in F3) == list(range(-(m - 1), m, 2))
    return N, sq


def board_t2(k, edges, pairs):
    s, E2, P2, rho, gam, W = layout_t2(k, edges, pairs)
    check_lemma4(s, E2, P2, rho, gam, W)
    Ur = set(rho.values())
    Uc = set(gam.values())
    N, fill = filling(W, Ur, Uc, W)
    allowed = {}
    for (x, y) in E2:
        allowed.setdefault(rho[x], []).append(gam[y])
    for (r, c) in fill:
        allowed.setdefault(r, []).append(c)
    return N, allowed, dict(s=s, W=W)


def solve_blocked_semi(N, allowed):
    """Generic: one semi-queen in each row and column on allowed squares, all diagonals c-r distinct."""
    if len(allowed) < N:
        return False
    usedc, usedd = set(), set()
    forced = [r for r in allowed if len(allowed[r]) == 1]
    rest = sorted((r for r in allowed if len(allowed[r]) > 1), key=lambda r: len(allowed[r]))
    for r in forced:
        c = allowed[r][0]
        if c in usedc or (c - r) in usedd:
            return False
        usedc.add(c)
        usedd.add(c - r)

    def rec(i):
        if i == len(rest):
            return True
        r = rest[i]
        for c in allowed[r]:
            if c in usedc or (c - r) in usedd:
                continue
            usedc.add(c)
            usedd.add(c - r)
            if rec(i + 1):
                return True
            usedc.discard(c)
            usedd.discard(c - r)
        return False

    return rec(0)


def solve_E(W, R, C, D):
    """Problem E (generic): one piece in each row of R and each column of C, none on a diagonal from D,
    all diagonals distinct."""
    R = sorted(R)
    usedc, usedd = set(), set()
    Dset = set(D)

    def rec(i):
        if i == len(R):
            return True
        r = R[i]
        for c in C:
            d = c - r
            if c in usedc or d in Dset or d in usedd:
                continue
            usedc.add(c)
            usedd.add(d)
            if rec(i + 1):
                return True
            usedc.discard(c)
            usedd.discard(d)
        return False

    return rec(0)


def instance_t3_c(k, edges, pairs):
    """Problem C of Theorem 3: returns (N, P) with P the pre-placed pieces."""
    s, E2, P2, rho, gam, W = layout_t2(k, edges, pairs)
    edge_set = set(E2)
    D = sorted({gam[y] - rho[x] for x in range(s) for y in range(s) if (x, y) not in edge_set})
    q = len(D)
    exc = [(2 * W + i, 2 * W + i + D[i - 1]) for i in range(1, q + 1)]
    Z = 3 * W + q + 2
    Ur = set(rho.values()) | {r for r, c in exc}
    Uc = set(gam.values()) | {c for r, c in exc}
    assert len(Ur) == s + q and len(Uc) == s + q
    assert all(0 <= r < Z for r in Ur) and all(0 <= c < Z for c in Uc)
    N, fill = filling(Z, Ur, Uc, W)
    return N, exc + fill, dict(s=s, W=W, q=q)


def solve_completion_semi(N, P):
    rows, cols, diags = set(), set(), set()
    for (r, c) in P:
        if r in rows or c in cols or (c - r) in diags:
            raise AssertionError('the set P is not admissible')
        rows.add(r)
        cols.add(c)
        diags.add(c - r)
    fr = [r for r in range(N) if r not in rows]
    fc = [c for c in range(N) if c not in cols]
    assert len(fr) == len(fc)
    opts = {r: [c for c in fc if (c - r) not in diags] for r in fr}
    order = sorted(fr, key=lambda r: len(opts[r]))
    usedc, usedd = set(), set()

    def rec(i):
        if i == len(order):
            return True
        r = order[i]
        for c in opts[r]:
            if c in usedc or (c - r) in usedd:
                continue
            usedc.add(c)
            usedd.add(c - r)
            if rec(i + 1):
                return True
            usedc.discard(c)
            usedd.discard(c - r)
        return False

    return rec(0), len(fr)


# ---------------------------------------------------------------- drivers
def run_t4(count, seed):
    rng = random.Random(seed)
    stats = {}
    bad = 0
    for it in range(count):
        k = rng.choice([2, 3, 3, 4])
        k, edges, pairs = random_cpm(k, rng)
        truth = cpm_dfs_brute(k, edges, pairs)
        for h in (1, 2, 3):
            s, E2, P2 = normal_form(k, edges, pairs, 2)
            assert cpm_dfs(s, E2, P2) == truth, 'Lemma 6 does not preserve the answer'
            N, allowed, info = board_t4(k, edges, pairs, h)
            for two in (False, True):
                ans = solve_blocked_range(N, allowed, h, two)
                key = (h, two, truth)
                stats[key] = stats.get(key, 0) + 1
                if ans != truth:
                    bad += 1
                    print('DISCREPANCY T4', dict(k=k, edges=edges, pairs=pairs, h=h, two=two, truth=truth, ans=ans))
    return bad, stats


def cpm_dfs_brute(k, edges, pairs):
    E = set(edges)
    for perm in itertools.permutations(range(k)):
        M = [(x, perm[x]) for x in range(k)]
        if any(m not in E for m in M):
            continue
        Ms = set(M)
        if all(not (a in Ms and b in Ms) for a, b in pairs):
            return True
    return False


def run_t2(count, seed, mode):
    rng = random.Random(seed)
    stats = {}
    bad = 0
    biggest = 0
    for it in range(count):
        k = rng.choice([2, 3])
        k, edges, pairs = random_cpm(k, rng, max_pairs=3)
        truth = cpm_dfs_brute(k, edges, pairs)
        s, E2, P2 = normal_form(k, edges, pairs, 1)
        assert cpm_dfs(s, E2, P2) == truth, 'Lemma 2 does not preserve the answer'
        if mode == 'T2':
            N, allowed, info = board_t2(k, edges, pairs)
            ans = solve_blocked_semi(N, allowed)
        elif mode == 'T3E':
            s, E2, P2, rho, gam, W = layout_t2(k, edges, pairs)
            check_lemma4(s, E2, P2, rho, gam, W)
            es = set(E2)
            D = {gam[y] - rho[x] for x in range(s) for y in range(s) if (x, y) not in es}
            ans = solve_E(W, rho.values(), list(gam.values()), D)
            N = W
        else:
            N, P, info = instance_t3_c(k, edges, pairs)
            ans, nfree = solve_completion_semi(N, P)
            assert nfree == info['s']
        biggest = max(biggest, N)
        stats[truth] = stats.get(truth, 0) + 1
        if ans != truth:
            bad += 1
            print('DISCREPANCY', mode, dict(k=k, edges=edges, pairs=pairs, truth=truth, ans=ans))
    return bad, stats, biggest


def lemmas():
    # Lemma 3: Sidon property of a_i = 2pi + (i^2 mod p), differences
    for p in [q for q in range(3, 60) if is_prime(q)]:
        a = sidon_a(p)
        diffs = [a[i] - a[j] for i in range(p) for j in range(p) if i != j]
        assert len(diffs) == len(set(diffs)), ('not Sidon', p)
    print('Lemma 3: Sidon property verified for all primes 3 <= p < 60')
    # Lemma 5 for random parameters
    rng = random.Random(5)
    for _ in range(300):
        Z = rng.randint(1, 30)
        size = rng.randint(0, Z)
        Ur = set(rng.sample(range(Z), size))
        Uc = set(rng.sample(range(Z), size))
        m = 2 * rng.randint(0, 8)
        filling(Z, Ur, Uc, m)
    print('Lemma 5: all claims verified on 300 random parameter sets')


if __name__ == '__main__':
    what = sys.argv[1]
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    if what == 'lemmas':
        lemmas()
    elif what == 'T4':
        bad, stats = run_t4(count, seed)
        print('T4:', count, 'CPM instances x h in {1,2,3} x {one-sided, two-sided}; discrepancies:', bad)
        print('   (h, two-sided, answer) -> number of boards:', dict(sorted(stats.items())))
    else:
        bad, stats, biggest = run_t2(count, seed, what)
        print(what + ':', count, 'CPM instances; discrepancies:', bad, '; answers (True/False):', stats,
              '; largest board side:', biggest)
