"""The candidate-element form: candidates are sets of elements of variable length.

An instance: elements 0..np-1 are required, np..np+ns-1 optional; every candidate is a set of
elements of arbitrary length that contains at least one required element.
A solution: a set of pairwise disjoint candidates that contains every required element.

Here: the instance builder, a call of the solver xc (C), an independent counter in Python, the translation
to CNF and to rows of fixed length, and the dead-end checks:
local (L1), counting (LP), parity (GF(2)) and residues modulo p.
"""
import os
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
XC = os.path.join(HERE, 'xc')


class Builder:
    def __init__(self):
        self.idx = {}
        self.isprim = []
        self.opts = []
        self.labels = []

    def e(self, key, primary=True):
        i = self.idx.get(key)
        if i is None:
            i = len(self.isprim)
            self.idx[key] = i
            self.isprim.append(primary)
        else:
            assert self.isprim[i] == primary, key
        return i

    def opt(self, label, elems):
        elems = list(elems)
        assert len(elems) == len(set(elems)), ('repeated element', label)
        self.opts.append(elems)
        self.labels.append(label)

    def build(self):
        prim = [i for i, p in enumerate(self.isprim) if p]
        sec = [i for i, p in enumerate(self.isprim) if not p]
        new = {}
        for j, i in enumerate(prim + sec):
            new[i] = j
        npr = len(prim)
        opts = [sorted(new[x] for x in o) for o in self.opts]
        for o, lab in zip(opts, self.labels):
            assert o and o[0] < npr, ('candidate without a required element', lab)
        return Inst(npr, len(sec), opts, list(self.labels))


class Inst:
    def __init__(self, npr, nsec, opts, labels=None):
        self.np, self.ns, self.opts, self.labels = npr, nsec, opts, labels

    @property
    def m(self):
        return len(self.opts)

    def sizes(self):
        s = [len(o) for o in self.opts]
        return (min(s), max(s)) if s else (0, 0)

    def dump(self):
        out = ['%d %d %d' % (self.np, self.ns, self.m)]
        for o in self.opts:
            out.append(' '.join(map(str, [len(o)] + o)))
        return '\n'.join(out) + '\n'

    def occ(self):
        occ = [[] for _ in range(self.np + self.ns)]
        for i, o in enumerate(self.opts):
            for x in o:
                occ[x].append(i)
        return occ


def _ensure_xc():
    """Builds the solver xc from xc.c on the first call, if it is not built yet (gcc is needed)."""
    if not os.path.exists(XC):
        subprocess.run(['gcc', '-O3', '-o', XC, os.path.join(HERE, 'xc.c')], check=True)


def run_xc(inst, mode='count', node_limit=0, tlimit=0):
    """-> (status, solutions, nodes, seconds); the solver in C (xc.c)."""
    _ensure_xc()
    with tempfile.NamedTemporaryFile('w', suffix='.xc', delete=False) as f:
        f.write(inst.dump())
        name = f.name
    try:
        with open(name) as fin:
            out = subprocess.run([XC, mode, str(node_limit), str(tlimit)], stdin=fin,
                                 capture_output=True, text=True, check=True).stdout.split()
    finally:
        os.unlink(name)
    return out[0], int(out[1]), int(out[2]), float(out[3])


def count_py(inst):
    """A counter of solutions independent of xc.c (bit masks, for small instances)."""
    occ = inst.occ()
    emask = [0] * (inst.np + inst.ns)
    for e, lst in enumerate(occ):
        for i in lst:
            emask[e] |= 1 << i
    conflict = []
    pmask = []
    for o in inst.opts:
        c = 0
        p = 0
        for x in o:
            c |= emask[x]
            if x < inst.np:
                p |= 1 << x
        conflict.append(c)
        pmask.append(p)
    full = (1 << inst.np) - 1

    def rec(alive, covered):
        if covered == full:
            return 1
        best = None
        bc = None
        rest = full & ~covered
        e = 0
        while rest:
            if rest & 1:
                cand = alive & emask[e]
                k = bin(cand).count('1')
                if best is None or k < best:
                    best, bc = k, cand
                    if k == 0:
                        return 0
            rest >>= 1
            e += 1
        total = 0
        cand = bc
        while cand:
            low = cand & -cand
            i = low.bit_length() - 1
            total += rec(alive & ~conflict[i], covered | pmask[i])
            cand ^= low
        return total

    return rec((1 << inst.m) - 1, 0)


def brute_subsets(inst):
    """The number of solutions by direct enumeration of all subsets of candidates (m <= 20)."""
    assert inst.m <= 20
    need = set(range(inst.np))
    cnt = 0
    for mask in range(1 << inst.m):
        seen = set()
        ok = True
        for i in range(inst.m):
            if mask >> i & 1:
                for x in inst.opts[i]:
                    if x in seen:
                        ok = False
                        break
                    seen.add(x)
                if not ok:
                    break
        if ok and need <= seen:
            cnt += 1
    return cnt


def to_cnf(inst):
    """One variable per candidate; a required element: "exactly one", an optional element: "at most one"."""
    cl = []
    for e, lst in enumerate(inst.occ()):
        v = [i + 1 for i in lst]
        if e < inst.np:
            cl.append(v[:])
        for a in range(len(v)):
            for b in range(a + 1, len(v)):
                cl.append([-v[a], -v[b]])
    return cl


