"""Диагональ ограниченной дальности: сведение и его проверка.

Фигура: ладья, которая дополнительно бьёт по диагонали не дальше чем на h клеток.
  mode = 1: только диагональ направления c - r;   mode = 2: обе диагонали.
h = 0 — ладья; h >= n - 1 — ладья с одной диагональю (mode 1) или ферзь (mode 2).

Задача З_h (запрещённые клетки): дана доска N x N и множество запрещённых клеток; можно ли поставить
N фигур на разрешённые клетки так, чтобы никакие две не били друг друга?

Сведение: совершенное паросочетание с конфликтными парами (CPM) -> строгая нормальная форма ->
доска, на которой две разрешённые клетки бьют друг друга по диагонали тогда и только тогда,
когда они образуют конфликтную пару.

    python3 range_reduction.py verify     все проверки
    python3 range_reduction.py example    наименьший пример: формула (x) и (не x), h = 1
"""
import os
import random
import sys
from collections import defaultdict
from math import gcd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'goals', 'form'))
import cform as F  # noqa: E402
from cform import Builder  # noqa: E402
from reduction import sat_to_cpm, sat_brute, cpm_count, random_cpm  # noqa: E402


# ---------- строгая нормальная форма ----------

def normalize_strict(k, edges, pairs):
    """Ребро (x, y), входящее в p пар, заменяется путём с 2p новыми строками и 2p новыми столбцами
    (новая вершина номер t — это и строка t, и столбец t):
        A1 = (x, n0), B1 = (n0, n0), A2 = (n0, n1), B2 = (n1, n1), ..., A(2p) = (n(2p-2), n(2p-1)),
        B(2p) = (n(2p-1), n(2p-1)), A(2p+1) = (n(2p-1), y).
    В любом совершенном паросочетании взяты либо все A, либо все B.  q-я пара ребра переносится на
    клетку A(2q).  Её строка n(2q-2) и столбец n(2q-1) имеют степень 2, а вторые клетки этой строки и
    этого столбца лежат в столбце и строке, не несущих конфликтов.
    Пары рёбер с общей вершиной отбрасываются.  -> (s, клетки, конфликты [(клетка, клетка)])."""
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
    """Свойства строгой нормальной формы."""
    rowdeg, coldeg = defaultdict(list), defaultdict(list)
    for i, (x, y) in enumerate(cells):
        rowdeg[x].append(i)
        coldeg[y].append(i)
    car = [c for pr in conflicts for c in pr]
    assert len(car) == len(set(car)), 'клетка в двух парах'
    crow = {cells[c][0] for c in car}
    ccol = {cells[c][1] for c in car}
    assert len(crow) == len(car) and len(ccol) == len(car), 'у несущих клеток общая строка или столбец'
    for c in car:
        x, y = cells[c]
        assert len(rowdeg[x]) == 2 and len(coldeg[y]) == 2
        other_in_row = [i for i in rowdeg[x] if i != c][0]
        other_in_col = [i for i in coldeg[y] if i != c][0]
        assert cells[other_in_row][1] not in ccol and cells[other_in_col][0] not in crow
    return True


# ---------- размещение на доске ----------

def layout_range(s, cells, conflicts, h):
    """Строки и столбцы графа получают номера на доске.  Блок имеет ширину M = h + 2.
    Пара номер j: строки её клеток — M*j и M*j + 1, столбцы — M*j и M*j + 1 (клетки соседние по диагонали).
    Остальные строки и столбцы — по одной на блок.  -> (rho, gamma, W, g)."""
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
    W = M * (s - m) + h + 1                    # запас: последние h + 1 линий зоны свободны
    while (W - s) < (h + 1) ** 2 + h + 1 or gcd(W - s, h + 1) != 1:
        W += 1
    return rho, gamma, W, W - s


def board_range(s, cells, conflicts, h):
    """Доска задачи З_h.  -> (N, разрешённые клетки, клетки графа на доске, вынужденные клетки)."""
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
    """Бьют ли друг друга по диагонали клетки a и b (дальность h, mode 1 или 2)."""
    dr, dc = b[0] - a[0], b[1] - a[1]
    if dr == 0 or abs(dr) > h:
        return False
    return dr == dc or (mode == 2 and dr == -dc)


