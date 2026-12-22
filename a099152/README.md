# A099152: the new terms a(23) and a(24)

A099152(n) is the number of permutations p of {0, 1, …, n − 1} in which all differences p(i) − i are
distinct. Equivalently, it is the number of ways to place n non-attacking *semi-queens* on an n × n
board; a semi-queen attacks like a rook and also along the diagonals of one direction (c − r = const).

On 20 December 2026 the OEIS entry had the terms a(0), …, a(22) (it still had them on 22 December). This folder
gives the next two:

| n | a(n) |
|---|---|
| 23 | 2452698322587379741 |
| 24 | 38599821607389728249 |

`b099152.txt` lists n and a(n) for n = 0, …, 24 in the format of an OEIS b-file. The entry already has a b-file
for n = 0–22; how to extend it, and what to press for the edit to reach the editors, is in `OEIS_DRAFT.md`.

## Quick check

```
python3 a099152/check.py
```

In about 40 seconds on two cores it builds the programs, recomputes a(1), …, a(20) and compares them
with the OEIS terms, compares partial sums with an exhaustive enumeration, recomputes a(n) mod 4 by an
independent method, and checks the stored results of the long runs and of the second program. Every
check prints PASS or FAIL. `python3 a099152/check.py 22` runs the programs up to n = 22 (about
10 minutes in all on two cores, up to 3 GB of memory and 2.3 GB of disk).

## How the values were checked

1. **Known terms.** The program reproduces all known terms a(1), …, a(22).
2. **Exhaustive enumeration.** The program also prints partial sums: the number of placements with j
   pieces above the main diagonal whose offsets c − r add up to s, with and without a piece on the main
   diagonal. For n ≤ 12 they agree with `brute_sums.c`, which enumerates all placements.
3. **Residue mod 4.** The board has four symmetries, which gives a(n) ≡ fixT + fixR − 1 (mod 4), where
   fixT and fixR count the placements symmetric under transposition and under the half-turn.
   `sym_mod4.c`, which shares no code with the counting program, computes them; the residue agrees for
   every n ≤ 24 (`sym_mod4.txt`). For n = 23 and n = 24 it is 1.
4. **Without the symmetry reduction.** A build that stores all states instead of one per symmetric pair
   (`-DNOSYM`, twice as many states) gave the same a(23) and the same 290 partial sums
   (`results/result_23_nosym.txt`).
5. **Repeated runs.** a(23) was recomputed on the author's server with other parameters; the author
   reported the whole result file identical. a(24) was computed on the author's server on 19 December 2026 and again on
   another machine with a different split of the data on 20 December 2026: the same value, the same
   7,201,186,222 states and the same counts in every round (`results/a24_droplet.log`,
   `results/a24_recheck.log`).
6. **A second program.** At the author's request the Meta AI agent wrote its own program of the same
   method, organised differently (sorted arrays with merging instead of hash tables, no symmetry
   reduction), and ran it for n = 21–24. All its partial sums agree with ours: 252 for n = 22, 290 for
   n = 23 and 328 for n = 24 (`recount_meta_ai/`).
7. **Forecasts.** Forecasts were committed before the runs (`PREDICTIONS.md`) and held. The narrow one
   for a(24), committed in c58f238 before the result was known, gave 15.7369 ≤ a(24)/a(23) ≤ 15.7383;
   the result is 15.73770.

Not done: a recount by a different method. Checks 1–7 test the implementation and the computation; an
error in the method itself would be shared by both programs. The method is described in Section 6 of the
paper and in Section S4 of the Supplement.

## Method

The diagonals c − r are split into the upper ones (c − r ≥ 1), the main one and the lower ones. Pieces
of the upper part and pieces of the lower part never attack each other along a diagonal; they interact
only through rows and columns. Let F(R, C) be the number of admissible sets of pieces on the upper
diagonals that occupy exactly the rows R and the columns C. After transposing the board the lower part is
counted by the same function, so

    a(n) = Σ over (R, C) of  F(R, C) · [ F(C̄, R̄) + Σ over r of F(C̄ ∖ {r}, R̄ ∖ {r}) ],

where the bar is the complement and r runs over the rows outside R and C (a piece (r, r) on the main
diagonal). F is computed diagonal by diagonal from the farthest to the nearest; states with the same
(R, C) are merged, and states that cannot reach the required sum of offsets are discarded. This is the
author's ColorSplit idea ([doi:10.5281/zenodo.23901119](https://doi.org/10.5281/zenodo.23901119))
carried over from queens to one diagonal direction. Details are at the top of `sqcount.c`.

## Running the program

```
cd a099152
gcc -O3 -march=native -fopenmp -o sqcount sqcount.c
./sqcount 20 work20 2        # a(20): under a minute
./sqcount 23 work23 2 8      # a(23): about 35 minutes on two cores, 1.1 GB of memory, 10 GB of disk
./sqcount 24 work24 2 16     # a(24): about 1.5 hours on two cores, 2.2 GB of memory, 40 GB of disk
diff <(grep SUM work23/result_23.txt | sort) <(grep SUM results/result_23.txt | sort)
```

The arguments are n, a work folder, the number of threads, the number of parts into which large buckets
are split (a power of two: more parts, less memory) and, optionally, the number of records kept in memory
at once. The program writes `result_n.txt` into the work folder: a line `SUM j=… s=… A B` for every
partial sum (A without and B with a piece on the main diagonal) and the total in the last line. The
partial sums do not depend on the threads, the parts or the symmetry reduction, so any run can be compared
line by line with the stored results, as in the last command. An interrupted run continues from the last
finished round when the same command is repeated. Counters are 64-bit with an overflow check; the total is
kept in 128 bits. By our estimate a(25) would need about four times as much: some 40 billion states and
100 GB of disk.

## Files

| file | what it is |
|---|---|
| `check.py` | the quick check described above |
| `sqcount.c` | the counting program |
| `b099152.txt` | n and a(n) for n = 0, …, 24 (b-file format) |
| `results/result_22.txt`, `result_23.txt`, `result_24.txt` | all partial sums and the total for n = 22, 23, 24 |
| `results/result_23_nosym.txt` | the same for n = 23, without the symmetry reduction |
| `results/a24_droplet.log`, `results/a24_recheck.log` | per-round logs of the two runs for n = 24 |
| `results/result_24_partial.txt` | the first partial sums for n = 24 (rounds s = 78–81), kept from an early interrupted run |
| `brute_sums.c` | exhaustive enumeration printing the same partial sums (n ≤ 13) |
| `sym_mod4.c`, `sym_mod4.txt` | the residue mod 4 from symmetric placements, n ≤ 24 |
| `recount_meta_ai/` | the second program (Meta AI): its source and logs as received, and our comparison |
| `PREDICTIONS.md` | the forecasts recorded before the runs (translated from the Russian original, which is in the git history) |
| `growth_check.py`, `growth_check.txt` | agreement with the growth rate claimed in the preprint of J. Oakwood (certXiv:2612.00063, December 2026, not refereed) |
| `experiments/` | earlier experiments that led to the method |
| `droplet_run.sh` | the script that ran a(24), its residue mod 4 and the rows T(n, h) on the author's server |
| `RESULTS.md` | the full record of results, costs and checks |
| `OEIS_DRAFT.md` | the draft of the OEIS edit: its status, what to press, the lines to add, facts for the note to the editors |

Paper: Section 6 of [`../paper/Queens_P_NP_EN.pdf`](../paper/Queens_P_NP_EN.pdf); details in Section S4 of
[`../paper/Queens_P_NP_Supplement_EN.pdf`](../paper/Queens_P_NP_Supplement_EN.pdf).
