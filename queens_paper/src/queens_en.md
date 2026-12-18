---
title: "Queens between P and NP-completeness: where hardness appears"
subtitle: "Draft, 18 December 2026"
author: "Sergii Cherepanov"
lang: en
---

**Abstract.** The n-queens problem is often cited as an NP-hard problem, although in its usual form
(place n queens on an empty board) it is solved by an explicit formula. Its variants with additional
input are NP-complete: blocked squares, completion of a partial placement, excluded diagonals (Gent,
Jefferson, Nightingale, 2017). For rooks the same variants are in P: they are perfect matching in a
bipartite graph. A queen is a rook plus two diagonals. We walk from rooks to queens step by step —
rooks, rooks with one diagonal, rooks with part of the second diagonal, queens, and the toroidal
board — and for each step record what is known about its complexity, which cheap checks still work,
and how solvers behave. The main open question is the step "rooks with one diagonal". Measurements
show that with excluded diagonals it is already hard for backtracking and for a SAT solver, while
with randomly blocked squares it is not. Proved: on a toroidal board with one diagonal there is no
placement for even n, and the check modulo 2 detects this exactly when n ≡ 2 (mod 4). This is a
draft: the main theorem about the one-diagonal step is not proved yet. Nothing is claimed about P
versus NP.

# 1. Introduction

## 1.1. What is known about the complexity of queens

| problem | complexity | source |
|---|---|---|
| Is there a placement of n queens on an empty n × n board | P: the answer is "yes" for n ≥ 4 | classical; explicit constructions: Hoffman, Loessi, Moore (1969), Bernhardsson (1991) |
| Construct one placement | explicit formula, O(n) time | same |
| Number of placements Q(n) | no closed formula; asymptotics known | Simkin (2021); Luria, Simkin (2021) |
| Completion: some queens already placed | NP-complete and #P-complete | Gent, Jefferson, Nightingale (2017), Theorem 37 |
| Blocked squares | NP-complete and #P-complete | same, Corollary 38 |
| Excluded diagonals (both directions) | NP-complete and #P-complete | same |
| Completion with at most n/60 queens placed | the answer is always "yes" | Glock, Munhá Correia, Sudakov (2022) |

The usual n-queens problem cannot be NP-hard unless P = NP: its input is a single number n and the
answer is known in advance. Gent and co-authors note that it is often wrongly called NP-hard. So the
question "where does NP-completeness appear" makes sense only for problems with additional input —
blocked squares, a partial placement or excluded diagonals. This paper is about those.

## 1.2. The question

A queen attacks along its row, its column and two diagonals. Remove the diagonals and we get rooks,
and all three problems with restrictions become easy. The question: **at which step between rooks and
queens does NP-completeness appear?** Is one diagonal enough, or are both needed?

## 1.3. What this draft contains

1. The problems for all steps written in one form (Section 2).
2. What is known for each step (Sections 3–5), with a proof for rooks.
3. A proved statement about the toroidal board with one diagonal (Section 4.3).
4. For every step, the share of unsolvable instances that cheap checks miss, and backtracking cost
   (Section 6).
5. The main open question and a plan for it (Section 7).

Statuses: "proved" — proof in the text; "from the literature" — source given (where a source was
read only through a summary, this is stated); "measured" — sizes and numbers of instances given.

# 2. Problems

## 2.1. Board, lines, allowed squares

An n × n board, squares (r, c), 0 ≤ r, c < n. Lines:

- rows r and columns c;
- diagonals of the first direction: squares with equal r − c (2n − 1 of them);
- diagonals of the second direction: squares with equal r + c (2n − 1 of them).

A set A of allowed squares is given. Choose n squares from A so that every row and every column
contains exactly one chosen square and every diagonal that counts contains at most one.

