# The queens ladder: from simple to complex (17 Dec 2026)

The author's idea: take a simple problem and make it harder step by step, to see at which step the difficulty
appears. This does not replace a reduction (a reduction proves hardness; the ladder shows where it begins); it is
a way to find the right place. All instances are written in one "candidates–elements" form (the module
`lib/cform.py`). The predictions were recorded before the first run: `PREDICTIONS.md` (commit 3c20c68).

**Refinement of 18 Dec.** The second pass (the section at the end of this file) corrected the main conclusion of
the first. "The difficulty appears with the second diagonal" holds for boards with randomly blocked squares. If
whole diagonals are blocked instead of squares, the rung with one diagonal is already hard.

## Rungs

The problem is the same on all rungs: place n pieces on an n × n board, one in each row and each column.

| rung | a candidate (square) consists of | what is known |
|---|---|---|
| d = 2, rooks | row, column | class P: matching (A1 of the paper) |
| d = 3, rooks and one diagonal | row, column, diagonal r − c | the complexity of this family is not known to us |
| d = 4, queens | row, column, both diagonals | NP-complete with blocked squares and for completion (Gent, Jefferson, Nightingale, 2017, from the abstract) |

Two axes of difficulty: **blocked squares** (each square is allowed with probability p) and **completion** (k
pieces already stand). For each instance: the answer (CaDiCaL), the local check L1, counting (a linear program),
the number of search steps of `xc`.

## Axis 1: blocked squares, n = 12, 16, 20, 100 instances per point

| d | instances without a solution | of them rejected by L1 | by counting | seen by no check | largest number of xc steps (n = 12 / 16 / 20) |
|---|---|---|---|---|---|
| 2 | 957 | 956 | 1 | **0** | 35 / 29 / 29 |
| 3 | 1197 | 1128 | 51 | **18** (1.5%) | 63 / 232 / 276 |
| 4 | 1869 | 1264 | 194 | **411** (22%) | 501 / 1053 / 3149 |

- For d = 2 counting is exact: on all 3300 instances the linear program is feasible if and only if a solution
  exists (this is a theorem; the check agreed).
- The threshold in p (about half of the instances have a solution) grows with d: for n = 20 about 0.19 for rooks,
  0.22 with one diagonal, 0.32 for queens.
- At the threshold for d = 4 the layer "seen by no check" is most of the unsolvable instances: for n = 20,
  p = 0.30 it is 57 of 70.

## Growth with the board size at the threshold (added after the first run), 60 instances each

| d | n | threshold p | without a solution: total / seen by no check | median xc steps at the threshold | largest number of steps | largest number of CaDiCaL conflicts |
|---|---|---|---|---|---|---|
| 3 | 24 | 0.20 | 23 / 3 | 31 | 514 | 82 |
| 3 | 32 | 0.16 | 19 / 1 | 50 | 1521 | 231 |
| 3 | 40 | 0.12 | 39 / 5 | 21 | 1337 | 341 |
| 4 | 24 | 0.28 | 20 / 20 | 1163 | 10,863 | 3048 |
| 4 | 28 | 0.24 | 30 / 28 | 2324 | 43,369 | 9719 |
| 4 | 32 | 0.22 | 23 / 20 | 6573 | 91,921 | 15,412 |
| 4 | 36 | 0.20 | 14 / 14 | 20,542 | 165,395 | 36,742 |

For d = 4 the median number of steps at the threshold grows by a factor of two to three for every four squares of
the side; for d = 3 it does not grow. For n = 40 and d = 4 the grid in p did not reach the threshold (at p = 0.20,
59 of 60 instances have a solution), so there is no row; the largest number of steps there is 457,504. The full
table: `scaling_table.md`.

## Axis 2: completion, 60 instances per point

- d = 3: all instances can be completed for any k up to n/2 (n = 16, 24, 32).
- d = 4: for small k all can be completed; the transition "can be completed → cannot" happens at k/n about
  0.45–0.5 for n = 16, about 0.55 for n = 24, about 0.6 for n = 32 and 0.6–0.7 for n = 40. Beyond the transition
  L1 rejects almost all instances.
