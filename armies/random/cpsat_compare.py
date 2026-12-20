"""The same boards near the threshold (the "half" composition), another solver: CP-SAT with linear relaxation.

Computed after the main experiment, without predictions: to check whether the growth of the number of conflicts
of CaDiCaL is explained by the encoding of the conditions "at least r rooks and b bishops".

  python3 cpsat_compare.py [folder=data] [sizes=12,16,20,24] [file=cpsat_compare.txt]
"""
import csv
import os
import statistics as st
import sys
import time

D = sys.argv[1] if len(sys.argv) > 1 else 'data'
SIZES = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [12, 16, 20, 24]
OUT = sys.argv[3] if len(sys.argv) > 3 else 'cpsat_compare.txt'
sys.argv = sys.argv[:1]           # the modules run and summarize read their arguments on import

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
import army as A  # noqa: E402
import run        # noqa: E402  (the board generator)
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
        line = (f'n = {n}, b = {b}: boards {len(win)}, discrepancies in the answers {bad}; median CaDiCaL conflicts '
                f'{st.median(cd)}, CP-SAT {st.median(cc)}; on the invisible ones ({len(inv_c)}): CaDiCaL {st.median(inv_d)}, '
                f'CP-SAT {st.median(inv_c)}; CP-SAT time: median {st.median(tt):.3f} s, largest {max(tt):.2f} s')
        print(line, flush=True)
        out.append(line)
    open(OUT, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
