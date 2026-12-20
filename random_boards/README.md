# Random boards: measurements near the threshold

These are the measurements for Section 4 of the paper (Tables 2 and 3) and for Section S5 of the
Supplement. Each instance is taken at the *threshold*, the share of allowed squares at which about half
of the instances have a solution. Its exact answer is found and three cheap checks are run, each of
which can prove that there is no solution; an *invisible* instance is an unsolvable one that none of
them rejects. The main report is `LADDER.md`; the predictions were recorded before the runs
(`PREDICTIONS*.md`). These notes and reports are in Russian.

| series | what varies | program | data and summaries | in the paper |
|---|---|---|---|---|
| first (17 Dec 2026) | rooks → one diagonal → queens; blocked squares and completion | `ladder.py`, `summarize.py` | `blocked.csv`, `completion.csv`, `completion2.csv`, `scaling.csv` and their tables `*_table.md`; predictions in `PREDICTIONS.md` | Table 2 |
| second (18 Dec 2026) | excluded diagonals, part of the second diagonal, torus, growth for queens up to n = 56 | `ladder2.py`, `summarize2.py` | `exdiag_*.csv`, `between.csv`, `torus.csv`, `probe.csv`, `scaling4_n*.csv` and their tables; `PREDICTIONS2.md` | Table 2, Table S12 |
| third (18 Dec 2026) | diagonal range h from 0 to n − 1, n = 12–24 | `ladder3.py`, `eval3.py` | `range_n12.csv` … `range_n24.csv`, `range_table.md`, `range_eval.txt`; `PREDICTIONS3.md` | Table 3, Table S13 |

Checks: `ladder2.py check` and `ladder3.py check` test the board builder; `spotcheck.py` solves a sample
of instances again and compares the numbers of the report (log `spotcheck.log`, 20 Dec 2026).
`RUN_BIG.md` describes two long runs of the second series that were started separately.

## How to repeat

The commands are at the end of each section of `LADDER.md`. The shortest check is the board builder of
the third series:

```
python3 random_boards/ladder3.py check
```

The packages from [`../requirements.txt`](../requirements.txt) are needed; the solver `lib/xc` is
compiled on first use. The numbers of placements on the empty board and their plots are in
[`../range_counts/`](../range_counts/).
