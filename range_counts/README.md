# T(n, h): rooks whose diagonal attack reaches h squares

A *rook with a diagonal of range h* attacks along its row and its column and, along a diagonal, only the
squares at distance at most h. T(n, h) is the number of ways to place n such pieces on the empty n × n
board so that no two attack each other. With one diagonal direction (c − r = const) these are the
permutations p of {0, …, n − 1} with p(i + t) − p(i) ≠ t for 1 ≤ t ≤ h; with two directions also
p(i + t) − p(i) ≠ −t. For h = 0 the piece is a rook (T = n!); for h ≥ n − 1 it is a semi-queen
(A099152, see [`../a099152/`](../a099152/)) or a queen (A000170).

## The values

`range_all.txt` holds all computed values, one per line: directions, n, h, T(n, h). It has every h for
n ≤ 14 and the rows h = 2, 3, 4 up to n = 23, 19 and 17, 244 values in all.

| row | computed for | in the OEIS (search by terms, 18 December 2026) |
|---|---|---|
| one diagonal, h = 1 | n ≤ 14 | A000255, shifted: T(n, 1) = D(n) + D(n − 1) |
| two diagonals, h = 1 | n ≤ 14 | A002464 (Hertzsprung's problem) |
| one diagonal, h = 2 | n ≤ 23 | not found; n ≤ 16 is in the book of V. Kotesovec, *Non-attacking chess pieces*, 6th ed., 2013, p. 647, and all 16 values agree; n = 17–23 are new |
| two diagonals, h = 2 | n ≤ 23 | A396796; all values agree |
| one diagonal, h = 3 | n ≤ 19 | not found |
| two diagonals, h = 3 | n ≤ 19 | not found |
| one diagonal, h = 4 | n ≤ 17 | not found |
| two diagonals, h = 4 | n ≤ 17 | not found |

Rows with h ≥ 5 were not looked up. The folder and README of each of the five new entries, the checks, and the
program that repeats the search by terms (to be run on the author's computer) are in [`../oeis/`](../oeis/);
`OEIS_DRAFT.md` is the earlier combined draft.

## Quick check

```
python3 range_counts/check.py
```

In about half a minute it compares `range_all.txt` with the OEIS wherever the row is known (h = 0, 1, the
row A396796, full range), recomputes all values for n ≤ 11 by exhaustive search and the rows h ≤ 4 for
n = 12–14 by the dynamic program, compares the drafts in `OEIS_DRAFT.md` with `range_all.txt` and reads
the logs of the second check. Every check prints PASS or FAIL.

## How the values were checked

- n ≤ 11: an exhaustive search (`counts_range.c`) and a dynamic program over rows (`counts_range_dp.c`)
  give the same values.
- n = 12–14: the dynamic program agrees with a separately written backtracking count (`time_range.c`).
- n ≥ 15: computed with `counts_range_dp.c` on the author's server (`results/range_droplet/`). On
  20 December 2026 every value of `range_all.txt` was recomputed by newly written programs (`recheck/`):
  `trange.c` (hash tables) exactly for n ≤ 14 and modulo 2⁶⁴ for n = 15–22, and `trange_dense.c` (dense
  arrays) exactly for the whole row h = 2 up to n = 23. No discrepancies.
- Independent sources agree where they exist: A396796 (two diagonals, h = 2, all n ≤ 23) and the book of
  Kotesovec (one diagonal, h = 2, n ≤ 16).

For n ≥ 15 all programs follow one scheme, a dynamic program over rows whose state is the set of used
columns together with the columns of the last h rows. Their agreement checks the implementations, not the
scheme. The comparison with A396796 caught a bug in the first version of `counts_range_dp.c` (for n ≥ 16
column 15 coincided with the marker "none"); it was fixed, the values for n ≤ 14 were not affected, and
every value for n ≥ 15 was recomputed by the programs of `recheck/`.

## Running the programs

```
cd range_counts
gcc -O3 -march=native -o counts_range_dp counts_range_dp.c
./counts_range_dp 4 14 2 2 2              # two diagonals, h = 2, n = 4..14: compare with A396796
./run_range_local.sh 1 2 15 17            # one diagonal, h = 2, n = 15..17, into out_range/
python3 range_tools.py check out_range/*.txt   # compare with the OEIS and with range_all.txt
python3 recheck/check_range.py small      # the second check for n <= 14: about 9 minutes
python3 recheck/check_dense.py            # the row h = 2 up to n = 23: about 4 minutes, 3.2 GB of memory
```

`counts_range_dp` takes nmin, nmax, the number of directions and optionally hmin, hmax and a buffer size
in millions of records. It is single-threaded and exact (128-bit counters); the state key limits it to
n ≤ 30 and, for n ≥ 16, to n + 5h ≤ 64. For two diagonals and h = 2 it needed 2.9 GB and 6 minutes at n = 21, and the
memory roughly doubles with every step of n. `recheck/trange_dense.c` handles the row h = 2 more cheaply:
n = 23 in a minute with 3.2 GB, n = 24 with about 6.5 GB.

## Files

| file | what it is |
|---|---|
| `check.py` | the quick check described above |
| `range_all.txt` | all values T(n, h) |
| `OEIS_DRAFT.md` | the earlier combined draft of the five new OEIS entries (not submitted); the entries meant for submission are in [`../oeis/`](../oeis/) |
| `counts_range.c`, `counts_range_1.txt`, `counts_range_2.txt` | exhaustive search, n ≤ 11, one and two diagonals |
| `counts_range_dp.c`, `counts_range_dp_1.txt`, `counts_range_dp_2.txt` | the dynamic program, n ≤ 14 |
| `time_range.c`, `time_range.txt`, `time_range_n14.txt` | a second backtracking count: solutions, nodes and time for every h |
| `run_range_local.sh` | runs one row for a range of n (used for n ≥ 15) |
| `results/range_droplet/` | the rows for n ≥ 15 from the author's server, with logs |
| `results/range_d2_h2_n15-21.txt` | an earlier run of the row A396796 for n = 15–21 |
| `range_tools.py` | compares output with the OEIS and with `range_all.txt`, collects `range_all.txt`, prints DATA lines and b-files |
| `recheck/` | the second check by newly written programs, with logs |
| `pair_count.py`, `pair_count.txt` | the effect of the diagonal and the count of pairs of squares behind the 90% observation |
| `mc_limit.py`, `mc_limit.txt` | a Monte Carlo check of the limits T(n, h)/n! → e^(−h) and e^(−2h) (Proposition 3) |
| `guess_recurrence.py`, `guess_recurrence.txt` | a search for linear recurrences; none found for h = 2, 3 with the available terms |
| `plots/` | working plots of T(n, h) and of the backtracking work, n ≤ 14 |

Paper: Section 5 of [`../paper/Queens_P_NP_EN.pdf`](../paper/Queens_P_NP_EN.pdf); details in Section S3 of
[`../paper/Queens_P_NP_Supplement_EN.pdf`](../paper/Queens_P_NP_Supplement_EN.pdf).