- The search on completion is cheap: for d = 4 at most 1439 steps, for d = 3 up to 7058 (these are solvable
  instances with an unlucky search order).

This agrees with the literature (from the abstracts): with up to n/60 queens placed, a completion always exists
(Glock, Munhá Correia, Sudakov, 2022), and the natural generator of completion instances does not give
consistently hard instances (Gent, Jefferson, Nightingale, 2017).

## Which predictions came true

All six came true. A caveat to the sixth: the comparison "completion is cheaper than blocked squares" was made
only for n = 16 (313 steps against 1053); for the other sizes there is no pair.

## What this means

1. On this ladder (randomly blocked squares; see the refinement of 18 Dec at the start of this file) the
   difficulty appears not at the step d = 2 → 3 but at the step d = 3 → 4, with the second diagonal. For d = 3
   L1 and counting still catch almost all instances without a solution, and the search does not grow up to
   n = 40. For d = 4 at the threshold no cheap check sees them, and the search grows exponentially.
2. This does not contradict the paper: there the boundary between d = 2 and d = 3 is a statement about the worst
   case for arbitrary tuples. Here the family is a special one (the diagonals are optional, there are 2n − 1 of
   them for n pieces), and random instances of size up to 40 were measured. The worst case for d = 3 on the board
   has not been studied.
3. The hard place for queens is not completion with randomly placed pieces but a board with blocked squares at
   the threshold.

## What is not here

- Proofs: everything above is measurements on random instances, sizes up to 40.
- The rung "d = 3 with mandatory diagonals" (the toroidal board): done in the second pass.
- The worst-case complexity of the family d = 3: a search was made in the second pass; no result.

## How to repeat

```
gcc -O3 -march=native -o ../lib/xc ../lib/xc.c      # optional: lib/cform.py builds the solver itself
python3 ladder.py blocked blocked.csv && python3 summarize.py blocked.csv
python3 ladder.py completion completion.csv && python3 ladder.py scaling scaling.csv && python3 ladder.py completion2 completion2.csv
```

python-sat, scipy and numpy are needed. All four runs together take about two minutes on two cores.


---

# Second pass (18 Dec 2026)

The predictions were recorded before the runs: `PREDICTIONS2.md` (commit f3dc500). Code: `ladder2.py`; summaries:
`summarize2.py`. The parameter p is the share of allowed squares. A "blind" instance: there is no solution, but
L1, counting and parity do not reject it. Medians ending in a half are rounded up.

## Rungs and what they show

| rung | what is added | what is known about the worst case | at the threshold: share of blind ones among the unsolvable | the search `xc` at the threshold |
|---|---|---|---|---|
| rooks, d = 2 | row, column | matching, P | 0 | does not grow |
| rooks and one diagonal, d = 3, squares blocked | diagonal r − c | not found (see "Literature") | 3–10% | does not grow up to n = 40 |
| between d = 3 and d = 4 | the second diagonal on a share q of the board | — | grows with q; over the whole grid for n = 20: 2 → 7 → 14 → 18 → 33% | grows with q |
| queens, d = 4, squares blocked | diagonal r + c | NP-complete (Gent, Jefferson, Nightingale, 2017) | 90–93% for n ≥ 40 | the median grows on average by a factor of 2.3 per four squares of the side (from n = 24 to n = 56), up to 1.1 million steps for n = 56 |
| **one diagonal, whole diagonals excluded** | blocking by diagonals, not by squares | not found | 26–31% | **43,607 steps for n = 16**, at the limit for n = 20 |
| queens, whole diagonals excluded | the same, both directions | NP-complete as an intermediate problem in the same work | 61–78% | 193,943 steps for n = 20 |
| torus, d = 3 | all three kinds of lines are mandatory | for arbitrary partial Latin squares a close problem is NP-complete (Zaker, 2007); for our case not found | 6 → 34% (n = 11 → 23) | grows slowly: 11 → 85 steps |
| torus, d = 4 | four kinds of lines are mandatory | not found | 65–100% | grows fast: 46 → 13,749 steps (n = 13 → 23) |

Status: the measurements are random instances, the sizes are given; the facts about the worst case come from the
texts of the papers as retold by the reading tool and were not checked word for word.

## Main points