| step | lines that count | in permutations σ (σ(r) is the column in row r) |
|---|---|---|
| d = 2, rooks | rows, columns | any permutation with (r, σ(r)) ∈ A |
| d = 3, rooks and one diagonal | + diagonals r − c | all σ(r) − r distinct |
| between d = 3 and d = 4 | + some diagonals r + c | all σ(r) − r distinct; σ(r) + r distinct on the chosen diagonals |
| d = 4, queens | + diagonals r + c | all σ(r) − r and all σ(r) + r distinct |

Rows and columns are **obligatory** (exactly one piece on each); diagonals are **optional** (at most
one). The distinction matters: Section 5.2 shows that it is the optionality of the third coordinate
that makes the general problem NP-complete.

## 2.2. Three kinds of additional input

- **Blocked squares:** A is arbitrary.
- **Completion:** a partial placement without attacks is given; its lines are removed, all other
  squares are allowed.
- **Excluded diagonals:** a set of diagonals is given; all their squares are blocked.

Completion and excluded diagonals are special cases of blocked squares. So NP-completeness of
completion implies NP-completeness of blocked squares (at the same step), and a polynomial algorithm
for blocked squares gives one for the other two.

## 2.3. Toroidal board

On a torus diagonals wrap around: (c − r) mod n and (c + r) mod n, n of each direction. If all n
diagonals of a direction must be occupied, that coordinate becomes obligatory.

## 2.4. Uniform form

Every problem is an instance of "candidates and elements": a candidate is an allowed square, its
elements are the lines through it; a solution is a set of candidates with no common element covering
all obligatory elements. For rooks this is perfect matching; for queens it is the selection problem
with four coordinates (USP with d = 4).

# 3. Rooks: P

**Statement 1 (classical).** Rooks with blocked squares (and hence completion and excluded diagonals)
are solvable in polynomial time.

*Proof.* Rows form the left side, columns the right side, an allowed square is an edge. A placement
of n rooks is a perfect matching; Hopcroft–Karp finds it in O(|A|·√n). ∎

**Counting.** The number of rook placements on allowed squares is the permanent of the 0–1 matrix of
allowed squares; computing it is #P-complete (Valiant, 1979; from memory, to be checked). So for
counting, hardness already appears with rooks, while for the decision question it appears no earlier
than one diagonal. The two questions have different boundaries.

**Cheap checks.** For rooks counting (the linear program) is exact: the perfect matching polytope of
a bipartite graph is integral. Measured: on 3300 instances with blocked squares (n = 12, 16, 20) the
linear program is feasible exactly when a placement exists.

# 4. Rooks with one diagonal: the open step

## 4.1. What is known

- **Torus without restrictions:** placements are transversals of the cyclic Latin square
  L(r, c) = (c − r) mod n; there are none for even n, and their number grows superexponentially for
  odd n (literature on transversals; Eberhard, Manners, Mrazović for asymptotics; from abstracts).
- **Ordinary board, blocked squares, completion, excluded diagonals:** we found no complexity result.
  Gent and co-authors do not consider the variant with one diagonal direction.
- **Related NP-complete problems** (why they do not settle the question — Section 5.2): matching with
  conflicting pairs of edges (Itai, Rodeh, Tanimoto, 1978); transversals in partial Latin squares with
  two filled cells per row (Zaker, 2007).

## 4.2. Why this step is on the boundary

In the uniform form it is perfect matching (rows and columns) plus an optional third coordinate, the
diagonal r − c. The general problem of this kind is NP-complete (Section 5.2). On the board, however,
the third coordinate is not arbitrary: it is the difference of row and column. The question is whether
hardness survives this geometry.

## 4.3. The torus for even n

**Statement 2 (proved).** Toroidal n × n board; every row, every column and every diagonal
(c − r) mod n carries exactly one piece. For even n there is no placement. Counting and the local
check do not see this. The check modulo 2 sees it if and only if n ≡ 2 (mod 4).

