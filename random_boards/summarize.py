"""Сводка по лестнице: python3 summarize.py blocked.csv|completion.csv"""
import csv, statistics as st, sys
rows = list(csv.DictReader(open(sys.argv[1])))
mode = rows[0]['mode']
keys = []
for r in rows:
    k = (r['d'], r['n'], r['par'])
    if k not in keys:
        keys.append(k)
print('| d | n | %s | есть решение | без решения: L1 | счёт | только перебор | xc: медиана шагов | xc: максимум | CaDiCaL: макс. конфликтов |'
      % ('p' if mode == 'blocked' else 'расставлено k'))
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
    mx = ('>%d (лимит %d)' % (max(nodes), lim)) if lim else str(max(nodes))
    print('| %s | %s | %s | %d из %d | %d | %d | %d | %d | %s | %d |' % (
        d, n, par, len(sat), len(g), l1, lp, none, st.median(nodes), mx, max(int(r['cadical_conflicts']) for r in g)))
# сверка: при d = 2 счёт точен
bad = sum(1 for r in rows if r['d'] == '2' and (r['sat'] == '1') != (r['LP'] == '1'))
if any(r['d'] == '2' for r in rows):
    print('\nd = 2: расхождений между счётом и ответом: %d из %d' % (bad, sum(r['d'] == '2' for r in rows)))
