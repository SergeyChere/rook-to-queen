"""Сведения к задаче «ладьи с одной диагональю» и их проверка.

Цепочка: SAT -> совершенное паросочетание с конфликтными парами (CPM) -> нормальная форма H'
-> доска: (T1) запрещённые клетки, (T2) достройка частичной расстановки.

    python3 reduction.py verify      все проверки (несколько минут)

Обозначения: клетка (r, c), диагональ клетки — число c - r; на диагонали не больше одной фигуры,
в каждой строке и каждом столбце ровно одна.
"""
import os
import random
import sys
from collections import defaultdict

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'goals', 'form'))
import cform as F  # noqa: E402
from cform import Builder  # noqa: E402


# ---------- множества Сидона (все разности различны) ----------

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


# ---------- SAT -> CPM (построение Itai, Rodeh, Tanimoto) ----------

def sat_to_cpm(clauses):
    """clauses: списки ненулевых целых (литералы). Строки: клаузы и добавочные; столбцы: вхождения литералов.
    Пара: вхождение x и вхождение не-x в разных клаузах. -> (k, edges, pairs)."""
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


# ---------- CPM: независимый подсчёт перебором ----------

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


# ---------- нормальная форма H' ----------

def normalize(k, edges, pairs):
    """Ребро, входящее в p пар, заменяется путём x - y1 - x1 - y2 - ... - yp - xp - y:
    клетки A1=(x,y1), Bq=(xq,yq), A(q+1)=(xq,y(q+1)), последняя A(p+1)=(xp,y).  В любом совершенном
    паросочетании взяты либо все A, либо все B.  q-я пара ребра переносится на клетку Aq, столбец которой
    новый и содержит только Aq и Bq.  Пары рёбер с общей вершиной отбрасываются (они ничего не запрещают).
    -> (число строк s, клетки [(строка, столбец)], конфликты [(клетка, клетка)])."""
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
        new = list(range(s, s + p))          # номера и новых строк, и новых столбцов
        s += p
        carrier[i] = []
        row = x
        for q in range(p):
            carrier[i].append(len(cells))
            cells.append((row, new[q]))      # A(q+1)
            cells.append((new[q], new[q]))   # B(q+1): строка x(q+1), столбец y(q+1)
            row = new[q]
        cells.append((row, y))               # последняя A
    nxt = defaultdict(int)
    conflicts = []
    for a, b in pairs:
        ca, cb = carrier[a][nxt[a]], carrier[b][nxt[b]]
        nxt[a] += 1
        nxt[b] += 1
        conflicts.append((ca, cb))
    return s, cells, conflicts


# ---------- размещение на доске ----------

def layout(k, s, cells, conflicts, sidon=sidon_greedy):
    """Строки — чётные числа из множества Сидона; столбцы — кластеры на расстоянии L друг от друга:
    исходный столбец — один, пара конфликтующих клеток — два столбца, сдвинутые так, чтобы эти две
    клетки попали на одну диагональ.  -> (rho, gamma, W)."""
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
    """Проверка свойства размещения: две клетки на одной диагонали <=> это конфликтная пара.
    strong: кроме того, ни одна пара (строка, столбец), не являющаяся клеткой, не лежит на диагонали клетки."""
    assert is_sidon(rho)
    by = defaultdict(list)
    for i, (r, c) in enumerate(cells):
        by[gamma[c] - rho[r]].append(i)
    groups = sorted(tuple(v) for v in by.values() if len(v) > 1)
    assert groups == sorted(tuple(sorted(p)) for p in conflicts), 'лишние или недостающие совпадения диагоналей'
    if strong:
        cs = set(cells)
        non = {gamma[c] - rho[r] for r in range(s) for c in range(s) if (r, c) not in cs}
        assert not (non & set(by)), 'пустая пара на диагонали клетки'
        return sorted(non)


def padding(used_r, used_c, zp, W):
    """Заполнение всех остальных строк и столбцов вынужденными клетками с новыми диагоналями.
    Низ [0, zp) содержит все занятые строки и столбцы.  -> (N, клетки)."""
    free_r = [r for r in range(zp) if r not in used_r]
    free_c = [c for c in range(zp) if c not in used_c]
    u = len(free_r)
    assert u == len(free_c)
    m = W + (W & 1)
    N = zp + m + u
    p1 = [(r, N - 1 - i) for i, r in enumerate(free_r)]        # диагонали >= m + 1, убывают
    p2 = [(N - 1 - i, c) for i, c in enumerate(free_c)]        # диагонали <= -(m + 1), возрастают
    p3 = [(zp + j, zp + m - 1 - j) for j in range(m)]          # нечётные диагонали от -(m-1) до m-1
    return N, p1 + p2 + p3


