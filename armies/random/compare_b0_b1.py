"""One bishop against rooks alone on the same boards (Section 7.4 of the paper).

A board is given by its size, the share of open squares and its number, so the compositions b = 0 (n rooks) and b = 1
(n − 1 rooks and a bishop) share their boards. The script counts on how many common boards the answers differ.
An army with one bishop also gives a placement of n rooks (a rook can be put in place of the bishop), so
a difference is possible in one direction only: the rooks fit, but the army with one bishop does not.

  python3 compare_b0_b1.py [folder=data]
"""
import csv
import os
import sys

D = sys.argv[1] if len(sys.argv) > 1 else 'data'


def answers(path):
    return {(r['phase'], r['p'], r['idx']): int(r['sat']) for r in csv.DictReader(open(path))}


total = diff = 0
for n in (12, 16, 20, 24):
    pa, pb = os.path.join(D, f'n{n}_b0.csv'), os.path.join(D, f'n{n}_b1.csv')
    if not (os.path.exists(pa) and os.path.exists(pb)):
        continue
    a, b = answers(pa), answers(pb)
    common = sorted(set(a) & set(b))
    d = [k for k in common if a[k] != b[k]]
    total += len(common)
    diff += len(d)
    what = '; '.join(f'{ph} p = {p}, board {i}: rooks {"yes" if a[(ph, p, i)] else "no"}, '
                     f'with one bishop {"yes" if b[(ph, p, i)] else "no"}' for ph, p, i in d)
    print(f'n = {n}: common boards {len(common)}, the answers differ on {len(d)}' + (f' ({what})' if d else ''))
print(f'common boards in total {total}, the answers differ on {diff}')