def to_rows(inst):
    """Rows of fixed length d.

    The elements are distributed over columns so that no candidate has two elements of one
    column (greedy colouring); empty cells are filled with unique values ('pad', ...).
    Returns (rows, required): rows[i][j] is a value, required is the set of pairs (column, value)
    that must occur in the choice.  A choice is admissible if the values in every column are distinct.
    """
    n = inst.np + inst.ns
    adj = [set() for _ in range(n)]
    for o in inst.opts:
        for a in o:
            for b in o:
                if a != b:
                    adj[a].add(b)
    col = [-1] * n
    for e in sorted(range(n), key=lambda x: -len(adj[x])):
        used = {col[b] for b in adj[e] if col[b] >= 0}
        c = 0
        while c in used:
            c += 1
        col[e] = c
    d = max(col) + 1 if n else 0
    rows = []
    for i, o in enumerate(inst.opts):
        row = [('pad', i, j) for j in range(d)]
        for x in o:
            row[col[x]] = ('el', x)
        rows.append(tuple(row))
    required = {(col[e], ('el', e)) for e in range(inst.np)}
    return rows, required, d


def brute_rows(rows, required, d):
    m = len(rows)
    assert m <= 20
    cnt = 0
    for mask in range(1 << m):
        seen = set()
        ok = True
        for i in range(m):
            if mask >> i & 1:
                for j in range(d):
                    key = (j, rows[i][j])
                    if key in seen:
                        ok = False
                        break
                    seen.add(key)
                if not ok:
                    break
        if ok and required <= seen:
            cnt += 1
    return cnt


# ---------------------------------------------------------------- dead-end checks

def l1(inst):
    """The local check L1 up to a fixed point: an element without candidates is a dead end,
    an element with one candidate makes that candidate forced.  -> ('dead'|'open'|'solved', chosen, remaining)."""
    occ = inst.occ()
    alive = [True] * inst.m
    covered = [False] * (inst.np + inst.ns)
    deg = [len(l) for l in occ]
    chosen = 0
    queue = list(range(inst.np))
    while queue:
        e = queue.pop()
        if covered[e]:
            continue
        if deg[e] == 0:
            return 'dead', chosen, sum(alive)
        if deg[e] > 1:
            continue
        c = next(i for i in occ[e] if alive[i])
        chosen += 1
        for x in inst.opts[c]:
            covered[x] = True
        for x in inst.opts[c]:
            for i in occ[x]:
                if alive[i]:
                    alive[i] = False
                    for y in inst.opts[i]:
                        deg[y] -= 1
                        if y < inst.np and not covered[y]:
                            queue.append(y)
    if all(covered[:inst.np]):
        return 'solved', chosen, sum(alive)
    return 'open', chosen, sum(alive)


def lp(inst):
    """The counting check: is there a fractional cover (x>=0, required = 1, optional <= 1)."""
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix
    if inst.m == 0:
        return inst.np == 0
    r, c = [], []
    for i, o in enumerate(inst.opts):
        for x in o:
            r.append(x)
            c.append(i)
    A = csr_matrix((np.ones(len(r)), (r, c)), shape=(inst.np + inst.ns, inst.m))
    kw = {}
    if inst.np:
        kw['A_eq'] = A[:inst.np]
        kw['b_eq'] = np.ones(inst.np)
    if inst.ns:
        kw['A_ub'] = A[inst.np:]
        kw['b_ub'] = np.ones(inst.ns)
    res = linprog(np.zeros(inst.m), bounds=(0, 1), method='highs', **kw)
    assert res.status in (0, 2), res.message
    return res.status == 0


def gf2(inst):
    """The parity check: is the system "sum over a required element = 1" solvable over GF(2).
    -> (solvable, rank)."""
    piv = {}
    rank = 0
    for lst in inst.occ()[:inst.np]:
        row = 1 << inst.m          # the top bit is the right-hand side
        for i in lst:
            row |= 1 << i
        while True:
            body = row & ((1 << inst.m) - 1)
            if body == 0:
                if row >> inst.m:
                    return False, rank
                break
            low = body & -body
            if low in piv:
                row ^= piv[low]
            else:
                piv[low] = row
                rank += 1
                break
    return True, rank


def modp(inst, p):
    """Is the system "sum over a required element = 1" solvable over GF(p)."""
    import numpy as np
    if inst.np == 0:
        return True
    A = np.zeros((inst.np, inst.m + 1), dtype=np.int64)
    for i, o in enumerate(inst.opts):
        for x in o:
            if x < inst.np:
                A[x, i] = 1
    A[:, inst.m] = 1
    row = 0
    for col in range(inst.m):
        nz = np.nonzero(A[row:, col])[0]
        if len(nz) == 0:
            continue
        j = row + nz[0]
        if j != row:
            A[[row, j]] = A[[j, row]]
        inv = pow(int(A[row, col]), p - 2, p)
        A[row] = (A[row] * inv) % p
        for k in np.nonzero(A[:, col])[0]:
            if k != row:
                A[k] = (A[k] - A[k, col] * A[row]) % p
        row += 1
        if row == inst.np:
            break
    for k in range(row, inst.np):
        if A[k, inst.m] % p:
            return False
    return True
