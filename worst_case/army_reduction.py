"""Сведение 3-SAT к задаче об армии из ладей и слонов с запрещёнными клетками (теорема 5).

Задача об армии: даны доска n×n, множество разрешённых клеток и числа r, b. Можно ли поставить
r ладей и b слонов на разрешённые клетки так, чтобы никакая фигура не била другую?

Построение (v переменных, m клауз, K — число вхождений литералов; B = 4v):
  переменная i:  клетки T_i = (2i, i) и F_i = (2i + 1, i); ладья на T_i значит x_i = истина;
  литерал:       строка 2i у литерала «не x_i» (в ней стоит T_i), строка 2i + 1 у литерала x_i (в ней F_i);
  клауза j:      клетки (ρ, ρ + B(j + 1)) для строк ρ её литералов — они лежат на одной диагонали;
  балласт:       для каждого столбца κ с клеткой клаузы — клетки (H + wG, κ), w = 0, 1, 2, H = G = B(m + 2);
  нужно поставить r = v ладей и b = m + 3K слонов; сторона доски 3B(m + 2) + 1.

  python3 army_reduction.py verify     # все проверки (журнал — army_verify.log)
  python3 army_reduction.py verify ПУТЬ # то же, журнал в другой файл (так делает armies/recompute.py)
  python3 army_reduction.py example    # пример для формулы (x) ∧ (¬x)
"""
import itertools
import os
import random
import sys
from collections import defaultdict

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
import army as A  # noqa: E402


def lit_row(lit):
    """Строка литерала: её бьёт ладья того значения переменной, при котором литерал ложен."""
    i = abs(lit) - 1
    return 2 * i + 1 if lit > 0 else 2 * i


def build(v, clauses, W=3):
    """Формула: v переменных, клаузы — списки ненулевых чисел ±(номер переменной), 1..3 разных
    переменных в клаузе. -> экземпляр задачи об армии."""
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
    """Свойства построения, на которые опирается доказательство (лемма 9), — прямым перебором."""
    n, cells = inst['n'], inst['cells']
    assert len(set(cells)) == len(cells) and all(0 <= r < n and 0 <= c < n for r, c in cells)
    varsq = set(q for t in inst['var'].values() for q in t)
    clause_of = {q: j for j, s in enumerate(inst['csq']) for q in s}
    bal = set(inst['ballast'])
    rows, cols = defaultdict(list), defaultdict(list)
    for q in cells:
        rows[q[0]].append(q)
        cols[q[1]].append(q)
    # столбцы переменных: только T_i и F_i
    for i, (t, f) in inst['var'].items():
        assert sorted(cols[i]) == sorted([t, f])
        assert [q for q in rows[t[0]] if q in varsq] == [t] and [q for q in rows[f[0]] if q in varsq] == [f]
    # клетка клаузы лежит в строке своего литерала; в её столбце — только она и W клеток балласта
    for j, s in enumerate(inst['csq']):
        for x, q in zip(inst['clauses'][j], s):
            assert q[0] == lit_row(x)
            assert sum(1 for z in cols[q[1]] if z in clause_of) == 1
            assert sum(1 for z in cols[q[1]] if z in bal) == inst['W'] and len(cols[q[1]]) == 1 + inst['W']
    # в строках балласта только балласт
    for q in bal:
        assert all(z in bal for z in rows[q[0]])
    # диагонали: слоны бьют друг друга только внутри одной клаузы; клетки слонов не видят клеток переменных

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
    """Армия по выполняющему набору (направление «формула выполнима => армия есть»)."""
    rooks = [inst['var'][i][0 if val[i] else 1] for i in range(inst['v'])]
    bishops = list(inst['ballast'])
    for cl, s in zip(inst['clauses'], inst['csq']):
        k = next(k for k, x in enumerate(cl) if (x > 0) == val[abs(x) - 1])
        bishops.append(s[k])
    return rooks, bishops