def check_board(N, allowed, real, forced, conflicts, h, mode):
    """Свойства доски: (1) вынужденные клетки — единственные разрешённые в своих строках и столбцах;
    (2) две разрешённые клетки бьют друг друга по диагонали тогда и только тогда, когда это конфликтная пара."""
    assert len(set(allowed)) == len(allowed)
    rows, cols = defaultdict(int), defaultdict(int)
    for r, c in allowed:
        assert 0 <= r < N and 0 <= c < N
        rows[r] += 1
        cols[c] += 1
    for r, c in forced:
        assert rows[r] == 1 and cols[c] == 1
    # строка или столбец без разрешённых клеток бывает только у вершины графа без рёбер (тогда ответ «нет»)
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
    assert got == want, 'диагональные атаки не совпали с конфликтными парами'
    return True


# ---------- доска как экземпляр «кандидаты-элементы» ----------

def inst_range(N, allowed, h, mode):
    """Строки и столбцы обязательны; на любых h + 1 соседних клетках диагонали не больше одной фигуры."""
    b = Builder()
    for r in range(N):
        b.e(('R', r))
    for c in range(N):
        b.e(('C', c))
    for r, c in sorted(allowed):
        els = [b.e(('R', r)), b.e(('C', c))]
        # клетка на диагонали d = c - r имеет номер по диагонали r - max(0, -d); окна длины h + 1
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
    """Независимый перебор по строкам: по одной фигуре в каждой из N строк и в каждом из N столбцов,
    без диагональных атак."""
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


# ---------- проверки ----------

def verify():
    rng = random.Random(20261218)
    # А. Строгая нормальная форма сохраняет число решений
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
    print('А. Строгая нормальная форма: экземпляров %d (с конфликтными парами %d, разрешимых %d), '
          'расхождений в числе решений: %d' % (tot, with_pairs, solvable, bad))
    assert bad == 0
    # Б. Свойства доски и число расстановок, h = 1..4, одно и два направления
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
            print('Б. направлений %d, дальность %d: досок %d (разрешимых %d, с несколькими решениями %d), '
                  'наибольшая сторона %d, расхождений: %d' % (mode, h, tot, solv, multi, maxn, bad))
            assert bad == 0
    # В. Та же доска через общий решатель (окна «не больше одной фигуры на h + 1 соседних клетках диагонали»)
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
    print('В. Полная доска через CaDiCaL: досок %d, расхождений с перебором исходного экземпляра: %d' % (tot, bad))
    assert bad == 0
    # Г. От формулы до доски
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
    print('Г. Формула -> доска: формул %d (выполнимых %d), расхождений: %d' % (tot, sat, bad))
    assert bad == 0
    print('ИТОГ: все проверки сошлись')


def example():
    clauses = [[1], [-1]]
    k, edges, pairs = sat_to_cpm(clauses)
    for h in (1, 2, 3):
        s, cells, conflicts = normalize_strict(k, edges, pairs)
        N, allowed, real, forced = board_range(s, cells, conflicts, h)
        check_board(N, allowed, real, forced, conflicts, h, 2)
        print('формула (x) и (не x), дальность %d: вершин на долю s = %d, сторона доски N = %d, '
              'разрешённых клеток %d, расстановок (одно направление) %d, (два направления) %d'
              % (h, s, N, len(allowed), count_cells(N, allowed, h, 1), count_cells(N, allowed, h, 2)))
    clauses = [[1, 2], [-1]]
    k, edges, pairs = sat_to_cpm(clauses)
    s, cells, conflicts = normalize_strict(k, edges, pairs)
    N, allowed, real, forced = board_range(s, cells, conflicts, 1)
    print('формула (x или y) и (не x), дальность 1: s = %d, N = %d, расстановок %d'
          % (s, N, count_cells(N, allowed, 1, 1)))


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'verify':
        verify()
    elif len(sys.argv) > 1 and sys.argv[1] == 'example':
        example()
    else:
        print(__doc__)
