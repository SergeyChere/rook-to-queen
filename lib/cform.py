"""Форма «кандидаты–элементы» (обобщённая USP с переменной длиной записи).

Экземпляр: элементы 0..np-1 обязательные, np..np+ns-1 необязательные; каждый кандидат — набор
элементов произвольной длины, в котором есть хотя бы один обязательный элемент.
Решение: набор попарно непересекающихся кандидатов, содержащий каждый обязательный элемент.

Здесь: построитель экземпляров, вызов решателя xc (C), независимый счётчик на Python, перевод
в CNF и в строки фиксированной длины (USP из статьи), а также проверки тупика:
локальная (L1), счёт (LP), чётность (GF(2)) и остатки по модулю p.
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
        assert len(elems) == len(set(elems)), ('повтор элемента', label)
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
            assert o and o[0] < npr, ('кандидат без обязательного элемента', lab)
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
    """Собирает решатель xc из xc.c при первом вызове, если он ещё не собран (нужен gcc)."""
    if not os.path.exists(XC):
        subprocess.run(['gcc', '-O3', '-o', XC, os.path.join(HERE, 'xc.c')], check=True)


def run_xc(inst, mode='count', node_limit=0, tlimit=0):
    """-> (status, solutions, nodes, seconds); решатель на C (xc.c)."""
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
    """Независимый от xc.c счётчик решений (битовые маски, для малых экземпляров)."""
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
    """Число решений прямым перебором всех подмножеств кандидатов (m <= 20)."""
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
    """Переменная на кандидата; обязательный элемент: «ровно один», необязательный: «не более одного»."""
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
    """Строки фиксированной длины d, как в USP статьи.

    Элементы раскладываются по колонкам так, чтобы в одном кандидате не было двух элементов одной
    колонки (жадная раскраска); пустые клетки заполняются уникальными значениями ('pad', ...).
    Возвращает (rows, required): rows[i][j] — значение, required — множество пар (колонка, значение),
    которые обязаны встретиться в выборе.  Выбор допустим, если значения в каждой колонке различны.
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


# ---------------------------------------------------------------- проверки тупика

def l1(inst):
    """Локальная проверка L1 до неподвижной точки: элемент без кандидатов — тупик,
    элемент с одним кандидатом — кандидат обязателен.  -> ('dead'|'open'|'solved', выбрано, осталось)."""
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
    """Проверка счётом: есть ли дробное покрытие (x>=0, обязательные = 1, необязательные <= 1)."""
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
    """Проверка чётностью: разрешима ли над GF(2) система «сумма по обязательному элементу = 1».
    -> (разрешима, ранг)."""
    piv = {}
    rank = 0
    for lst in inst.occ()[:inst.np]:
        row = 1 << inst.m          # старший бит — правая часть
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
    """Разрешима ли система «сумма по обязательному элементу = 1» над GF(p)."""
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