def assignment_from_army(inst, rooks):
    """Набор значений по армии (направление «армия есть => формула выполнима»)."""
    rs = set(rooks)
    val = []
    for i in range(inst['v']):
        t, f = inst['var'][i]
        assert (t in rs) != (f in rs), 'в столбце переменной должна стоять ровно одна ладья'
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
    say('Проверка сведения 3-SAT -> армия из ладей и слонов (теорема 5), 19.12.2026')

    # 1. решатель против независимого перебора
    bad = tot = 0
    for _ in range(3000):
        n = rng.choice([3, 4, 5])
        p = rng.choice([0.3, 0.5, 0.7, 1.0])
        cells = [(i, j) for i in range(n) for j in range(n) if rng.random() < p]
        r, b, od = rng.randint(0, n), rng.randint(0, n + 1), rng.random() < 0.3
        tot += 1
        bad += bool(A.solve(cells, r, b, od)[0]) != A.brute(cells, r, b, od)
    say(f'1. Решатель (SAT) против независимого перебора на случайных досках 3×3…5×5: {tot} экземпляров, расхождений {bad}')
    assert bad == 0

    # 2. сведение: слоны двух направлений и полуслоны
    for od, name in ((False, 'слоны'), (True, 'полуслоны (одно направление диагоналей)')):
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
                assert satisfies(cls, val), 'армия дала невыполняющий набор'
            if want:
                val = next(x for x in itertools.product([False, True], repeat=v) if satisfies(cls, x))
                rooks, bishops = army_from_assignment(inst, val)
                assert len(rooks) == inst['r'] and len(bishops) == inst['b'] and A.is_army(rooks, bishops, od)
                assert set(rooks) | set(bishops) <= set(inst['cells'])
            nsat += want
            nuns += not want
            sizes.append((inst['n'], len(inst['cells'])))
        say(f'2. Сведение, {name}: 1500 случайных формул (до 4 переменных и 9 клауз): выполнимых {nsat}, '
            f'невыполнимых {nuns}, расхождений {bad}; сторона доски до {max(s[0] for s in sizes)}, '
            f'разрешённых клеток до {max(s[1] for s in sizes)}')
        assert bad == 0

    # 3. без балласта и с меньшим балластом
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
        say(f'3. Балласт W = {W}: невыполнимых формул {nuns}, из них с армией (ложное «да») {fp}; '
            f'выполнимых без армии {fn}')
        assert fn == 0

    # 4. утверждение 4: алгоритм для малого числа фигур одного вида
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
    say(f'4. Алгоритм утверждения 4 (не больше двух фигур одного вида) против решателя: {tot} экземпляров, расхождений {bad}')
    assert bad == 0

    # 5. пример
    inst = build(1, [[1], [-1]])
    check_geometry(inst)
    say(f'5. Пример (x) ∧ (¬x): доска {inst["n"]}×{inst["n"]}, разрешённых клеток {len(inst["cells"])}, '
        f'ладей {inst["r"]}, слонов {inst["b"]}; армия есть: {bool(A.solve(inst["cells"], inst["r"], inst["b"])[0])}')
    inst0 = build(1, [[1], [-1]], 0)
    got, army, _ = A.solve(inst0['cells'], inst0['r'], inst0['b'])
    say(f'   без балласта: ладей {inst0["r"]}, слонов {inst0["b"]}; армия есть: {bool(got)}; ладьи {army[0]}, слоны {army[1]}')
    say('Все проверки прошли.')


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'verify'
    here = os.path.dirname(os.path.abspath(__file__))
    if mode == 'verify':
        log = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, 'army_verify.log')
        with open(log, 'w', encoding='utf-8') as f:
            verify(f)
    elif mode == 'example':
        inst = build(1, [[1], [-1]])
        print('доска', inst['n'], 'ладей', inst['r'], 'слонов', inst['b'])
        print('клетки переменной:', inst['var'][0])
        print('клетки клауз:', inst['csq'])
        print('балласт:', inst['ballast'])
