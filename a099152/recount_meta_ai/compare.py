"""Сверка пересчёта Meta AI с нашим счётом и с нашими прогонами той же программы.

    python3 a099152/recount_meta_ai/compare.py          (вывод сохранён в compare.txt)

Часть 1. Журналы Meta AI против наших частичных сумм. Из log_n21.txt, log_n22.txt, log_n23.txt берутся
строки «join j=… s=… partial=…». При перезапусках строки повторяются; проверяется, что повторы дают одно
значение и что сумма частичных сумм равна a(n) из a099152/b099152.txt. Для n = 22 и 23 каждая частичная
сумма сравнивается с суммой двух чисел строки «SUM j=… s=… …» нашего файла a099152/results/result_n.txt
(расстановки без фигуры на главной диагонали и с фигурой): ключ (j, s) у обеих программ один и тот же.

Часть 2. Наши прогоны этой же программы против её журналов: check_n22_full.log (n = 22 целиком) и
check_n23_first_layers.log (первые 200 секунд счёта n = 23). Сравниваются строки слоёв (число корзин и
состояний), строки крупных корзин и частичные суммы; время и порядок строк не сравниваются.
"""
import os
import re
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
COUNT = os.path.dirname(HERE)

A = {}
for line in open(os.path.join(COUNT, 'b099152.txt')):
    if line.strip() and not line.startswith('#'):
        n, v = line.split()[:2]
        A[int(n)] = int(v)


def read(name):
    return open(os.path.join(HERE, name), encoding='utf-8').read()


def joins(text):
    seen = defaultdict(set)
    for j, s, v in re.findall(r'^join j=(\d+) s=(\d+) partial=(\d+) ', text, re.M):
        seen[(int(j), int(s))].add(int(v))
    return seen


def strip_lines(text, pattern):
    """Строки, подходящие под образец, без времени в конце; повторы убираются."""
    out = []
    for line in text.splitlines():
        if re.match(pattern, line):
            out.append(re.sub(r',? [\d.]+s$', '', line.strip()))
    return sorted(set(out))


bad = 0
print('Часть 1. Журналы Meta AI против a099152/results/result_n.txt')
for n in (21, 22, 23):
    seen = joins(read('log_n%d.txt' % n))
    conflict = [k for k, v in seen.items() if len(v) > 1]
    part = {k: next(iter(v)) for k, v in seen.items()}
    total = sum(part.values())
    results = sorted(set(int(x) for x in re.findall(r'RESULT n=%d a\(n\)=(\d+)' % n, read('log_n%d.txt' % n))))
    ok = not conflict and total == A[n] and results == [A[n]]
    bad += not ok
    print('n = %d: корзин %d, повторов с разными значениями %d; сумма частичных %s a(%d); RESULT в журнале %s'
          % (n, len(part), len(conflict), 'равна' if total == A[n] else 'НЕ РАВНА', n, results))
    path = os.path.join(COUNT, 'results', 'result_%d.txt' % n)
    if not os.path.exists(path):
        print('        наших частичных сумм для n = %d в репозитории нет' % n)
        continue
    ours = defaultdict(int)
    for j, s, x, y in re.findall(r'^SUM j=(\d+) s=(\d+) (\d+) (\d+)', open(path).read(), re.M):
        ours[(int(j), int(s))] += int(x) + int(y)
    ours = {k: v for k, v in ours.items() if v}
    theirs = {k: v for k, v in part.items() if v}
    same = sum(1 for k in ours if theirs.get(k) == ours[k])
    differ = len(set(ours) | set(theirs)) - same
    bad += differ > 0
    print('        наших ненулевых частичных сумм %d, их %d; совпали %d, различаются или есть только у одной стороны %d'
          % (len(ours), len(theirs), same, differ))

print()
print('Часть 2. Наши прогоны программы sqcount_indep.c против её журналов')
for mine, theirs, n in (('check_n22_full.log', 'log_n22.txt', 22), ('check_n23_first_layers.log', 'log_n23.txt', 23)):
    a, b = read(mine), read(theirs)
    for what, pat in (('строки слоёв', r'layer d=\d+ done'), ('крупные корзины', r'\s*d=\d+ bucket j='),
                      ('частичные суммы', r'join j=')):
        x, y = strip_lines(a, pat), set(strip_lines(b, pat))
        miss = [line for line in x if line not in y]
        bad += len(miss) > 0
        print('n = %d, %s: в нашем прогоне %d, все есть в журнале Meta AI: %s'
              % (n, what, len(x), 'да' if not miss else 'НЕТ, расходятся %d' % len(miss)))
    m = re.search(r'RESULT n=%d a\(n\)=(\d+)' % n, a)
    if m:
        ok = int(m.group(1)) == A[n]
        bad += not ok
        print('n = %d: итог нашего прогона %s %s a(%d)' % (n, m.group(1), 'равен' if ok else 'НЕ РАВЕН', n))
    else:
        layers = strip_lines(a, r'layer d=\d+ done')
        last = min(layers, key=lambda s: int(re.search(r'd=(\d+)', s).group(1)))
        print('n = %d: прогон остановлен по времени; последний законченный слой: %s' % (n, last))

print()
print('расхождений: %d' % bad)