def board_blocked(k, edges, pairs, sidon=sidon_greedy):
    """T1: доска N x N с разрешёнными клетками. -> (N, разрешённые клетки, клетки гаджета)."""
    s, cells, conflicts = normalize(k, edges, pairs)
    rho, gamma, W = layout(k, s, cells, conflicts, sidon)
    check_layout(s, cells, conflicts, rho, gamma, False)
    gad = [(rho[r], gamma[c]) for r, c in cells]
    N, pad = padding(set(rho), set(gamma.values()), W, W)
    return N, gad + pad, gad, (set(rho), set(gamma.values()))


def board_completion(k, edges, pairs, sidon=sidon_greedy):
    """T2: частичная расстановка на доске N x N. -> (N, расставленные фигуры, клетки гаджета)."""
    s, cells, conflicts = normalize(k, edges, pairs)
    rho, gamma, W = layout(k, s, cells, conflicts, sidon)
    non = check_layout(s, cells, conflicts, rho, gamma, True)
    gad = [(rho[r], gamma[c]) for r, c in cells]
    Z = 2 * W
    excl = [(Z + i, Z + i + v) for i, v in enumerate(non)]     # по фигуре на каждой диагонали пустой пары
    zp = Z + len(non) + W + 2
    N, pad = padding(set(rho) | {r for r, _ in excl}, set(gamma.values()) | {c for _, c in excl}, zp, W)
    return N, excl + pad, gad


def check_board_blocked(N, allowed, gad, lines):
    """Все строки и столбцы вне гаджета имеют ровно одну разрешённую клетку, её диагональ ни с чем не совпадает.
    lines: строки и столбцы гаджета (среди них могут быть пустые, если в исходном графе есть вершина без рёбер)."""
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
    """Фигуры не бьют друг друга; свободные клетки по правилам достройки — в точности клетки гаджета."""
    rows, cols, ds = [r for r, _ in pre], [c for _, c in pre], [c - r for r, c in pre]
    assert len(set(rows)) == len(rows) and len(set(cols)) == len(cols) and len(set(ds)) == len(ds)
    assert all(0 <= r < N and 0 <= c < N for r, c in pre)
    fr = sorted(set(range(N)) - set(rows))
    fc = sorted(set(range(N)) - set(cols))
    dset = set(ds)
    free = {(r, c) for r in fr for c in fc if c - r not in dset}
    assert free == set(gad), 'свободные клетки не совпали с клетками гаджета'


def inst_cells(cells, N=None, rows=None, cols=None):
    """Экземпляр «кандидаты–элементы»: строки и столбцы обязательны, диагонали c - r нет."""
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


# ---------- проверки ----------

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
    # A. уровень гаджета: число решений исходной задачи = число расстановок на клетках гаджета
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
    print('A. гаджет: экземпляров %d (с конфликтными парами %d), с решением %d (более одного решения у %d), '
          'расхождений числа решений %d' % (n, withpairs, sat, multi, bad))
    total_bad = bad
    # B. доски целиком: свойства заполнения (арифметика) для T1 и T2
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
    print('B. доски: %d экземпляров; свойства заполнения (T1) и достройки (T2) выполнены во всех; '
          'наибольшая доска %d x %d' % (n, big, big))
    # C. доска с запрещёнными клетками целиком, ответ CaDiCaL против перебора исходной задачи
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
    print('C. полная доска (T1): экземпляров %d, с решением %d, расхождений ответа %d; наибольшая доска %d x %d'
          % (n, sat, bad, big, big))
    total_bad += bad
    # D. от формулы до доски: выполнимость формулы = разрешимость гаджета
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
    print('D. формула -> гаджет: формул %d, выполнимых %d, расхождений %d' % (n, sat, bad))
    total_bad += bad
    # E. подсчёт: без конфликтных пар число расстановок равно числу совершенных паросочетаний (перманенту)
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
    print('E. подсчёт: экземпляров %d, расхождений числа расстановок с числом паросочетаний %d' % (n, bad))
    total_bad += bad
    print('ИТОГ:', 'все проверки сошлись' if not total_bad else 'ЕСТЬ РАСХОЖДЕНИЯ')
    return total_bad


if __name__ == '__main__':
    if sys.argv[1] == 'verify':
        sys.exit(1 if verify() else 0)
