"""Армии из ладей и слонов на доске с разрешёнными клетками.

Задача: даны разрешённые клетки, числа r и b. Можно ли поставить r ладей и b слонов на разрешённые
клетки так, чтобы никакая фигура не била другую? Ладья бьёт по строке и столбцу, слон — по
диагоналям (обоих направлений; при one_dir=True — только по диагоналям c − r). Запрещённые клетки
удар не заслоняют, а фигуры заслонять не могут: ближайшая к ладье или слону фигура на его линии уже
под ударом. Поэтому условие равносильно такому:

  - две ладьи стоят в разных строках и столбцах;
  - два слона стоят на разных диагоналях;
  - ладья и слон не стоят ни в одной строке, ни в одном столбце, ни на одной диагонали.

Здесь: точный решатель (SAT, CaDiCaL), независимый перебор для малых экземпляров, проверка готовой
армии, дешёвые проверки (два паросочетания; линейная программа) и алгоритм для случая, когда фигур
одного вида мало.
"""
from collections import defaultdict
from itertools import combinations


def groups(cells, one_dir=False):
    """-> (линии ладьи, линии слона): списки номеров клеток, лежащих на одной линии."""
    rows, cols, d1, d2 = defaultdict(list), defaultdict(list), defaultdict(list), defaultdict(list)
    for i, (r, c) in enumerate(cells):
        rows[r].append(i)
        cols[c].append(i)
        d1[c - r].append(i)
        d2[r + c].append(i)
    lines = list(rows.values()) + list(cols.values())
    diags = list(d1.values()) + ([] if one_dir else list(d2.values()))
    return lines, diags


def is_army(rooks, bishops, one_dir=False):
    """Прямая попарная проверка: никакая фигура не бьёт другую."""
    def diag(a, b):
        return a[1] - a[0] == b[1] - b[0] or (not one_dir and a[0] + a[1] == b[0] + b[1])

    def line(a, b):
        return a[0] == b[0] or a[1] == b[1]

    if len(set(rooks) | set(bishops)) != len(rooks) + len(bishops):
        return False
    for a, b in combinations(rooks, 2):
        if line(a, b):
            return False
    for a, b in combinations(bishops, 2):
        if diag(a, b):
            return False
    for a in rooks:
        for b in bishops:
            if line(a, b) or diag(a, b):
                return False
    return True


def cnf(cells, r, b, one_dir=False):
    """КНФ: переменная i+1 — ладья в клетке i, переменная m+i+1 — слон в клетке i.
    -> (клаузы, m) или (None, m), если фигур больше, чем клеток."""
    from pysat.card import CardEnc, EncType
    m = len(cells)
    if r > m or b > m or r + b > m:
        return None, m
    lines, diags = groups(cells, one_dir)
    cl = [[-(i + 1), -(m + i + 1)] for i in range(m)]
    for g in lines:
        for x in g:
            for y in g:
                if x < y:
                    cl.append([-(x + 1), -(y + 1)])
                if x != y:
                    cl.append([-(x + 1), -(m + y + 1)])
    for g in diags:
        for x in g:
            for y in g:
                if x < y:
                    cl.append([-(m + x + 1), -(m + y + 1)])
                if x != y:
                    cl.append([-(m + x + 1), -(y + 1)])
    top = 2 * m
    if r > 0:
        card = CardEnc.atleast(lits=list(range(1, m + 1)), bound=r, top_id=top, encoding=EncType.totalizer)
        cl += card.clauses
        top = max(top, card.nv)
    if b > 0:
        card = CardEnc.atleast(lits=list(range(m + 1, 2 * m + 1)), bound=b, top_id=top, encoding=EncType.totalizer)
        cl += card.clauses
    return cl, m


def solve(cells, r, b, one_dir=False, budget=None):
    """Точный ответ. -> (True, (ладьи, слоны), конфликты) | (False, None, конфликты) | (None, None, …).
    В найденной армии ровно r ладей и b слонов (лишние фигуры убраны)."""
    from pysat.solvers import Solver
    cl, m = cnf(cells, r, b, one_dir)
    if cl is None:
        return False, None, 0
    s = Solver(name='cadical153', bootstrap_with=cl)
    if budget is None:
        sat = s.solve()
    else:
        s.conf_budget(budget)
        sat = s.solve_limited()
    conf = s.accum_stats()['conflicts']
    army = None
    if sat:
        model = set(v for v in s.get_model() if v > 0)
        rooks = [cells[i] for i in range(m) if (i + 1) in model][:r]
        bishops = [cells[i] for i in range(m) if (m + i + 1) in model][:b]
        assert len(rooks) == r and len(bishops) == b and is_army(rooks, bishops, one_dir)
        army = (rooks, bishops)
    s.delete()
    return sat, army, conf


def solve_cpsat(cells, r, b, one_dir=False, tlimit=120.0):
    """Точный ответ решателем CP-SAT (с линейной релаксацией): True | False | None (не успел).
    Нужен как запасной, когда CaDiCaL исчерпал лимит конфликтов."""
    from ortools.sat.python import cp_model
    m = len(cells)
    if r + b > m:
        return False
    mdl = cp_model.CpModel()
    x = [mdl.NewBoolVar('') for _ in range(m)]
    y = [mdl.NewBoolVar('') for _ in range(m)]
    lines, diags = groups(cells, one_dir)
    for g in lines:
        for q in g:
            mdl.AddAtMostOne([x[i] for i in g] + [y[q]])
    for g in diags:
        for q in g:
            mdl.AddAtMostOne([y[i] for i in g] + [x[q]])
    mdl.Add(sum(x) >= r)
    mdl.Add(sum(y) >= b)
    sv = cp_model.CpSolver()
    sv.parameters.num_workers = 1
    sv.parameters.linearization_level = 2
    sv.parameters.max_time_in_seconds = tlimit
    res = sv.Solve(mdl)
    if res in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        rooks = [cells[i] for i in range(m) if sv.Value(x[i])][:r]
        bishops = [cells[i] for i in range(m) if sv.Value(y[i])][:b]
        assert is_army(rooks, bishops, one_dir)
        return True
    return False if res == cp_model.INFEASIBLE else None


