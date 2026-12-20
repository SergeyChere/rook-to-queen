"""Проверка гипотезы о двоичных X-лучах перестановок (Bebeacua–Mansour–Postnikov–Severini 2005;
Nordh 2008, 2017) и следствия из неё для задачи «исключённые диагонали одного направления на всей доске».

Гипотеза (Nordh 2017, Conjecture 3, эквивалентная форма): числа a_1 < ... < a_n из [1, 2n-1] — множество
занятых диагоналей (a = c - r + n) расстановки n попарно не бьющих полуферзей на доске n x n тогда и
только тогда, когда a_1 + ... + a_k >= k^2 при всех k и a_1 + ... + a_n = n^2.

    python3 check_binary_xray_conjecture.py brute [N]          перебор при n <= N (по умолчанию 10)
    python3 check_binary_xray_conjecture.py data f1.csv ...    сверка критерия с ответами решателя
                                                               (файлы random_boards/exdiag_*.csv, ступень 3)

Это собственная проверка, а не результат из литературы.
"""
import csv
import random
import sys


def realised_sets(n):
    res, used_col, used_d, cur = set(), [False] * n, [False] * (2 * n), []
    count = 0

    def rec(r):
        nonlocal count
        if r == n:
            count += 1
            res.add(tuple(sorted(cur)))
            return
        for c in range(n):
            a = c - r + n
            if used_col[c] or used_d[a]:
                continue
            used_col[c] = used_d[a] = True
            cur.append(a)
            rec(r + 1)
            cur.pop()
            used_col[c] = used_d[a] = False

    rec(0)
    return res, count


def conjectured_sets(n):
    res = set()

    def rec(k, last, s, cur):
        if k == n:
            if s == n * n:
                res.add(tuple(cur))
            return
        for a in range(last + 1, 2 * n):
            s2 = s + a
            if s2 < (k + 1) ** 2:
                continue
            if s2 > n * n:
                break
            cur.append(a)
            rec(k + 1, a, s2, cur)
            cur.pop()

    rec(0, 0, 0, [])
    return res


def dp_feasible(n, allowed):
    """Есть ли a_1 < ... < a_n среди allowed с частичными суммами >= k^2 и полной суммой n^2. O(n^4)."""
    states = [set() for _ in range(n + 1)]
    states[0].add(0)
    for a in sorted(allowed):
        for k in range(n - 1, -1, -1):
            need = (k + 1) ** 2
            for s in states[k]:
                if need <= s + a <= n * n:
                    states[k + 1].add(s + a)
    return n * n in states[n]


def main():
    if sys.argv[1] == 'brute':
        top = int(sys.argv[2]) if len(sys.argv) > 2 else 10
        for n in range(1, top + 1):
            real, count = realised_sets(n)
            conj = conjectured_sets(n)
            print(n, 'расстановок', count, 'двоичных X-лучей', len(real), 'по гипотезе', len(conj),
                  'совпали' if real == conj else 'РАСХОЖДЕНИЕ')
    else:
        seen, mism = set(), 0
        for path in sys.argv[2:]:
            with open(path) as f:
                for row in csv.DictReader(f):
                    if row['mode'] != 'exdiag' or row['rung'] != '3' or row['sat'] not in ('0', '1'):
                        continue
                    n, par, extra, seed = int(row['n']), row['par'], row['extra'], int(row['seed'])
                    key = (n, par, extra, seed)
                    if key in seen:
                        continue
                    seen.add(key)
                    rng = random.Random('%s-%s-%d-%s-%s-%d' % ('exdiag', 3, n, par, extra, seed))
                    lines = [('D', i) for i in range(-(n - 1), n)]
                    ex = {d for _, d in rng.sample(lines, round(float(par) * n))}
                    allowed = [d + n for d in range(-(n - 1), n) if d not in ex]
                    if dp_feasible(n, allowed) != (row['sat'] == '1'):
                        mism += 1
                        print('РАСХОЖДЕНИЕ', key)
        print('экземпляров', len(seen), 'расхождений', mism)


if __name__ == '__main__':
    main()
