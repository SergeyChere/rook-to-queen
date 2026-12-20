# How to recompute the armies of rooks and bishops

This file explains how to recompute on your own all numbers of Section 7 of the paper and of Sections S1.2 and
S6 of the Supplement: the reduction of Theorem 5 and its checks, the count of armies on the empty board, the
formula for one bishop, the experiments on random boards. One program does everything, `armies/recompute.py`. It
builds the C programs, computes everything again into a separate folder `armies/recheck/` and compares every
number with the files of the archive. It does not change the files of the archive.

Checked on a clean copy of the repository: Ubuntu 24.04, Python 3.13, gcc 13.3, 2 cores.

## 1. What is needed

- Linux or macOS, a C compiler with OpenMP (gcc) and Python 3.11 or newer.
- On macOS the standard compiler does not support OpenMP: install gcc (`brew install gcc`) and run with
  `CC=gcc-14` before the command (the number is the one brew installed).
- About 5 MB on disk.

## 2. Installation

```
git clone https://github.com/SergeyChere/rook-to-queen
cd rook-to-queen
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

`requirements.txt` lists the versions on which the data of the archive were computed. If pip cannot find them
(on an older Python), install the packages without versions:
`pip install python-sat ortools scipy numpy matplotlib sympy`. The answers do not depend on the versions; the
numbers of solver conflicts may differ (see Section 4).

## 3. Running

First the quick check, then everything else:

```
python3 armies/recompute.py quick      # about a minute
python3 armies/recompute.py all        # everything, about 45 minutes on 2 cores
```

`all` is the stages `quick`, `counts`, `random` and `big` in a row; they can also be run one at a time.

| stage | what it recomputes | where in the paper | time on 2 cores |
|---|---|---|---|
| `quick` | the reduction of Theorem 5 and the algorithm of Proposition 4; the empty board for n ≤ 9 by two programs; semi-bishops for n ≤ 8; bishops of range h for n = 6; one series of random boards (n = 12); the tables of the paper against the data of the archive | Table S3, the start of Tables S14–S16 | 1 min |
| `counts` | the empty board for n ≤ 11 (`armies.c`), the search over squares for n ≤ 8 (`brute.c`), semi-bishops for n ≤ 10, bishops of range h for n = 6, 7, 8, the checks against the OEIS, the formula for one bishop | Section 7.3, Proposition 5, Tables S14–S16, Fig. S2 | 25 min |
| `random` | random boards n = 12, 16, 20, 24: bishops and semi-bishops, comparison with the CP-SAT solver, one bishop against rooks alone | Section 7.4, Tables S17, S18, Fig. S3 | 10 min |
| `big` | random boards n = 28 and 32 | Section S6.5 | 10 min |
| `compare` | only the comparison of what has already been computed | — | seconds |

Parameters: `--threads N`, how many cores to use (all by default); `--out FOLDER`, where to write
(`armies/recheck` by default). The C programs compute on all cores, and the single-threaded search and the
experiments on random boards are started several at a time, so with more cores everything goes faster.

## 4. How to read the result

The program prints every command it runs and, after each comparison, a line with a tag. At the end it prints the
result and appends it to `armies/recheck/report.txt`.

- `[agree]`: the recomputed numbers agree with the archive to the last digit.
- `[DISCREPANCY]`: an exact number does not agree: a count table, an answer on a random board, the outcome of a
  check, a threshold or the log of the check of the reduction. This is an error: send `report.txt` and the file
  named in the line.
- `[differs]`: the answers agree, but the number of solver conflicts is different. This happens with other
  versions of python-sat (the CaDiCaL 1.5.3 solver) or OR-Tools; the conclusions do not change, but your medians
  in Tables S17 and S18 will be different.
- `[not computed]`: this stage has not been run yet.

Exit code 0 means that there are no discrepancies.

One known difference from the archive is not checked. In the archive the pairs (n, b) = (20, 1) and (24, 2) were
computed before the second change of the order of the checks (described in `random/run.py` and in Section S6.5):
then the solver was also called on boards that counting rejects, and six such boards exhausted the conflict
limit. Now the solver is not called on them, so the column `limit` of the recomputed summary will have zeros
there. The answers, the thresholds and the numbers of conflicts on the boards that pass both checks do not depend
on this and are compared.

## 5. If interrupted

Ctrl+C can be pressed at any time: the finished files stay in `armies/recheck/`, and the same command continues
from where it stopped. To start over, delete the folder `armies/recheck/`.

## 6. Separate programs by hand

If you want to run the programs one at a time rather than through `recompute.py`:

| what | command (from the root of the repository) | what to compare with |
|---|---|---|
| count on the empty board | `gcc -O3 -march=native -fopenmp -o armies_bin armies/count/armies.c && ./armies_bin 8 > a8.txt` | the lines `T` and `W` of the file `armies/count/results/armies_8.txt` |
| search over squares | `gcc -O2 -o brute_bin armies/count/brute.c && ./brute_bin 7` | `armies/count/results/brute_7.txt` |
| semi-bishops | `gcc -O3 -march=native -fopenmp -o semi_bin armies/count/semi.c && ./semi_bin 8` | `armies/count/results_semi/semi_8.txt` |
| bishops of range h | `gcc -O2 -o range_bin armies/count/brute_range.c && ./range_bin 7 2 3 1` (n, directions, h, slice only) | `armies/count/results_range/range_n7_d2_h3.txt` |
| checks of the tables | `python3 armies/count/analyze.py FOLDER` and `python3 armies/count/analyze_weak.py FOLDER` | the line "All checks passed." |
| one bishop | `python3 armies/count/one_bishop.py` | `armies/count/results/one_bishop.txt` |
| reduction of Theorem 5 | `python3 worst_case/army_reduction.py verify LOG` | `worst_case/army_verify.log` |
| random boards | `python3 armies/random/run.py FOLDER 2 12,16,20,24` (for semi-bishops add `one_dir`), then `python3 armies/random/summarize.py FOLDER SUMMARY.csv` | `armies/random/data/`, `armies/random/summary.csv` |
| CP-SAT on the same boards | `python3 armies/random/cpsat_compare.py FOLDER 12,16,20,24 FILE` | `armies/random/cpsat_compare.txt` |
| one bishop against rooks | `python3 armies/random/compare_b0_b1.py FOLDER` | `armies/random/compare_b0_b1.txt` |

The boards are given by their size, the share of open squares and their number, and they come out the same on
any machine.

## 7. New counts that are not in the paper

- **The 12 × 12 board.** `armies/recheck/bin/armies 12 > armies_12.txt` (the program appears after the stage
  `counts` or `quick`). By estimate about 2.5 hours on 2 cores, about 40 minutes on 8. Checks: put the file into
  the folder with the other tables and run `python3 armies/count/analyze.py FOLDER`.
- **OEIS search by terms.** The site does not allow automatic search; the series for a search by hand are listed
  in `armies/RESULTS.md`, Section 4.

## 8. The rest of the paper (queens)

- The reductions of Theorems 2–4: `python3 worst_case/reduction.py verify | diff - worst_case/verify.log` and
  the same for `range_reduction.py` and `range_verify.log` (seconds); an empty output of `diff` means that the
  logs agree (`worst_case/README.md`).
- The count of A099152 and of the numbers T(n, h): `a099152/README.md` and `range_counts/README.md` (quick
  checks: `python3 a099152/check.py` and `python3 range_counts/check.py`).
- The measurements on random boards (the ladders): the commands are at the end of the sections of
  `random_boards/LADDER.md`.