def brute(cells, r, b, one_dir=False):
    """Независимый перебор по клеткам (для малых экземпляров): есть ли армия."""
    m = len(cells)

    def ok(piece, kind, rooks, bishops):
        for q in rooks:
            if q[0] == piece[0] or q[1] == piece[1]:
                return False
            if kind == 'B' and (q[1] - q[0] == piece[1] - piece[0] or
                                (not one_dir and q[0] + q[1] == piece[0] + piece[1])):
                return False
        for q in bishops:
            if q[1] - q[0] == piece[1] - piece[0] or (not one_dir and q[0] + q[1] == piece[0] + piece[1]):
                return False
            if kind == 'R' and (q[0] == piece[0] or q[1] == piece[1]):
                return False
        return True

    def rec(i, rooks, bishops):
        if len(rooks) == r and len(bishops) == b:
            return True
        if m - i < (r - len(rooks)) + (b - len(bishops)):
            return False
        q = cells[i]
        if len(rooks) < r and ok(q, 'R', rooks, bishops) and rec(i + 1, rooks + [q], bishops):
            return True
        if len(bishops) < b and ok(q, 'B', rooks, bishops) and rec(i + 1, rooks, bishops + [q]):
            return True
        return rec(i + 1, rooks, bishops)

    return rec(0, [], [])


def matching_sizes(cells, one_dir=False):
    """Наибольшее число ладей без слонов и наибольшее число слонов без ладей."""
    import numpy as np
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import maximum_bipartite_matching
    if not cells:
        return 0, 0
    rs = sorted(set(q[0] for q in cells))
    cs = sorted(set(q[1] for q in cells))
    ri = {v: k for k, v in enumerate(rs)}
    ci = {v: k for k, v in enumerate(cs)}
    g = csr_matrix((np.ones(len(cells), dtype=np.int8), ([ri[q[0]] for q in cells], [ci[q[1]] for q in cells])),
                   shape=(len(rs), len(cs)))
    rook = int((maximum_bipartite_matching(g, perm_type='column') >= 0).sum())
    d1 = sorted(set(q[1] - q[0] for q in cells))
    if one_dir:
        return rook, len(d1)
    d2 = sorted(set(q[0] + q[1] for q in cells))
    i1 = {v: k for k, v in enumerate(d1)}
    i2 = {v: k for k, v in enumerate(d2)}
    edges = set((i1[q[1] - q[0]], i2[q[0] + q[1]]) for q in cells)
    g = csr_matrix((np.ones(len(edges), dtype=np.int8), ([e[0] for e in edges], [e[1] for e in edges])),
                   shape=(len(d1), len(d2)))
    bishop = int((maximum_bipartite_matching(g, perm_type='column') >= 0).sum())
    return rook, bishop


def lp_feasible(cells, r, b, one_dir=False):
    """Проверка счётом: есть ли дробная армия. Для каждой линии ладьи и каждой клетки q на ней:
    сумма ладей на линии + слон в q <= 1; для каждой диагонали и клетки q на ней: сумма слонов на
    диагонали + ладья в q <= 1; сумма ладей >= r, сумма слонов >= b."""
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix
    m = len(cells)
    if r + b > m:
        return False
    if m == 0:
        return True
    lines, diags = groups(cells, one_dir)
    ri, ci, k = [], [], 0
    for g in lines:
        for q in g:
            for x in g:
                ri.append(k)
                ci.append(x)
            ri.append(k)
            ci.append(m + q)
            k += 1
    for g in diags:
        for q in g:
            for x in g:
                ri.append(k)
                ci.append(m + x)
            ri.append(k)
            ci.append(q)
            k += 1
    ub = [1.0] * k
    ri += [k] * m
    ci += list(range(m))
    ri += [k + 1] * m
    ci += list(range(m, 2 * m))
    vals = [1.0] * (len(ri) - 2 * m) + [-1.0] * (2 * m)
    ub += [-float(r), -float(b)]
    A = csr_matrix((vals, (ri, ci)), shape=(k + 2, 2 * m))
    res = linprog(np.zeros(2 * m), A_ub=A, b_ub=np.array(ub), bounds=(0, 1), method='highs')
    assert res.status in (0, 2), res.message
    return res.status == 0


def few_pieces(cells, r, b, one_dir=False):
    """Алгоритм утверждения 4: фигуры того вида, которого меньше, перебираются, остальные ставятся
    паросочетанием. Время — число клеток в степени min(r, b), умноженное на многочлен."""
    cells = list(cells)

    def diag(a, q):
        return a[1] - a[0] == q[1] - q[0] or (not one_dir and a[0] + a[1] == q[0] + q[1])

    if b <= r:
        for bs in combinations(cells, b):
            if not is_army([], list(bs), one_dir):
                continue
            rest = [q for q in cells
                    if all(q[0] != a[0] and q[1] != a[1] and not diag(a, q) for a in bs)]
            if matching_sizes(rest, one_dir)[0] >= r:
                return True
        return False
    for rs in combinations(cells, r):
        if not is_army(list(rs), [], one_dir):
            continue
        rest = [q for q in cells
                if all(q[0] != a[0] and q[1] != a[1] and not diag(a, q) for a in rs)]
        if matching_sizes(rest, one_dir)[1] >= b:
            return True
    return False
