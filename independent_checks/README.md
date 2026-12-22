# Independent checks: programs written from the text of the paper

These are the programs written for the second recheck of the paper (21–22 December 2026, report:
[`../notes/RECHECK.md`](../notes/RECHECK.md), Section 5) and the logs of their runs. Claude (an AI model by Anthropic)
wrote them **only from the text of the paper**: from the definitions of Section 2, the constructions of
Appendices A, B and D, and the numbers stated in Sections 1.2, 5 and 6. They use no program of the other folders.
The only things they read from the repository are the stored data they are compared with
(`range_counts/range_all.txt`, `a099152/b099152.txt`, `armies/count/results/analysis.md`).

Claude also took part in writing the paper and the original programs. This is therefore a second pass by the same
participant, not an independent review, and a misreading of the text could be common to both passes. What the
programs can catch are errors in the constructions as they are written, in the numbers, and in the programs of
the repository.

## How to run

```
independent_checks/run_all.sh quick        # about 10 seconds
independent_checks/run_all.sh full         # about 1.5 minutes (the armies are counted up to n = 8)
ARMY_N=9 independent_checks/run_all.sh full    # also the armies for n = 9: about 6 more minutes on one core
```

Needs gcc, Python 3 and the package `ortools` (`pip install -r requirements.txt`, from the repository root).
Every step writes a log to `logs/<mode>/`, and `summary.txt` of that folder lists the steps. The exit status is 0
when every step ended as expected. The logs in `logs/full/` come from one run of
`ARMY_N=9 independent_checks/run_all.sh full` on 22 December 2026 (8 minutes 11 seconds, the steps run one after
another; the count of armies for n = 9 took 388 seconds of it); `logs/quick/` is not tracked.

## What each program does, and what the full run gave

| program | what it checks | result |
|---|---|---|
| `reductions/indep_reductions.py lemmas` | Lemma 3 (the set 2pi + (i² mod p) has distinct differences) for all primes 3 ≤ p < 60; Lemma 5 (the filling) on 300 random sets of parameters | all claims hold |
| `reductions/indep_reductions.py T4` | Theorem 4 with Lemmas 2 and 6–8: a random instance of the problem CPM (matching with conflict pairs) is solved by brute force, turned into the board of the text, and the board is solved by a generic search for a placement of rooks of range h = 1, 2, 3 (one and two directions); the two answers are compared | 3000 instances with each of 3 seeds: 0 discrepancies |
| `… T2` | Theorem 2 (blocked squares, semi-queens) with Lemmas 2–5 | 300 instances with each of 3 seeds: 0; boards with a side up to 70,509 |
| `… T3E` | Theorem 3, Problem E (excluded diagonals on a sub-board) | 800 instances with each of 3 seeds: 0; boards with a side up to 23,506 |
| `… T3C` | Theorem 3, Problem C (completion of a partial placement) | 200 instances with each of 3 seeds: 0; boards with a side up to 164,583 |
| `armies/indep_army.py` | Theorem 5: a random formula becomes the board of Appendix D; a generic CP-SAT model of the rules of an army (not using the construction) decides whether an army exists; the answer is compared with satisfiability | 400 formulas (282 satisfiable, 118 not): no wrong answer with three or with two ballast squares per clause square (the paper uses three), for one and for two directions of the bishop; 23 wrong "yes" answers with one ballast square and 103 with none |
| `armies/army_count.c`, `armies/compare_army.py` | the numbers M(n, b) of armies of n − b rooks and b bishops on the empty board, counted from the rules of the pieces | n = 2, …, 9: every row is identical to the row stored in `armies/count/results/analysis.md` |
| `counts/brute_T.c`, `counts/compare_T.py` | T(n, h) by brute force from the definition, for n ≤ 12, one and two diagonals, every h | 156 values equal `range_counts/range_all.txt`; the full-range rows also equal A099152 (b-file, n = 2–12), A000170 (n = 1–12) and A002464 (n = 1–11) |
| `numbers/check_numbers.py` | recomputes the numerical statements of Sections 1.2, 5 and 6 from the data files and prints them next to the values of the text | compared with the text by eye (not automatically): all agree; the one ambiguous sentence of Section 5 was reworded (see `RECHECK.md`) |

## Sensitivity: constructions broken on purpose

The variable `INDEP_MUT` breaks a construction deliberately, to show what the tests can and cannot see
(`run_all.sh` runs all four):

| `INDEP_MUT` | change | outcome |
|---|---|---|
| `M1` | Theorem 4 with M = h + 1 instead of h + 2 | wrong answers: 18, 42 and 54 discrepancies on 400 instances with seeds 1, 2, 3 |
| `PATH1` | the path of Lemma 2 instead of the path of twice the length of Lemma 6 | the layout stops on an assertion of its own; `reductions/explain_path1.py` shows that this happens on 28 of the first 400 instances, and that on every one of them edges of different conflict pairs share a row or a column. The run stops at the first such instance, so the answers on the others are not measured |
| `NOSIDON` | Theorem 2 with the rows 2x instead of a Sidon set | the check of Lemma 4 stops on an assertion (two edges on one diagonal that are not a pair) |
| `SQUARE` | Theorem 2 with the rows 2x² (distinct differences only for very small sets) | **not detected**: 0 discrepancies on 300 instances |

The last row is the limit of this kind of test: the source instances are tiny (at most four vertices on a side), and
an error that shows only on larger instances is not seen.

## What these checks do not show

- They do not replace a proof read by a person. The proofs of the paper have not been independently refereed.
- The generic solvers use only the definitions of the problems (rows, columns, diagonals), not the constructions,
  but the definitions and the paper were read by the same participant.
- The source instances of the reductions are tiny, and the brute force of T(n, h) stops at n = 12 (the repository
  goes up to n = 23), the count of armies at n = 9 (the repository up to n = 11).
- The values a(23) and a(24) of A099152 and the values T(n, h) for n ≥ 13 are not checked by these programs.

## Files

| path | contents |
|---|---|
| `run_all.sh` | builds the C programs into `build/` (not tracked) and runs every step |
| `reductions/indep_reductions.py` | Lemmas 2–6 and the constructions of Theorems 2, 3, 4 with generic solvers and the deliberate breakages |
| `reductions/explain_path1.py` | why the breakage `PATH1` stops on an assertion |
| `armies/indep_army.py` | Theorem 5: the board of Appendix D and the CP-SAT model of the rules |
| `armies/army_count.c`, `armies/compare_army.py` | the counter of M(n, b) and the comparison with the repository rows |
| `counts/brute_T.c`, `counts/compare_T.py` | brute force of T(n, h) and the comparison with the repository tables and the OEIS values |
| `numbers/check_numbers.py` | the numerical statements of the text, recomputed |
| `logs/full/` | the logs of the run described above |
| `logs/repo_quick_checks/` | the logs of the quick checks of the repository itself (`a099152/check.py`, `range_counts/check.py`, `worst_case/*.py verify`, `random_boards/ladder3.py check`, `paper/tables.py`, `armies/recompute.py quick`), run on a fresh clone of commit `b69794e` on 21 December 2026; all passed |