*Proof.* (1) The columns c_r form a permutation, so Σ(c_r − r) ≡ 0 (mod n). The diagonals are all
different, so the same sum equals 0 + 1 + … + (n − 1) = n(n − 1)/2 ≡ n/2 (mod n) — a contradiction
for even n. (2) The fractional solution "1/n on every square" is feasible and every line has n
candidates, so counting and the local check are blind. (3) The system modulo 2 is inconsistent if and
only if there is a set of rows, columns and diagonals with indicators f, g, h such that
f(r) + g(c) + h(c − r) = 0 for all r, c and the number of chosen lines is odd. Substituting r = c and
r = 0 gives f = g + h(0), h = g + g(0) + h(0) and G(c) = G(r) + G(c − r) for G = g + g(0). So G is a
homomorphism from the integers modulo n to the integers modulo 2: zero or, for even n, the parity of
the number. In the first case all indicators are constant and 0 or 2n lines are chosen. In the second
each indicator equals 1 on exactly n/2 values, 3n/2 lines in total; this is odd exactly when
n ≡ 2 (mod 4). ∎

Part (1) is known (cyclic Latin squares of even order have no transversals); for part (3) we did not
search the literature. Checked by code for even n from 2 to 40.

# 5. Queens and the general case

## 5.1. Queens: NP-complete

From the literature (Gent, Jefferson, Nightingale, 2017; read through a summary, not checked
verbatim): queens completion is NP-complete and #P-complete (Theorem 37), by a chain of reductions
from restricted 1-in-3-SAT; blocked squares — Corollary 38; excluded diagonals of both directions —
an intermediate problem of the same chain.

## 5.2. The general problem with one optional coordinate

**Statement 3.** Let rows and columns be obligatory, let each allowed square carry a third coordinate
from an arbitrary set of values, and let each value occur at no more than two squares. The decision
question is NP-complete.

*Basis.* Itai, Rodeh, Tanimoto (1978, Theorems 1 and 2; read through a summary): perfect matching in
a bipartite graph with restrictions "take at most one edge of this pair" is NP-complete; in their
construction pairs may overlap. Subdivision lemma (proved; checked by code on 1500 instances): a
square lying in s ≥ 2 pairs can be replaced by a path of 2s − 1 squares through new rows and columns
so that pairs no longer overlap and the number of solutions is preserved.

