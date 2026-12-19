"""Один слон против одних ладей на одних и тех же досках (раздел 7.4 статьи, пункт 1).

Доска задаётся размером, долей открытых клеток и номером, поэтому у составов b = 0 (n ладей) и b = 1
(n − 1 ладья и слон) доски общие. Скрипт считает, на скольких общих досках ответы различаются.
Армия с одним слоном даёт и расстановку n ладей (на место слона можно поставить ладью), поэтому
различие возможно только в одну сторону: ладьи помещаются, а армия с одним слоном — нет.

  python3 compare_b0_b1.py [папка=data]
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
    what = '; '.join(f'{ph} p = {p}, доска {i}: ладьи {"есть" if a[(ph, p, i)] else "нет"}, '
                     f'с одним слоном {"есть" if b[(ph, p, i)] else "нет"}' for ph, p, i in d)
    print(f'n = {n}: общих досок {len(common)}, ответы различаются на {len(d)}' + (f' ({what})' if d else ''))
print(f'всего общих досок {total}, ответы различаются на {diff}')
