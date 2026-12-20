# Счёт армий на пустой доске

*Counting armies of rooks and bishops on the empty board (Tables S14–S16 of the Supplement): programs,
tables and checks. Notes in Russian.*

Армия — ладьи и слоны на доске n×n, никакая фигура не бьёт другую. Числа — в таблицах S14–S16 и на рис. S2
дополнительных материалов (раздел S6).

| файл | что это |
|---|---|
| `armies.c` | основная программа: перебор ладей и счёт слонов по цветам; `./armies n` |
| `brute.c` | отдельная проверка простым перебором по клеткам (n ≤ 8); `./brute n` |
| `analyze.py` | проверки (обе программы, OEIS, симметрия цветов) и разбор: `python3 analyze.py results` |
| `results/armies_N.txt` | таблицы при n = 1…11: строки `T r b_белых b_чёрных число`, `W r расстановок_ладей шагов` |
| `results/brute_N.txt` | таблицы простого перебора при n = 1…8 |
| `results/analysis.md` | полный разбор: срез, все разбиения по цветам, что помещается, время |
| `plots.py` | рабочие графики первого шага (главный срез и работа программы): `python3 plots.py results ../figures` |
| `semi.c` | ладьи и полуслоны (слон бьёт по одному направлению диагоналей); `./semi n` |
| `results_semi/semi_N.txt` | таблицы для полуслонов при n = 1…10 |
| `brute_range.c` | перебор по клеткам для слонов дальности h: `./brute_range n направлений h [1 — только срез]` |
| `results_range/` | главный срез при n = 6, 7, 8 для одного и двух направлений и всех h |
| `analyze_weak.py` | проверки и разбор для полуслонов и слонов дальности h; печатает `results_weak.md` |
| `one_bishop.py` | точная формула для одного слона (утверждение 5) и доля при больших n |

Сборка:

    gcc -O3 -march=native -fopenmp -o armies armies.c
    gcc -O2 -o brute brute.c
    gcc -O3 -march=native -fopenmp -o semi semi.c
    gcc -O2 -o brute_range brute_range.c

Клетка (0, 0) чёрная, как в OEIS A274106. Время `armies` при n = 11 — 9 минут на двух ядрах; n = 12 —
по оценке около 2,5 часа на двух ядрах (не считалось). `one_bishop.py` работает около двух минут.

Проверки: `armies` и `brute` дают одинаковые таблицы при n ≤ 8; края сверены с OEIS A002465, A274106,
A378590; край таблиц `semi` совпадает с OEIS A187235; `brute_range` при полной дальности совпадает с
`armies` и `semi` (полные таблицы при n ≤ 6, главный срез при n = 7 и 8).
