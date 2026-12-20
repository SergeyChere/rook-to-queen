"""Comparison of the predictions of PREDICTIONS3.md with the results of the third pass.  python3 eval3.py range_n12.csv …"""
import csv
import sys
from collections import defaultdict

rows = []
for fn in sys.argv[1:]:
    with open(fn) as f:
        rows += list(csv.DictReader(f))
by = defaultdict(list)
for r in rows:
    by[(int(r['n']), int(r['dirs']), int(r['h']), float(r['p']))].append(r)
ns = sorted({k[0] for k in by})


def stats(n, d, h):
    if h == 0:
        d = 1
    ps = sorted(p for (nn, dd, hh, p) in by if (nn, dd, hh) == (n, d, h))
    frac = []
    for p in ps:
        rr = [r for r in by[(n, d, h, p)] if r['sat'] != '']
        frac.append(sum(int(r['sat']) for r in rr) / max(1, len(rr)))
    thr = None
    for i in range(len(ps) - 1):
        if frac[i] < 0.5 <= frac[i + 1]:
            thr = ps[i] + (0.5 - frac[i]) / (frac[i + 1] - frac[i]) * (ps[i + 1] - ps[i])
            break
    near = min(ps, key=lambda p: abs(p - thr))
    rr = by[(n, d, h, near)]
    uns = [r for r in rr if r['sat'] == '0']
    blind = [r for r in uns if r['L1'] != 'dead' and r['LP'] == '1' and r['parity_ok'] == '1']
    nodes = sorted(int(r['xc_nodes']) for r in rr)
    med = nodes[len(nodes) // 2] if len(nodes) % 2 else (nodes[len(nodes) // 2 - 1] + nodes[len(nodes) // 2]) / 2
    return thr, near, len(uns), len(blind), med


def hs(n):
    return sorted({k[2] for k in by if k[0] == n})


print('Instances in total:', len(rows), ' no answer:', sum(r['sat'] == '' for r in rows))
print('Source of the answer:', dict((s, sum(r['answer_from'] == s for r in rows)) for s in sorted({r['answer_from'] for r in rows})))
print()
print('P1 (the threshold does not decrease in h, tolerance 0.02):')
for n in ns:
    for d in (1, 2):
        t = [stats(n, d, h)[0] for h in hs(n)]
        viol = [(hs(n)[i], hs(n)[i + 1], round(t[i] - t[i + 1], 3)) for i in range(len(t) - 1) if t[i + 1] < t[i] - 0.02]
        print('  n=%d directions %d: thresholds %s  violations: %s' % (n, d, ' '.join('%.3f' % x for x in t), viol or 'none'))
print('P2 (one direction: the rise of the threshold is at most 0.06):', ['n=%d: %.3f' % (n, stats(n, 1, n - 1)[0] - stats(n, 1, 0)[0]) for n in ns])
print('P3 (two directions: the rise is at least 0.12; half of the rise at h from 3 to 6):')
for n in ns:
    t0, tf = stats(n, 1, 0)[0], stats(n, 2, n - 1)[0]
    mid = (t0 + tf) / 2
    hmid = next(h for h in hs(n) if stats(n, 2, h)[0] >= mid)
    print('  n=%d: rise %.3f, middle %.3f reached at h = %d' % (n, tf - t0, mid, hmid))
print('P4 (range 1: |p*(1) - p*(0)| <= 0.02; at most 5% invisible):')
for n in ns:
    for d in (1, 2):
        s1 = stats(n, d, 1)
        print('  n=%d directions %d: difference %.3f, invisible %d of %d' % (n, d, s1[0] - stats(n, 1, 0)[0], s1[3], s1[2]))
print('P5 (share of invisible instances at the threshold):')
for n in ns:
    for d in (1, 2):
        print('  n=%d directions %d: %s' % (n, d, ' '.join('h=%s: %d/%d' % ('full' if h == n - 1 else h, stats(n, d, h)[3], stats(n, d, h)[2]) for h in hs(n))))
print('P6 (median number of search steps at the threshold):')
for n in ns:
    print('  n=%d: rooks %s; one direction, full %s; two directions, full %s' % (n, stats(n, 1, 0)[4], stats(n, 1, n - 1)[4], stats(n, 2, n - 1)[4]))
print('P7 (counting): unsolvable instances that pass the linear program:')
for h in (0, 1):
    for d in (1, 2):
        if h == 0 and d == 2:
            continue
        rr = [r for r in rows if int(r['h']) == h and int(r['dirs']) == d and r['sat'] == '0']
        print('  h=%d directions %d: %d of %d unsolvable' % (h, d, sum(r['LP'] == '1' and r['L1'] != 'dead' for r in rr), len(rr)))
