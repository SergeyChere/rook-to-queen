#!/usr/bin/env python3
"""Третья проверка строки h = 2 (одна и две диагонали) программой trange_dense.c: плотные массивы вместо
хеш-таблиц, точное значение по двум остаткам (по модулю 2^64 и по модулю 2^64 - 59).

    python3 check_dense.py           все n от 3 до 23 из ../range_all.txt: около 4 минут на одном ядре,
                                     до 3,2 ГБ памяти (при n = 23)
    python3 check_dense.py 20        только n <= 20

Код выхода 0 — расхождений нет.
"""
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 23
exe = os.path.join(HERE, 'trange_dense')
subprocess.run([os.environ.get('CC', 'gcc'), '-O3', '-march=native', '-o', exe, os.path.join(HERE, 'trange_dense.c')], check=True)

M = 2**64 - 59
INV = pow(2**64 % M, -1, M)          # обратный к 2^64 по модулю M


def residue(n, dirs, mod):
    out = subprocess.run([exe, str(n), str(dirs), str(mod)], capture_output=True, text=True, check=True).stdout
    return int(out.split('residue=')[1].split()[0])


ok = bad = 0
t00 = time.time()
for line in open(os.path.join(HERE, '..', 'range_all.txt'), encoding='utf-8'):
    if line.startswith('#') or not line.strip():
        continue
    d, n, h, t = map(int, line.split())
    if h != 2 or n < 3 or n > nmax:
        continue
    t0 = time.time()
    r1, r2 = residue(n, d, 0), residue(n, d, 1)
    value = r1 + 2**64 * ((r2 - r1) * INV % M)        # единственное число меньше 2^64 * M с такими остатками
    good = (value == t)
    ok += good
    bad += not good
    print('%s dirs=%d n=%d h=2 T=%d [плотные массивы, точно, %.0f с]%s' % (
        'совпало    ' if good else 'РАСХОЖДЕНИЕ', d, n, t, time.time() - t0, '' if good else ' получено %d' % value), flush=True)
print('ИТОГ: совпало %d, расхождений %d, время %.0f с' % (ok, bad, time.time() - t00), flush=True)
sys.exit(1 if bad else 0)
