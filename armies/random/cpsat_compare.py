"""Те же доски у порога (состав «пополам»), другой решатель: CP-SAT с линейной релаксацией.

Досчитано после основного опыта, без предсказаний: проверить, не объясняется ли рост числа конфликтов
CaDiCaL кодировкой условий «не меньше r ладей и b слонов».

  python3 cpsat_compare.py [папка=data] [размеры=12,16,20,24] [файл=cpsat_compare.txt]
"""
import csv
import os
import statistics as st
import sys
import time

D = sys.argv[1] if len(sys.argv) > 1 else 'data'
SIZES = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [12, 16, 20, 24]
OUT = sys.argv[3] if len(sys.argv) > 3 else 'cpsat_compare.txt'
sys.argv = sys.argv[:1]           # модули run и summarize читают свои аргументы при импорте

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
import army as A  # noqa: E402
import run        # noqa: E402  (генератор досок)
import summarize  # noqa: E402


def cpsat(cells, r, b):
    from ortools.sat.python import cp_model
    m = len(cells)
    mdl = cp_model.CpModel()
    x = [mdl.NewBoolVar('') for _ in range(m)]
    y = [mdl.NewBoolVar('') for _ in range(m)]
    lines, diags = A.groups(cells)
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
    sv.parameters.max_time_in_seconds = 300
    t0 = time.time()
    res = sv.Solve(mdl)
    return res in (cp_model.OPTIMAL, cp_model.FEASIBLE), sv.NumConflicts(), sv.NumBranches(), time.time() - t0


if __name__ == '__main__':
    out = []
    for n in SIZES:
        b = n // 2
        rows = summarize.load(os.path.join(D, f'n{n}_b{b}.csv'))
        raw = list(csv.DictReader(open(os.path.join(D, f'n{n}_b{b}.csv'))))
        fine = [(r, q) for r, q in zip(rows, raw) if r['phase'] == 'fine']
        pst, _ = summarize.threshold([r for r, _ in fine])
        win = [(r, q) for r, q in fine if abs(r['p'] - pst) <= 0.0101 and r['sep'] and r['lp']]
        cc, cd, tt, bad = [], [], [], 0
        inv_c, inv_d = [], []
        for r, q in win:
            cells = run.board(n, r['p'], int(q['idx']))
            sat, conf, br, sec = cpsat(cells, n - b, b)
            bad += int(sat) != r['sat']
            cc.append(conf)
            cd.append(r['conf'])
            tt.append(sec)
            if not r['sat']:
                inv_c.append(conf)
                inv_d.append(r['conf'])
        line = (f'n = {n}, b = {b}: досок {len(win)}, расхождений ответов {bad}; медиана конфликтов CaDiCaL '
                f'{st.median(cd)}, CP-SAT {st.median(cc)}; на невидимых ({len(inv_c)}): CaDiCaL {st.median(inv_d)}, '
                f'CP-SAT {st.median(inv_c)}; время CP-SAT: медиана {st.median(tt):.3f} с, наибольшее {max(tt):.2f} с')
        print(line, flush=True)
        out.append(line)
    open(OUT, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
