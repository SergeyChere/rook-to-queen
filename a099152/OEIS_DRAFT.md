# Черновик правки записи OEIS A099152 (не отправлено)

Правку вносит автор со своей учётной записи OEIS. На 20.12.2026 в записи 23 члена, n = 0…22; последний,
a(22), добавлен 05.12.2026. Автор решил подать новые члены до выкладки статьи на Zenodo, со ссылкой на
репозиторий.

Что сказать прямо: оба члена посчитаны двумя отдельно написанными программами одного метода, все
частичные суммы совпали; пересчёта другим методом нет. В OEIS спрашивают, как получены члены, и ошибочный
член в записи хуже отсутствующего. Все проверки перечислены в `README.md` этой папки, быстрая проверка —
`python3 a099152/check.py`.

## Что вносится

Поле DATA — дописать в конец (длина строки DATA после правки — 253 знака, обычный предел OEIS — около 260):

```
, 2452698322587379741, 38599821607389728249
```

Поле EXTENSIONS — добавить строку (дата — день отправки):

```
a(23)-a(24) from _Sergii Cherepanov_, Dec 20 2026
```

Поле LINKS — ссылка на папку репозитория. Репозиторий переименован 20.12.2026 (было `test`, стало `rook-to-queen`); надёжнее ссылаться на конкретный коммит или метку (tag), чтобы ссылка всегда вела на ту версию,
по которой проверяли:

```
Sergii Cherepanov, <a href="https://github.com/SergeyChere/rook-to-queen/tree/main/a099152">Program, partial sums and checks for a(23)-a(24)</a>, 2026.
```

Ключевое слово `more` остаётся. Таблица `b099152.txt` (n = 0…24 в формате b-файла) — по желанию: при 25
членах b-файл обычно не нужен.

Асимптотика. В записи на 20.12.2026 нет ни формулы, ни асимптотики. Препринт Oakwood (certXiv:2612.00063,
12.12.2026) заявляет показатель роста 0,65545318586834…; он не рецензирован. В правку мы его не вносим: это
чужой и пока не проверенный результат. В пояснении для редакторов о нём одна фраза (`growth_check.txt`).

## Пояснение для редакторов (на английском)

```
a(23) and a(24) were computed by a transfer method over the diagonals c - r. The diagonals above the
main one, the main diagonal and the diagonals below it are counted separately and joined on
complementary sets of rows and columns; states with the same sets of occupied rows and columns are
merged. The program reproduces a(1)-a(22).

Checks: (1) partial sums against an exhaustive enumeration for n <= 12; (2) a(n) mod 4 from an
independent count of the placements symmetric under transposition and under the half-turn,
a(n) == fixT + fixR - 1 (mod 4), for all n <= 24; (3) a(23) recomputed without the symmetry reduction,
and a(24) computed twice on different machines, with identical partial sums; (4) a separately written
program of the same method (sorted arrays instead of hash tables, no symmetry reduction) gave the same
290 partial sums for n = 23 and the same 328 for n = 24. A recount by a different method has not been
done. The ratios a(23)/a(22) = 15.08235 and a(24)/a(23) = 15.73770 agree with the growth rate claimed in
J. Oakwood's preprint certXiv:2612.00063 (not refereed).

The program, all partial sums, the logs and a one-command check (python3 a099152/check.py) are in the
repository linked above.
```
