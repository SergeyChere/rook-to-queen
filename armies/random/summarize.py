"""Summary of the random boards: thresholds, the share of invisible boards, the work of the solver.

  python3 summarize.py [folder=data] [summary file=summary.csv]
The window at the threshold is the points of the fine grid within 0.01 of the threshold p*. The number of solver conflicts is taken over
the boards of the window that passed both cheap checks (solvable and invisible).
"""
import csv
import os
import statistics as st
import sys

D = sys.argv[1] if len(sys.argv) > 1 else 'data'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'summary.csv'


def load(path):
    rows = []
    for r in csv.DictReader(open(path)):
        rows.append(dict(n=int(r['n']), b=int(r['b']), phase=r['phase'], p=float(r['p']), sat=int(r['sat']),
                         sep=int(r['sep']), lp=int(r['lp']) if r['lp'] != '' else None,
                         conf=int(r['conflicts']) if r['conflicts'] != '' else None,
                         lim=int(r.get('limit') or 0), open=int(r['open'])))
    return rows


def threshold(fine):
    ps = sorted(set(r['p'] for r in fine))
    fr = {p: st.mean(r['sat'] for r in fine if r['p'] == p) for p in ps}
    for lo, hi in zip(ps, ps[1:]):
        if fr[lo] < 0.5 <= fr[hi]:
            return lo + (0.5 - fr[lo]) / (fr[hi] - fr[lo]) * (hi - lo), fr
    return None, fr


def summary(rows):
    fine = [r for r in rows if r['phase'] == 'fine']
    assert all(r['sat'] in (0, 1) for r in rows), 'there are boards without an answer'
    pst, fr = threshold(fine)
    win = [r for r in fine if abs(r['p'] - pst) <= 0.0101]
    uns = [r for r in win if r['sat'] == 0]
    by_sep = sum(1 for r in uns if not r['sep'])
    by_lp = sum(1 for r in uns if r['sep'] and not r['lp'])
    inv = sum(1 for r in uns if r['sep'] and r['lp'])
    # the work of the solver: only on the boards that passed both cheap checks
    ran = [r['conf'] for r in win if r['sep'] and r['lp'] and r['conf'] is not None]
    ran_uns = [r['conf'] for r in uns if r['sep'] and r['lp'] and r['conf'] is not None]
    return dict(n=rows[0]['n'], b=rows[0]['b'], pstar=round(pst, 4), boards=len(win), unsolvable=len(uns),
                by_sep=by_sep, by_lp=by_lp, invisible=inv,
                inv_share=round(100 * inv / len(uns), 1) if uns else '',
                solver_runs=len(ran), conf_median=st.median(ran) if ran else '', conf_max=max(ran) if ran else '',
                conf_median_unsolvable=st.median(ran_uns) if ran_uns else '',
                limit=sum(r['lim'] for r in rows), open_median=st.median(r['open'] for r in win),
                boards_total=len(rows))


if __name__ == '__main__':
    files = sorted(f for f in os.listdir(D) if f.endswith('.csv'))
    res = [summary(load(os.path.join(D, f))) for f in files]
    res.sort(key=lambda s: (s['n'], s['b']))
    with open(OUT, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(res[0]))
        w.writeheader()
        w.writerows(res)
    print('| n | b | threshold p* | boards in the window | unsolvable | rejected "separately" | rejected by counting | invisible | invisible, % | median conflicts | max. conflicts |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    for s in res:
        print(f"| {s['n']} | {s['b']} | {s['pstar']:.3f} | {s['boards']} | {s['unsolvable']} | {s['by_sep']} | {s['by_lp']} | "
              f"{s['invisible']} | {s['inv_share']} | {s['conf_median']} | {s['conf_max']} |")
    print()
    print('boards in total:', sum(s['boards_total'] for s in res), '; exhausted conflict limits:', sum(s['limit'] for s in res))
