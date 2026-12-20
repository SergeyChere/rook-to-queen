"""Summary of the ladder: python3 summarize.py blocked.csv|completion.csv"""
import csv, statistics as st, sys
rows = list(csv.DictReader(open(sys.argv[1])))
mode = rows[0]['mode']
keys = []
for r in rows:
    k = (r['d'], r['n'], r['par'])
    if k not in keys:
        keys.append(k)
print('| d | n | %s | solvable | unsolvable: L1 | counting | search only | xc: median steps | xc: maximum | CaDiCaL: max. conflicts |'
      % ('p' if mode == 'blocked' else 'placed k'))
print('|---|---|---|---|---|---|---|---|---|---|')
for d, n, par in keys:
    g = [r for r in rows if (r['d'], r['n'], r['par']) == (d, n, par)]
    sat = [r for r in g if r['sat'] == '1']
    uns = [r for r in g if r['sat'] == '0']
    l1 = sum(r['L1'] == 'dead' for r in uns)
    lp = sum(r['L1'] != 'dead' and r['LP'] == '0' for r in uns)
    none = len(uns) - l1 - lp
    nodes = [int(r['xc_nodes']) for r in g]
    lim = sum(r['xc_status'] == 'LIMIT' for r in g)
    mx = ('>%d (limit %d)' % (max(nodes), lim)) if lim else str(max(nodes))
    print('| %s | %s | %s | %d of %d | %d | %d | %d | %d | %s | %d |' % (
        d, n, par, len(sat), len(g), l1, lp, none, st.median(nodes), mx, max(int(r['cadical_conflicts']) for r in g)))
# check: at d = 2 counting is exact
bad = sum(1 for r in rows if r['d'] == '2' and (r['sat'] == '1') != (r['LP'] == '1'))
if any(r['d'] == '2' for r in rows):
    print('\nd = 2: discrepancies between counting and the answer: %d of %d' % (bad, sum(r['d'] == '2' for r in rows)))
