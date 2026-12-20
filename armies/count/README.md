# Counting armies on the empty board

An army is a set of rooks and bishops on an n×n board in which no piece attacks another. The numbers are
in Tables S14–S16 and in Fig. S2 of the Supplement (Section S6).

| file | what it is |
|---|---|
| `armies.c` | the main program: search over the rooks and counting of the bishops by colour; `./armies n` |
| `brute.c` | a separate check by plain search over squares (n ≤ 8); `./brute n` |
| `analyze.py` | checks (both programs, OEIS, colour symmetry) and analysis: `python3 analyze.py results` |
| `results/armies_N.txt` | tables for n = 1…11: lines `T r b_white b_black count`, `W r rook_placements steps` |
| `results/brute_N.txt` | tables of the plain search for n = 1…8 |
| `results/analysis.md` | the full analysis: the slice, all splits by colour, what fits, running time (in Russian) |
| `plots.py` | working plots of the first step (the main slice and the work of the program): `python3 plots.py results ../figures` |
| `semi.c` | rooks and semi-bishops (a bishop that attacks along one diagonal direction); `./semi n` |
| `results_semi/semi_N.txt` | tables for semi-bishops for n = 1…10 |
| `brute_range.c` | search over squares for bishops of range h: `./brute_range n directions h [1 = slice only]` |
| `results_range/` | the main slice for n = 6, 7, 8, for one and two directions and every h |
| `analyze_weak.py` | checks and analysis for semi-bishops and bishops of range h; prints `results_weak.md` |
| `one_bishop.py` | the exact formula for one bishop (Proposition 5) and the share for large n |

Build:

    gcc -O3 -march=native -fopenmp -o armies armies.c
    gcc -O2 -o brute brute.c
    gcc -O3 -march=native -fopenmp -o semi semi.c
    gcc -O2 -o brute_range brute_range.c

The square (0, 0) is black, as in OEIS A274106. `armies` takes 9 minutes for n = 11 on two cores; n = 12
would take about 2.5 hours on two cores by our estimate (not computed). `one_bishop.py` runs for about
two minutes.

Checks: `armies` and `brute` give identical tables for n ≤ 8; the edges were compared with OEIS A002465,
A274106, A378590; the edge of the `semi` tables agrees with OEIS A187235; `brute_range` at full range
agrees with `armies` and `semi` (full tables for n ≤ 6, the main slice for n = 7 and 8).
