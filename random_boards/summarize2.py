"""Summary of the second pass: python3 summarize2.py file.csv [more.csv ...]  (a Markdown table and summary numbers)"""
import csv
import statistics as st
import sys


def num(x):
    return str(int(x)) if x == int(x) else '%.1f' % x


def load(paths):
    rows = []
    for p in paths:
        rows += list(csv.DictReader(open(p, newline='')))
    return rows


def stats(g):
    sat = [r for r in g if r['sat'] == '1']
    uns = [r for r in g if r['sat'] == '0']
    unk = len(g) - len(sat) - len(uns)
    l1 = sum(r['L1'] == 'dead' for r in uns)
    lp = sum(r['L1'] != 'dead' and r['LP'] == '0' for r in uns)
    par = sum(r['L1'] != 'dead' and r['LP'] == '1' and r['parity_ok'] == '0' for r in uns)
    blind = len(uns) - l1 - lp - par
    nodes = [int(r['xc_nodes']) for r in g]
    conf = [int(r['cadical_conflicts']) for r in g]
    lim = sum(r['xc_status'] == 'LIMIT' for r in g)
    return dict(n=len(g), sat=len(sat), uns=len(uns), unk=unk, l1=l1, lp=lp, par=par, blind=blind,
                xmed=st.median(nodes), xmax=max(nodes), lim=lim, cmed=st.median(conf), cmax=max(conf))


def cross(points):
    """The threshold: where the share of solvable instances crosses 1/2 (linear interpolation over the grid). points: [(par, share)]."""
    for (a, fa), (b, fb) in zip(points, points[1:]):
        if (fa - 0.5) * (fb - 0.5) <= 0 and fa != fb:
            return a + (0.5 - fa) * (b - a) / (fb - fa)
    return None


def probe(rows):
    print('| n | blind instances | projections on two coordinates admissible | probing with L1 rejects | probing with counting rejects | median xc steps | median xc steps of those not rejected by probing with counting |')
    print('|---|---|---|---|---|---|---|')
    for n in sorted({int(r['n']) for r in rows}):
        g = [r for r in rows if int(r['n']) == n]
        a = sum(r['L1_probe'] == 'refuted' for r in g)
        b = sum(r['LP_probe'] == 'refuted' for r in g)
        rest = [int(r['xc_nodes']) for r in g if r['LP_probe'] != 'refuted']
        print('| %d | %d | %d | %d (%.0f %%) | %d (%.0f %%) | %s | %s |' % (
            n, len(g), sum(r['projections_ok'] == '1' for r in g), a, 100 * a / len(g), b, 100 * b / len(g),
            num(st.median(int(r['xc_nodes']) for r in g)), num(st.median(rest)) if rest else '—'))
    worse = sum(1 for r in rows if r['L1_probe'] == 'refuted' and r['LP_probe'] != 'refuted')
    print('\nInstances rejected by probing with L1 but not by probing with counting: %d (must be 0).' % worse)


def main():
    rows = load(sys.argv[1:])
    if 'L1_probe' in rows[0]:
        return probe(rows)
    mode = rows[0]['mode']
    par_name = {'torus': 'p', 'exdiag': 'x', 'between': 'p', 'scaling4': 'c = p·n'}[mode]
    groups = {}
    for r in rows:
        groups.setdefault((r['rung'], int(r['n']), float(r['extra']), float(r['par'])), []).append(r)
    print('| rung | n |%s %s | solvable | unsolvable | no answer | rejected by L1 | counting | parity | blind | xc: median steps | xc: maximum (at the limit) | CaDiCaL: median / maximum conflicts |'
          % (' q |' if mode == 'between' else '', par_name))
    print('|---|---|%s---|---|---|---|---|---|---|---|---|---|---|' % ('---|' if mode == 'between' else ''))
    S = {}
    for k in sorted(groups, key=lambda k: (str(k[0]), k[1], k[2], k[3])):
        s = S[k] = stats(groups[k])
        print('| %s | %d |%s %g | %d of %d | %d | %d | %d | %d | %d | %d | %s | %d (%d) | %s / %d |' % (
            k[0], k[1], (' %g |' % k[2]) if mode == 'between' else '', k[3], s['sat'], s['n'], s['uns'], s['unk'],
            s['l1'], s['lp'], s['par'], s['blind'], num(s['xmed']), s['xmax'], s['lim'], num(s['cmed']), s['cmax']))
    # summary numbers by series (rung, n, q)
    print('\nSummary by series:\n')
    print('| rung | n |%s threshold | unsolvable in total | L1 | counting | parity | blind | share of blind | at the threshold: unsolvable / blind | median xc steps at the threshold | maximum steps | at the xc limit | no answer |'
          % (' q |' if mode == 'between' else ''))
    print('|---|---|%s---|---|---|---|---|---|---|---|---|---|---|---|' % ('---|' if mode == 'between' else ''))
    series = sorted({k[:3] for k in S}, key=lambda k: (str(k[0]), k[1], k[2]))
    for sk in series:
        ks = sorted(k for k in S if k[:3] == sk)
        pts = [(k[3], S[k]['sat'] / max(1, S[k]['sat'] + S[k]['uns'])) for k in ks]
        thr = cross(pts)
        tot = {f: sum(S[k][f] for k in ks) for f in ('uns', 'l1', 'lp', 'par', 'blind', 'lim', 'unk')}
        near = sorted(ks, key=lambda k: abs(k[3] - thr))[:2] if thr is not None else []
        nu, nb = sum(S[k]['uns'] for k in near), sum(S[k]['blind'] for k in near)
        k0 = min(ks, key=lambda k: abs(k[3] - thr)) if thr is not None else None
        print('| %s | %d |%s %s | %d | %d | %d | %d | %d | %s | %s | %s | %d | %d | %d |' % (
            sk[0], sk[1], (' %g |' % sk[2]) if mode == 'between' else '', ('%.3g' % thr) if thr is not None else 'outside the grid',
            tot['uns'], tot['l1'], tot['lp'], tot['par'], tot['blind'],
            ('%.1f %%' % (100 * tot['blind'] / tot['uns'])) if tot['uns'] else '—',
            ('%d / %d' % (nu, nb)) if near else '—',
            ('%s (at %s = %g)' % (num(S[k0]['xmed']), par_name, k0[3])) if k0 else '-',
            max(S[k]['xmax'] for k in ks), tot['lim'], tot['unk']))
    bad = sum(1 for r in rows if r['sat'] == '1' and (r['L1'] == 'dead' or r['LP'] == '0' or r['parity_ok'] == '0'))
    print('\nInstances in total: %d. A check rejected a solvable instance: %d times.' % (len(rows), bad))
    if 'answer_from' in rows[0]:
        src = {}
        for r in rows:
            src[r['answer_from']] = src.get(r['answer_from'], 0) + 1
        print('Source of the answer:', ', '.join('%s: %d' % kv for kv in sorted(src.items())))


if __name__ == '__main__':
    main()
