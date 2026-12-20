# Случайные доски: измерения у порога

*Measurements on random boards near the threshold (Section 4 of the paper, Tables 2 and 3; Section S5
of the Supplement): three series with the programs, all data and the predictions recorded before the
runs. Notes in Russian; the main report is `LADDER.md`.*

Здесь — измерения к разделу 4 статьи (таблицы 2 и 3) и к разделу S5 дополнительных материалов. Каждый
экземпляр берётся у *порога* — доли разрешённых клеток, при которой решение есть примерно у половины
экземпляров. Для него находится точный ответ и запускаются три дешёвые проверки, которые могут доказать,
что решения нет; *невидимый* экземпляр — неразрешимый, который ни одна из них не отвергает. Главный
отчёт — `LADDER.md`, предсказания записаны до прогонов (`PREDICTIONS*.md`).

| серия | что меняется | программа | данные и сводки | в статье |
|---|---|---|---|---|
| первая (17.12.2026) | ладьи → одна диагональ → ферзи; запрещённые клетки и достройка | `ladder.py`, `summarize.py` | `blocked.csv`, `completion.csv`, `completion2.csv`, `scaling.csv` и таблицы `*_table.md` к ним; предсказания — `PREDICTIONS.md` | таблица 2 |
| вторая (18.12.2026) | исключённые диагонали, часть второй диагонали, тор, рост у ферзей до n = 56 | `ladder2.py`, `summarize2.py` | `exdiag_*.csv`, `between.csv`, `torus.csv`, `probe.csv`, `scaling4_n*.csv` и таблицы к ним; `PREDICTIONS2.md` | таблица 2, таблица S12 |
| третья (18.12.2026) | дальность диагонали h от 0 до n − 1, n = 12–24 | `ladder3.py`, `eval3.py` | `range_n12.csv` … `range_n24.csv`, `range_table.md`, `range_eval.txt`; `PREDICTIONS3.md` | таблица 3, таблица S13 |

Сверки: `ladder2.py check` и `ladder3.py check` проверяют построитель досок, `spotcheck.py` заново решает
выборку экземпляров и сверяет числа отчёта (журнал `spotcheck.log`, 20.12.2026). `RUN_BIG.md` — два
долгих прогона второй серии, которые запускались отдельно.

## Как повторить

Команды — в конце каждого раздела `LADDER.md`. Самая короткая проверка — построитель досок третьей серии:

```
python3 random_boards/ladder3.py check
```

Нужны пакеты из [`../requirements.txt`](../requirements.txt); решатель `lib/xc` собирается сам при первом
запуске. Числа расстановок на пустой доске и их графики лежат в [`../range_counts/`](../range_counts/).