**Comparison.** If the same third coordinate is **obligatory** (each value used exactly once) and its
values occur at most twice, the problem is polynomial: propagation of degree-one values and
2-colouring (theorem from the author's previous work; checked by code on 505,000 instances). So at
degree 2 the boundary between P and NP-completeness is whether the coordinate is obligatory.

For queens this means: at step d = 3 diagonals are optional, so the general problem of its kind is
NP-complete; hardness could only disappear because of the special geometry "value = r − c".

# 6. Measurements by step

## 6.1. Method

For each step and kind of input, random instances were generated near the threshold (where about half
have a solution). For each instance: the answer (CaDiCaL 1.5.3; if its limit is exhausted —
backtracking, then CP-SAT), the local check L1 (an element with no candidate or with one), counting
(linear program), the check modulo 2, and the number of steps of the backtracking solver `xc` (exact
cover without memory). An "invisible" instance has no solution yet passes all three checks.
Predictions were committed before the runs; those that failed are listed in `queens/LADDER.md`.

## 6.2. Summary table

| step | input | complexity | at threshold: invisible among unsolvable | median backtracking steps at threshold |
|---|---|---|---|---|
| rooks | blocked squares | P | 0 % | at most 35 (maximum) |
| one diagonal | blocked squares | open | 3–10 % | no growth up to n = 40 |
| part of the second diagonal (share q) | blocked squares | — | over the whole grid at n = 20: 2 → 7 → 14 → 18 → 33 % for q = 0 … 1 | grows with q |
| queens | blocked squares | NP-complete | 90–93 % at n = 40–56 | 49,501 (n = 40) → 1,077,866 (n = 56) |
| **one diagonal** | **excluded diagonals** | **open** | 26–31 % | **43,607 at n = 16** |
| queens | excluded diagonals | NP-complete | 61–78 % | 393 (n = 12), 6010 (16), 193,943 (20) |
| torus, one diagonal | blocked squares | open | 6 → 34 % (n = 11 → 23) | 11 → 85 |
| torus, queens | blocked squares | not found | 65–100 % | 46 → 13,749 (n = 13 → 23) |

Sizes: 40–100 instances per point; detailed tables and commands in `queens/LADDER.md`.

## 6.3. Observations

1. **With randomly blocked squares, hardness appears with the second diagonal.** With one diagonal,
   almost all unsolvable instances are caught by the local check and counting, and backtracking does
   not grow. Between d = 3 and d = 4 there is no jump: the share of invisible instances grows smoothly
   with the share of the second diagonal.
2. **With excluded diagonals, one diagonal is already hard.** At n = 16 the median at the threshold is
   43,607 backtracking steps — more than for queens with excluded diagonals (6010). On some instances
   CaDiCaL needs up to 775 thousand conflicts. At the same time counting refutes most unsolvable
   instances at once (185 of 218 at n = 12, 127 of 170 at n = 16). This is a measurement, not a
   hardness proof: for a solver with counting these instances may be easy.
3. **Queens at the threshold are almost invisible to cheap checks**, and backtracking grows on
   average 2.3 times per four squares of side (n from 24 to 56). Probing with counting (fix a square,
   re-solve the linear program) sees 99 % of invisible instances at n = 12 and 75 % at n = 20.

For the main question: the measurements do not decide whether step d = 3 is NP-complete, but they
show where to look for a proof — among instances with excluded diagonals.

# 7. Open questions and plan

**Main question.** Rooks with one diagonal and blocked squares (or completion, or excluded
diagonals): NP-complete or polynomial?

Plan:

1. Read the full reduction chain of Gent and co-authors and find the steps that need the second
   diagonal. Try to replace them with one-diagonal gadgets.
2. Try to reduce the Itai–Rodeh–Tanimoto problem or Zaker's transversal problem to step d = 3,
   encoding conflicting pairs by diagonals r − c.
3. If no reduction works — look for a polynomial algorithm using the structure "value = r − c".
4. Check every gadget and every reduction by code on small boards: the numbers of solutions before
   and after must agree.
5. Separately: the toroidal board with one diagonal and blocked squares (transversals of the cyclic
   Latin square through allowed cells).

Other questions: the weakest input under which queens are NP-complete (between n/60 placed queens
and full completion); why one diagonal with excluded diagonals is hard for backtracking and easy for
counting.

# 8. Relation to previous work

Statement 3 and the comparison with an obligatory coordinate come from the author's previous work on
the unique selection problem (USP) and exact cover by triples; that work also contains the
dichotomy by degrees and chains from P to NP. It is kept separately with all its data
(`archive/CBCS_USP_2026-12-17/` in the repository).

# References

- Bernhardsson B. Explicit solutions to the N-queens problem for all N. ACM SIGART Bulletin 2(2), 1991.
- Bell J., Stevens B. A survey of known results and research areas for n-queens. Discrete Mathematics 309(1), 2009.
- Gent I. P., Jefferson C., Nightingale P. Complexity of n-Queens Completion. Journal of Artificial Intelligence Research 59, 2017, 815–848.
- Glock S., Munhá Correia D., Sudakov B. The n-queens completion problem. 2022 (arXiv 2111.11402).
- Hoffman E. J., Loessi J. C., Moore R. C. Constructions for the solution of the m queens problem. Mathematics Magazine, 1969.
- Itai A., Rodeh M., Tanimoto S. L. Some matching problems for bipartite graphs. Journal of the ACM 25(4), 1978, 517–525.
- Luria Z., Simkin M. A lower bound for the n-queens problem. 2021 (arXiv 2105.11431).
- Simkin M. The number of n-queens configurations. 2021 (arXiv 2107.13460).
- Valiant L. G. The complexity of computing the permanent. Theoretical Computer Science 8, 1979 (from memory, to be checked).
- Wanless I. M. Transversals in Latin squares. Quasigroups and Related Systems 15, 2007.
- Zaker M. Maximum transversal in partial Latin squares and rainbow matchings. Discrete Applied Mathematics, 2007.
