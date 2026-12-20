#!/usr/bin/env python3
"""Сверка частичных сумм a(24): журнал программы Meta AI (log_n24.txt) против ../../results/result_24.txt."""
import os, re
H = os.path.dirname(os.path.abspath(__file__))
m = {}
for l in open(os.path.join(H, 'log_n24.txt')):
    r = re.match(r'join j=(\d+) s=(\d+) partial=(\d+)', l)
    if r: m.setdefault((int(r[1]), int(r[2])), set()).add(int(r[3]))
o = {}
for l in open(os.path.join(H, '..', '..', 'results', 'result_24.txt')):
    if l.startswith('SUM'):
        p = l.split(); o[(int(re.search(r'j=(\d+)', l)[1]), int(re.search(r's=(\d+)', l)[1]))] = int(p[3]) + int(p[4])
bad = [k for k in set(m) | set(o) if len(m.get(k, ())) != 1 or o.get(k) not in m.get(k, ())]
print('корзин: Meta AI %d, наших %d; расхождений %d' % (len(m), len(o), len(bad)))
print('сумма у Meta AI %d, у нас %d' % (sum(min(v) for v in m.values()), sum(o.values())))
raise SystemExit(1 if bad else 0)
