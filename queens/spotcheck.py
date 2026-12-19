"""Независимая сверка чисел из отчёта второго прохода (LADDER.md) прямо по файлам результатов
(без summarize2.py).  python3 spotcheck.py   (запускать из папки queens)
Сверка чисел о цепочках из прежней работы убрана 18.12.2026 вместе с её данными."""
import csv
import statistics as st


def rd(f):
    return list(csv.DictReader(open(f, newline='')))


def sel(rows, **kw):
    return [r for r in rows if all(str(r[k]) == str(v) for k, v in kw.items())]


def blind(r):
    return r['sat'] == '0' and r['L1'] != 'dead' and r['LP'] == '1' and r['parity_ok'] == '1'


def xmed(rows):
    return st.median(int(r['xc_nodes']) for r in rows)


OK = [True]


def chk(name, got, want):
    good = got == want
    OK[0] &= good
    print(('совпало    ' if good else 'НЕ СОВПАЛО ') + '| %s: %s (в отчёте %s)' % (name, got, want))


e12, e16, e20 = rd('exdiag_n12.csv'), rd('exdiag_n16.csv'), rd('exdiag_n20_d4.csv')
bt, to = rd('between.csv'), rd('torus.csv')
chk('исключённые диагонали, d = 3, n = 16, x = 0,8: медиана xc', xmed(sel(e16, rung=3, par=0.8)), 43607)
chk('то же, d = 4, n = 16, x = 0,9', xmed(sel(e16, rung=4, par=0.9)), 6010)
chk('между, n = 16, q = 1, p = 0,4: медиана xc', xmed(sel(bt, n=16, extra=1.0, par=0.4)), 124.5)
for rows, n, want in ((e12, 12, (218, 185)), (e16, 16, (170, 127))):
    u = [r for r in sel(rows, rung=3) if r['sat'] == '0']
    chk('d = 3, n = %d: без решения / отвергает счёт' % n, (len(u), sum(r['L1'] != 'dead' and r['LP'] == '0' for r in u)), want)
chk('исключённые диагонали, d = 4, n = 20, x = 0,9: медиана xc', xmed(sel(e20, par=0.9)), 193942.5)
chk('между, n = 20, q = 1, p = 0,3: медиана xc', xmed(sel(bt, n=20, extra=1.0, par=0.3)), 237.5)
for q, w in ((0.0, 1.9), (0.25, 7.2), (0.5, 13.7), (0.75, 18.4), (1.0, 32.5)):
    g = [r for r in sel(bt, n=20, extra=q) if r['sat'] == '0']
    chk('между, n = 20, q = %g: доля слепых, %%' % q, round(100 * sum(map(blind, g)) / len(g), 1), w)
g = [r for r in sel(to, rung='d4t', n=23) if r['sat'] == '0']
chk('тор d4t, n = 23: без решения / слепые', (len(g), sum(map(blind, g))), (245, 238))
for n, pp, w in ((17, 0.5, 424), (19, 0.5, 1798), (23, 0.45, 13748.5)):
    chk('тор d4t, n = %d, p = %g: медиана xc' % (n, pp), xmed(sel(to, rung='d4t', n=n, par=pp)), w)
for n, w in ((40, 49500.5), (44, 78389.5), (48, 179803.5), (56, 1077866)):
    chk('рост d = 4, n = %d, c = 7: медиана xc' % n, xmed(sel(rd('scaling4_n%d.csv' % n), par=7.0)), w)
s56 = rd('scaling4_n56.csv')
chk('n = 56: CaDiCaL упёрся в 2 млн', sum(int(r['cadical_conflicts']) >= 2000000 for r in s56), 5)
alle = e12 + e16 + e20
chk('исключённые диагонали: CaDiCaL упёрся в 300 тыс. / ответ не получен',
    (sum(int(r['cadical_conflicts']) >= 300000 for r in alle), sum(r['sat'] == '' for r in alle)), (66, 5))
chk('проверка отвергла разрешимый экземпляр (все файлы)',
    sum(1 for r in alle + bt + to + s56 if r['sat'] == '1' and (r['L1'] == 'dead' or r['LP'] == '0' or r['parity_ok'] == '0')), 0)
pr = rd('probe.csv')
for n, w in ((12, (138, 122, 137)), (16, (168, 107, 152)), (20, (151, 59, 113))):
    g = sel(pr, n=n)
    chk('проба, n = %d: слепых / отвергает проба с L1 / со счётом' % n,
        (len(g), sum(r['L1_probe'] == 'refuted' for r in g), sum(r['LP_probe'] == 'refuted' for r in g)), w)
chk('проба: проекции допустимы у всех', all(r['projections_ok'] == '1' for r in pr), True)

print('ИТОГ:', 'все выборочные числа совпали' if OK[0] else 'ЕСТЬ РАСХОЖДЕНИЯ')