1. **One diagonal can already be hard.** If whole diagonals are excluded, the rung "rooks and one diagonal" is
   harder than queens on the same board: for n = 16 at the threshold the median is 43,607 steps against 6010 for
   queens with excluded diagonals and 125 for queens with blocked squares. The conclusion of the first pass ("the
   difficulty appears with the second diagonal") applies only to randomly blocked squares.
2. **On this rung counting works, and local solvers do not.** Of the instances without a solution, counting
   rejects 185 of 218 right away for n = 12 and 127 of 170 for n = 16. An example (n = 16, x = 0.8): counting
   rejects the instance at the root, CaDiCaL makes 774,674 conflicts, `xc` 1,661,751 steps. This is the same kind
   of difference between checks as for the pigeonhole principle and for the board without corners, but on a
   problem from the queens ladder. A guess at the cause (not checked): a tight count over the diagonals: n
   distinct diagonals are needed out of about 1.2n remaining ones.
3. **Excluded diagonals are much harder than blocked squares.** Queens, n = 20, at the threshold: a median of
   193,943 steps against 238. This agrees with the work of Gent et al., where hard instances at the threshold
   were found for this problem.
4. **There is no jump between d = 3 and d = 4, but the last step is the largest.** The share of blind ones for
   n = 20: 1.9% → 7.2% → 13.7% → 18.4% → 32.5% for q = 0, 0.25, 0.5, 0.75, 1. The threshold grows just as
   smoothly: 0.225 → 0.235 → 0.253 → 0.28 → 0.32.
5. **On the torus with two diagonals almost all instances without a solution are blind** (238 of 245 for
   n = 23), and the search grows faster than on the ordinary board: the median at the threshold is 424 → 1798 →
   13,749 steps for n = 17, 19, 23. With one diagonal on the torus the picture is intermediate: fewer than half
   are blind, but their share grows with n.
6. **The growth for queens with blocked squares continues.** The threshold keeps the form p ≈ c / n,
   c ≈ 6.8–7.3. The median number of steps at the threshold: 49,501 (n = 40), 78,390 (44), 179,804 (48),
   1,077,866 (56). For n = 56 CaDiCaL did not fit into 2 million conflicts on 5 instances of 160.
7. **Stronger checks see the blind layer, but worse and worse as n grows.** Probing with counting (fix a
   candidate, recompute the linear program, remove the candidate if it is infeasible; until a fixed point) rejects
   99% of the blind instances for n = 12, 90% for n = 16 and 75% for n = 20; the same probing with L1 rejects 88%,
   64% and 39%. Projections onto two coordinates see nothing beyond counting (checked on all 457 blind instances;
   this follows from the integrality of the bipartite matching polytope).

Tables: `torus_table.md`, `between_table.md`, `exdiag_table.md`, `scaling4_table.md`, `probe_table.md`.

## A statement about the torus for even n (proved, checked by code)

A toroidal n × n board; the pieces are placed one in each row, each column and on each diagonal (c − r) mod n.
For even n there is no placement. L1 and counting do not see this. Parity sees it if and only if n ≡ 2 (mod 4).

Proof. (1) In a placement the columns c_r form a permutation, so Σ(c_r − r) ≡ 0 (mod n). The diagonals are all
distinct, so the same sum equals 0 + 1 + … + (n − 1) = n(n − 1)/2 ≡ n/2 (mod n). For even n this is a
contradiction. (2) The fractional solution "1/n on every square" is feasible, and every line has n candidates, so
counting and L1 are blind. (3) The system modulo 2 is inconsistent when there are sets of rows, columns and
diagonals with indicators f, g, h such that f(r) + g(c) + h(c − r) = 0 for all r, c, while the total number of
chosen lines is odd. The substitutions r = c and r = 0 give f = g + h(0), h = g + g(0) + h(0) and
G(c) = G(r) + G(c − r) for G = g + g(0). Hence G is a homomorphism from the residues modulo n to the residues
modulo 2: zero or, for even n, "the parity of the number". For zero G all three indicators are constant, and 0 or
2n lines are chosen, an even number. For G = "the parity of the number" each indicator equals 1 on exactly n/2
values, 3n/2 lines in total; this is odd exactly when n ≡ 2 (mod 4). ∎

For n ≡ 0 (mod 4) there is a contradiction only modulo multiples of the largest power of two dividing n (weights r
for rows, −c for columns, d for diagonals). *Corrected on 18 Dec 2026 after the literature check: the earlier
wording "only modulo 4 and higher" is wrong for n divisible by 8 (the modulus 8 is needed there, and so on). The
exact condition: the system is inconsistent modulo m if and only if m is divisible by the largest power of two
dividing n; checked by code for n ≤ 40 and moduli 2…64.* A check modulo a prime does not find it: the exact
algebraic check is the solvability of the system in integers. Checked by code for even n from 2 to 40
(`check2.log`); the number of solutions 0 was recomputed by a search for n ≤ 12. Item (1) is known (a cyclic Latin
square of even order has no transversal); for item (3) we did not search the literature.

## Which predictions came true

| prediction | outcome |
|---|---|
| T0, the torus for even n | agrees for all n |
| T1, thresholds on the torus | 9 points of 10 within bounds; d4t for n = 11: 0.648 against the predicted 0.68–0.80 |
| T2, at least half blind on the torus | came true for d4t (65–100%); **did not come true for d3t** (6–34%); parity rejected nothing beyond L1 and counting |
| T3, growth of the search on the torus | came true: d4t by a factor of 299 from n = 13 to 23, d3t by a factor of 7 |
| E1, threshold with excluded diagonals, d = 4 | 0.867 (n = 16) and 0.906 (n = 20), within bounds; **0.705 for n = 12, below** the predicted 0.8–1.1 |
| E2, at least 20% blind | came true: 61–78% |
| E3, d = 3: threshold 0.5–0.9, at most 5% blind | the threshold came true (0.74 and 0.77); **15% and 25% blind, did not come true**; the difficulty of this rung was not expected at all |
| B1, the threshold grows with q | came true |
| B2, the share of blind ones grows with q | came true; for q = 1 and n = 20 the share is 32.5% against the predicted 15–30% |
| B3, a step of at most 12 points | came true for n = 16; **for n = 20 the last step is 14.1 points** |
| S1, threshold p ≈ c / n, c from 6.4 to 7.2 | 6.84, 7.14, 7.04 for n = 40, 44, 48; 7.25 for n = 56 (slightly above); n = 64 not finished |
| S2, growth of the median | came true for n = 48 and 56; n = 64 not finished |
| S3, CaDiCaL solves everything within 2 million conflicts | **did not come true** already for n = 56 (5 instances of 160) |
| PR0, projections | agrees |
| PR1, probing with counting | came true: 99% for n = 12, 75% for n = 20 |

The points q = 0 and q = 1 were computed on new random instances and repeat the first pass on the same grid
(n = 16 and 20, p from 0.15 to 0.45): the share of blind ones for d = 3 is 3.4% and 1.9% against 2.0% and 3.6% in
the first pass; for d = 4 it is 27.7% and 32.5% against 25.2% and 30.9%.

## Departures from the recorded order

- **Excluded diagonals.** The first attempt ran without a limit on CaDiCaL and was stopped at instance 2400 of
  5400: for d = 3, n = 20 single instances needed minutes. Its result was kept (`exdiag_first_try.csv`). The
  repetition was made with a limit of 300 thousand conflicts; if CaDiCaL hits it, the answer is taken from `xc`,
  then from the checks (a rejection by counting or by L1 proves that there is no solution), then from CP-SAT
  (20 s). Of the 4500 instances of the repeated run, CaDiCaL hit the limit on 66, and no answer was obtained on 5
  (all for d = 4, n = 20).
- **d = 3, n = 20 with excluded diagonals was not finished.** There is only the first attempt for x ≤ 0.6 (all
  600 instances are solvable; `xc` hit 2 million steps on 10 of them). The points x = 0.7–0.9 for n = 20 were not
  computed: by estimate this is more than an hour.
- **Growth for d = 4, n = 64 was not finished.** The run was stopped after 82 instances of 160: on the hard
  instances CaDiCaL with a limit of 2 million conflicts worked for several minutes each. The points c = 6.0 and
  c = 6.5 were computed in full (0 and 1 instances of 40 have a solution, so the threshold is above 6.5); the file
  is `scaling4_n64_partial.csv`. The predictions S1 and S2 for n = 64 remain unchecked.
- The limits in the other runs are as recorded in advance.

## Literature (from the texts as retold by the reading tool and from the abstracts)

- Gent, Jefferson, Nightingale (JAIR 59, 2017): the completion of a placement of queens is NP-complete and
  #P-complete (Theorem 37); the board with blocked squares likewise (Corollary 38); the problem with excluded
  diagonals of both directions is NP-complete as an intermediate problem of the reduction. Random instances: for
  excluded diagonals the threshold is near d/n = 1, sizes up to n = 21. The work says nothing about the variant
  with one direction of diagonals.
- The worst-case complexity of the rung d = 3 (rooks and one diagonal; on the torus, a transversal of a cyclic
  Latin square with blocked squares): **not found**. Queries: "semi-queens completion complexity", "deciding
  whether a Latin square has a transversal NP-complete; rainbow perfect matching properly edge-coloured
  bipartite graph", the OEIS page A006717. Close results: Zaker (Discrete Applied Mathematics, 2007): for a
  partial Latin square in which every row and column has two filled squares and every symbol occurs twice, the
  question of a transversal of size k is NP-complete; Le, Pfender (2014): the problem of the largest rainbow
  matching is hard to approximate already on paths with a proper edge colouring. Our case is a special colouring
  (the colour of an edge is a diagonal); its hardness does not follow from these results.
- The numbers of solutions on the torus (OEIS A006717 and A007705) agree with our own search for n ≤ 11 (d = 3)
  and n ≤ 13 (d = 4).

## What the second pass does not have

- Proofs of hardness: everything above, except the statement about the torus, is measurements.
- An explanation of why excluded diagonals are so hard for the search at d = 3; the guess in item 2 was not
  checked.
- The points d = 3, n = 20 for x ≥ 0.7 (see above) and sizes larger than n = 23 on the torus.
- Samples of 200 instances and confidence intervals (a requirement of milestone 4 of the earlier work plan).

## How to repeat the second pass

```
python3 ladder2.py check
python3 ladder2.py torus torus.csv && python3 summarize2.py torus.csv
python3 ladder2.py between between.csv && python3 summarize2.py between.csv
for n in 12 16; do python3 ladder2.py exdiag exdiag_n$n.csv $n; done
python3 ladder2.py exdiag exdiag_n20_d4.csv 20 4
for n in 40 44 48 56; do python3 ladder2.py scaling4 scaling4_n$n.csv $n; done      # n = 64: more than an hour
python3 ladder2.py probe probe.csv && python3 summarize2.py probe.csv
```

python-sat, scipy, numpy and ortools are needed. Time on two cores: the torus 2 minutes, the rest from a minute to
half an hour per run (n = 56: 11 minutes).


---

# Third pass (18 Dec 2026, evening): a diagonal of bounded range

The author's idea: check where exactly the diagonal becomes a problem by letting the piece attack along a diagonal
1 square away, then 2, 3 and so on up to n. The predictions were recorded before the run: `PREDICTIONS3.md`
(commit 810655b). Code: `ladder3.py`; the comparison with the predictions: `eval3.py` → `range_eval.txt`; the full
table: `range_table.md`; data: `range_n12.csv`, `range_n16.csv`, `range_n20.csv`, `range_n24.csv`.

The piece is a rook that attacks along a diagonal at most h squares away; one diagonal (c − r) or both. h = 0 is
the rook, h = n − 1 the rook with one diagonal or the queen. An n × n board, each square is allowed with
probability p. Sizes n = 12, 16, 20, 24; h = 0, 1, 2, 3, 4, 5, 6, 8, n − 1; p from 0.10 to 0.60 with step 0.025;
100 instances per point, 142,800 in total. All answers were obtained by CaDiCaL within the limit. The threshold
p* is the share of allowed squares at which half of the instances are solvable; an "invisible" instance is an
unsolvable one that neither the local check, nor counting, nor parity rejects.

## Two answers to the question "from which range does the diagonal become a problem"

1. **In the worst case, from the first square.** The problem with blocked squares is NP-complete for every fixed
   h ≥ 1, for one diagonal and for two (Theorem 4 of the paper; the construction and the check are in
   `worst_case/range_reduction.py`). Completion, on the contrary, is solved in polynomial time for every fixed h
   (Proposition 2 of the paper): it becomes hard only when the range grows together with the board.
2. **On random boards, gradually and only with two diagonals.** These are the measurements below.

## What is visible, n = 24

| h | one diagonal: threshold | one: invisible, % | two diagonals: threshold | two: invisible, % | two: median search steps |
|---|---|---|---|---|---|
| 0 | 0.168 | 0 | 0.168 | 0 | 24 |
| 1 | 0.173 | 0 | 0.177 | 0 | 7 |
| 2 | 0.173 | 0 | 0.177 | 0 | 8 |
| 3 | 0.174 | 0 | 0.173 | 2 | 24 |
| 4 | 0.173 | 0 | 0.188 | 3 | 24 |
| 5 | 0.168 | 0 | 0.191 | 11 | 25 |
| 6 | 0.182 | 0 | 0.195 | 17 | 31 |
| 8 | 0.177 | 2 | 0.213 | 56 | 41 |
| 23 (full) | 0.195 | 7 | 0.271 | 89 | 961 |

The invisible ones are counted among the unsolvable ones at the grid point nearest to the threshold. The medians
are rounded to an integer (the exact median in the last row is 960.5, see `range_eval.txt`). A median number of
steps equal to n means that a solution was found without backtracking; less than n means that at this point more
than half of the instances are unsolvable and the search detects it right away.

The share of invisible ones with two diagonals on all sizes, %:

| h | n = 12 | n = 16 | n = 20 | n = 24 |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 2 | 0 | 0 | 0 |
| 2 | 7 | 6 | 4 | 0 |
| 3 | 12 | 11 | 3 | 2 |
| 4 | 31 | 19 | 7 | 3 |
| 5 | 54 | 37 | 20 | 11 |
| 6 | 56 | 31 | 36 | 17 |
| 8 | 64 | 53 | 36 | 56 |
| n − 1 | 91 | 92 | 96 | 89 |

## Main points

1. **One square of diagonal is not visible on random boards.** For h = 1 the threshold moves by at most 0.021,
   and there are almost no invisible instances at the threshold: one of 59 for n = 12 and two diagonals, none in
   the other seven combinations of size and number of diagonals. In the whole run, of 4466 unsolvable instances
   with h = 1 all three checks let through six.
2. **One diagonal stays easy for any range.** The threshold rises by 0.03–0.06, there are at most 14% invisible
   ones, and the search does not grow (medians of 23 and 26.5 steps for n = 20 and 24 against 20 and 24 for
   rooks).
3. **With two diagonals the difficulty grows gradually.** The share of invisible ones passes 10% at h = 3 on
   12 × 12 and 16 × 16 boards and at h = 5 on 20 × 20 and 24 × 24 boards, and it becomes dominant when the range
   is comparable to the side of the board. The search grows only at full range: medians of 54.5, 126, 296 and
   960.5 steps for n = 12, 16, 20, 24.
4. **What matters is the range relative to the side of the board, not the number of squares.** The same range on
   a larger board as a rule gives a smaller share of invisible ones: the rows of the table decrease from left to
   right, except for h = 6 and h = 8, where the shares are computed from 34–61 instances and the scatter is large.
   Half of the rise of the threshold is reached at h = 5 (n = 12 and 16), at h = 8 (n = 20) and only at full range
   (n = 24).

## Which predictions came true

| No. | prediction | outcome |
|---|---|---|
| P1 | the threshold does not decrease in h (tolerance 0.02) | came true, no violations |
| P2 | one diagonal: the rise of the threshold is at most 0.06 for n = 16, 20, 24 | came true: 0.045, 0.029, 0.027 |
| P3 | two diagonals: a rise of at least 0.12 for n = 16, 20, 24; half of the rise at h from 3 to 6 (n = 16, 20) | **in part did not come true**: rises of 0.162, 0.129, 0.103, so less than 0.12 for n = 24; the middle of the rise at h = 5 (n = 16) and at h = 8 (n = 20) |
| P4 | range 1 is not visible: the threshold moves by at most 0.02, at most 5% invisible | came true, except for n = 12: a shift of 0.021 for one and for two diagonals; at most 2% invisible |
| P5 | invisible ones at full range and n = 20: two diagonals at least 25%, one at most 8%; for two diagonals the share does not decrease in h (tolerance 7 points) | **in part did not come true**: two diagonals 96% (came true), one 13% (6 of 47, did not come true); monotone within the tolerance |
| P6 | the median number of search steps at full range: two diagonals at least 5 times more than for rooks (n = 20, 24); one at most 3 times more | came true: 14.8 and 40 times; 1.15 and 1.1 times |
| P7 | for h = 0 counting rejects all unsolvable instances; for h = 1 there will be an unsolvable instance that passes counting | came true: 0 of 2095; 1 of 2185 (one diagonal) and 5 of 2281 (two) |
| T1 | the number of placements on the empty board for h = 1: OEIS A000255 (one diagonal) and A002464 (two) | came true for n ≤ 11 (the prediction said n ≤ 12; n = 12 was not computed); for A000255 the index is shifted by one |
| E1 | completion for h = 1, one diagonal, n ≤ 10: placements that cannot be completed exist only for at most 5 free rows | came true: the largest number of free rows is 3 (checked up to n = 11) |

## Small experiments

- The number of placements T(n, h) on the empty board for n ≤ 11: `range_counts/counts_range_1.txt` (one diagonal)
  and `counts_range_2.txt` (two). The first step from the rook takes away the most: for n = 11 after it 40% of the
  placements remain for one diagonal and 13% for two.
- Completion, a full search over the admissible partial placements (`worst_case/complete_range_h*_d*.txt`). The
  largest number of free rows for which there is still a placement that cannot be completed: h = 1, one diagonal:
  3 for n from 7 to 11; h = 2 and 3, one diagonal: 4 and 5 for n = 10; two diagonals: 5, 6 and 6 for h = 1, 2, 3
  and n = 10. The general bound of Proposition 2 (64h + 1 and 128h + 1 free rows) is much coarser.

## Addition: numbers of placements and the work of the search up to n = 14 (evening of 18 Dec 2026)

At the author's request we computed how the number of placements on the empty board changes with the range on
boards from 4 × 4 to 14 × 14, and measured the work of the search. The results went into Section 5 of the paper and
Section S3.4 of the Supplement. The working plots and the scripts that build them have been next to the data since
20 Dec 2026, in `../range_counts/plots/`.

| file | what it shows |
|---|---|
| `range_solutions.png` | the number of placements T(n, h) for n = 4…14, one and two diagonals |
| `range_counts.png` | by what factor a diagonal of range h reduces the number of placements compared with rooks |
| `range_share.png` | the share of the effect of the diagonal reached by range h |
| `range_steps.png` | by what factor each further square of range reduces the number of placements |
| `range_time.png`, `range_growth.png` | the number of nodes of the backtracking search and its growth with the board size (n ≤ 13) |

Scripts: `range_counts_plot.py` (the first four plots) and `range_time_plot.py` (the last two). The figures of the
paper are built by `paper/figures/make_figures.py`.

## Checks of the builder

`python3 ladder3.py check`: the numbers of placements on empty boards n = 4…7 agree with the known sequences
(A000255 with a shift, A002464, A099152, A000170); 400 random boards agree with a search; 100 boards of full range
agree with the builder of the second pass.

## What the third pass does not have

- Sizes larger than n = 24 and ranges between 8 and n − 1: from these data one cannot say at which share h/n the
  share of invisible ones passes one half on large boards.
- Confidence intervals: 100 instances per point; the shares at the threshold are computed from 34–64 unsolvable
  instances.
- The problems of completion and of excluded diagonals with bounded range on random boards.

## How to repeat the third pass

```
python3 ladder3.py check
for n in 12 16 20 24; do python3 ladder3.py range range_n$n.csv $n; done     # about 25 minutes on two cores
python3 ladder3.py summary range_n12.csv range_n16.csv range_n20.csv range_n24.csv > range_table.md
python3 eval3.py range_n12.csv range_n16.csv range_n20.csv range_n24.csv > range_eval.txt
```
