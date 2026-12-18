---
title: "Queens between P and NP-completeness: hardness appears with the first diagonal"
subtitle: "Version of 18 December 2026"
author: "Sergii Cherepanov"
lang: en
---

**Abstract.** The usual n-queens problem (place n queens on an empty board) is solved by an explicit
formula. Its variants with additional input are NP-complete: blocked squares, completion of a partial
placement, excluded diagonals (Gent, Jefferson, Nightingale, 2017). For rooks the same variants are
in P. A queen is a rook plus two diagonal directions, and we ask at which step between rooks and
queens NP-completeness appears. The answer is: at the first one. We prove that for the piece that
attacks along its row, its column and the diagonals of one direction, the problems with blocked
squares, with excluded diagonals on a sub-board, and the completion problem are NP-complete, and
counting placements is #P-complete. The reduction goes from satisfiability through perfect matching
with conflicting pairs of edges; rows are placed along a Sidon set, and the rest of the board is
filled with forced pieces. Every step of the reduction was checked by code on thousands of small
instances. We did not find this result in the literature, but the search was incomplete and the
argument is elementary, so we do not claim novelty. The second part of the paper is measurements:
with randomly blocked squares the one-diagonal variant stays easy for solvers and practical hardness
appears with the second diagonal; with excluded diagonals one diagonal is already hard. Nothing is
claimed about P versus NP.

# 1. Introduction

## 1.1. What is known

| problem | complexity | source |
|---|---|---|
| Is there a placement of n queens on an empty board | P: "yes" for n ≥ 4, a placement is given by a formula | Hoffman, Loessi, Moore (1969); Bernhardsson (1991) |
| Number of placements | no closed formula; asymptotics known | Simkin (2021) |
| Queens: completion, blocked squares, excluded diagonals | NP-complete and #P-complete | Gent, Jefferson, Nightingale (2017) |
| Rooks with blocked squares | P (perfect matching) | classical |

The usual n-queens problem cannot be NP-hard unless P = NP: its input is one number and the answer
is known. Gent and co-authors note that it is often wrongly called NP-hard. NP-completeness makes
sense only for problems with additional input.

## 1.2. Question and answer

A queen attacks along its row, its column and two diagonal directions. Without diagonals it is a
rook, and the problems with restrictions are easy. **At which step between rooks and queens does
NP-completeness appear?**

| step | is there a placement (with restrictions) | number of placements |
|---|---|---|
| rooks | P | #P-complete (Valiant, 1979) |
| rooks and one diagonal | **NP-complete (Theorems 2 and 3 of this paper)** | **#P-complete (Corollary 1)** |
| queens | NP-complete (Gent et al., 2017) | #P-complete (same) |

Hardness of the decision question appears with the first diagonal; the second one is not needed.
For counting, hardness is already there for rooks.

## 1.3. Status of the statements

"Proved" — proof in the text, checked by code. "From the literature" — source given; some sources
were read through a summary, as marked in the review `RESEARCH_2.md`. "Measured" — sizes and numbers
of instances given. We did not find the main result (Theorems 2 and 3) in the literature; the list of
queries is in `RESEARCH_2.md`. Gent and co-authors consider queens only, and their constructions use
both diagonal directions. Until full texts are read and the search is widened, we do not claim
novelty.

# 2. Problems

An n × n board, squares (r, c), 0 ≤ r, c < n. The **diagonal** of a square is the number c − r. A
piece that attacks along its row, its column and its diagonal c − r is called a **semi-queen**. A set
of pieces is *admissible* if no two share a row, a column or a diagonal. A *placement* is an
admissible set of n pieces; then every row and every column contains exactly one piece.

**Problem B (blocked squares).** Given n and a set A of allowed squares. Is there a placement with
all pieces in A?

**Problem C (completion).** Given n and an admissible set P. Is there a placement containing P?

**Problem E (excluded diagonals on a sub-board).** Given n, sets of rows R and columns C of equal
size and a set of numbers D. Is there an admissible set of |R| pieces, one in each row of R and each
column of C, none of them on a diagonal from D?

For rooks (diagonals ignored) and for queens (r + c counts as well) the problems are defined in the
same way. All three are in NP: the certificate is the set of squares.

# 3. Rooks

**Theorem 1 (classical).** For rooks, Problems B, C and E are solvable in polynomial time.

*Proof.* Rows form one side of a graph, columns the other, an allowed square is an edge. A placement
is a perfect matching, found by the Hopcroft–Karp algorithm. ∎

The number of rook placements on allowed squares is the permanent of a 0–1 matrix; computing it is
#P-complete (Valiant, 1979). For rooks the counting check (linear program) is exact: measured on 3300
instances, no discrepancy.

# 4. One diagonal: NP-completeness

## 4.1. Results

**Theorem 2.** Problem B for semi-queens is NP-complete.

**Theorem 3.** Problems E and C for semi-queens are NP-complete.

**Corollary 1.** Counting the solutions of Problems B, C and E for semi-queens is #P-complete.

Theorem 2 follows from Theorem 3 (completion is a special case of blocked squares), but it has a
shorter proof, so it is given separately.

## 4.2. Source problem: matching with conflicting pairs

**Problem CPM.** Given a bipartite graph H with sides X and Y of equal size k and a set Π of pairs
of edges. Is there a perfect matching containing at most one edge of each pair? Such a matching is
called *valid*.

**Lemma 1 (Itai, Rodeh, Tanimoto, 1978).** CPM is NP-complete.

*Proof (in our wording).* We reduce satisfiability. Let the formula have clauses C_1, …, C_m with M
literal occurrences in total. Vertices of X: one per clause and M − m additional ones. Vertices of Y:
one per occurrence. A clause is joined to its occurrences, every additional vertex to all of Y.
Pairs: the edges of two occurrences of one variable with opposite signs in different clauses. A
perfect matching chooses one occurrence in every clause; the other occurrences go to the additional
vertices. It is valid if and only if no two chosen occurrences are opposite, that is, the chosen
literals can be made true simultaneously. This is possible if and only if the formula is
satisfiable. ∎

## 4.3. Normal form

**Lemma 2.** From an instance (H, Π) of CPM one can build in polynomial time an instance (H′, Π′)
with a one-to-one correspondence of valid matchings such that: (a) the pairs are disjoint; (b) for
every edge A that belongs to a pair, its column y_A has degree 2; the other edge of that column is
denoted B_A; (c) the two edges of a pair lie in different rows.

*Proof.* Pairs whose edges share a vertex forbid nothing; drop them. Replace an edge e = (x, y) that
belongs to p ≥ 1 remaining pairs by the path x — y_1 — x_1 — y_2 — … — y_p — x_p — y with new
vertices. Its edges in order: A_1 = (x, y_1), B_1 = (x_1, y_1), A_2 = (x_1, y_2), …,
B_p = (x_p, y_p), A_{p+1} = (x_p, y). The new vertices have degree 2, so a perfect matching contains
either all edges A_q ("e taken") or all edges B_q ("e not taken"). Move the q-th pair of e to the
edge A_q, q = 1, …, p. Properties (a) and (b) hold by construction: column y_q contains only A_q and
B_q. Property (c): the rows of the two edges of a pair differ, because either at least one of them is
new, or they are rows of original edges without a common vertex. H′ has s = k + 2|Π| rows and as
many columns. ∎

## 4.4. Layout on the board

A set of integers is a *Sidon set* if all differences of pairs of its distinct elements are distinct.

**Lemma 3 (Erdős, Turán, 1941).** For a prime p ≥ 3 the numbers a_i = 2pi + (i² mod p),
i = 0, …, p − 1, form a Sidon set.

*Proof.* Let a_i + a_j = a_k + a_l. The residues i² mod p are less than p and their sums less than
2p, so i + j = k + l and i² + j² ≡ k² + l² (mod p). Then i − k = l − j and
(i − k)(i + k) ≡ (l − j)(l + j). If i ≠ k then i + k ≡ l + j; together with i + j = k + l this gives
2(k − j) ≡ 0, hence k = j and i = l. ∎

**Lemma 4 (layout).** Let (H′, Π′) be as in Lemma 2 and s the number of rows. There are even numbers
ρ(x) for rows and γ(y) for columns, computable in polynomial time, distinct within each kind and
smaller than W = O(s³), such that:

(1) two different edges (x, y) and (x′, y′) of H′ lie on the same diagonal, that is,
γ(y) − ρ(x) = γ(y′) − ρ(x′), if and only if they form a pair of Π′;

(2) if (x, y) is not an edge, the number γ(y) − ρ(x) is not the diagonal of any edge.

*Construction.* Take a prime p with max(s, 3) ≤ p < 2s + 3 and put ρ(x_i) = 2a_i (Lemma 3); then
ρ < R = 8p². Let L = 4R. Split the columns into *clusters*: every original column is a cluster of its
own; the two columns y_A, y_A′ of the edges of one pair {A, A′} form one cluster. Number the clusters
j = 1, 2, … and give them centres g_j = jL. The column of an original cluster gets γ = g_j. In the
cluster of a pair, γ(y_A) = g_j and γ(y_A′) = g_j + ρ(a′) − ρ(a), where a and a′ are the rows of A
and A′.

*Proof.* For a column of cluster j and any row, the number γ − ρ lies in the interval
(g_j − 2R, g_j + R). Since L = 4R, the intervals of different clusters are disjoint, so only squares
of one cluster can share a diagonal. Within one column the diagonals of different rows differ. There
remain the two columns of a pair cluster: the equality γ(y_A) − ρ(x) = γ(y_A′) − ρ(x′) is equivalent
to ρ(x′) − ρ(x) = ρ(a′) − ρ(a). By Lemma 2 (c) a ≠ a′, and by the Sidon property x = a, x′ = a′. So
the only squares with equal diagonals are (a, y_A) and (a′, y_A′), that is, the edges A and A′. This
gives both items. Distinctness of γ within a cluster follows from a ≠ a′. ∎

## 4.5. Filling the rest of the board

**Lemma 5 (filling).** Let Z ≥ 1, let U_r and U_c be sets of rows and columns in [0, Z) of equal
size, let m be even, u = Z − |U_r| and N = Z + m + u. Take squares of three kinds:

- F1: the i-th smallest row of [0, Z) outside U_r and column N − i, i = 1, …, u;
- F2: row N − i and the i-th smallest column of [0, Z) outside U_c;
- F3: squares (Z + j, Z + m − 1 − j), j = 0, …, m − 1.

Then every row outside U_r and every column outside U_c of the N × N board contains exactly one of
these squares, and the rows of U_r and columns of U_c contain none; all their diagonals are distinct;
the diagonals of F1 are at least m + 1, those of F2 at most −(m + 1), and those of F3 are the odd
numbers from −(m − 1) to m − 1.

*Proof.* Rows: outside U_r in [0, Z) — F1, [Z, Z + m) — F3, [Z + m, N) — F2; columns symmetrically.
In F1 the column decreases as the row grows, so the diagonals strictly decrease; the smallest is at
least (N − u) − (Z − 1) = m + 1. F2 is symmetric. The diagonal of a square of F3 is m − 1 − 2j. ∎

## 4.6. Proofs of the theorems

*Proof of Theorem 2.* From a formula build (H, Π) (Lemma 1), then (H′, Π′) (Lemma 2) and the numbers
ρ, γ, W (Lemma 4). Take Z = m = W, U_r = {ρ(x)}, U_c = {γ(y)} and the N × N board of Lemma 5. Allowed
squares: (ρ(x), γ(y)) for the edges of H′, and the filling squares. The diagonals of edge squares are
even and smaller than W in absolute value, so they differ from the filling diagonals. A filling
square is the only allowed square of its row, so it belongs to every placement and disturbs nothing.
The other pieces stand on edge squares and form a perfect matching of H′ with pairwise distinct
diagonals; by Lemma 4 (1) these are exactly the valid matchings. So a placement exists if and only if
the formula is satisfiable. The board size N = O(W) = O(s³) is polynomial. ∎

*Proof of Theorem 3.* Problem E: n = W, R = {ρ(x)}, C = {γ(y)}, and D is the set of numbers
γ(y) − ρ(x) over all pairs (x, y) that are not edges. By Lemma 4 (2) edge squares are not on
diagonals from D, and all other squares of R × C are. So the solutions are the valid matchings.

Problem C. Let D = {v_1 < … < v_q}. Put excluder pieces on the squares (2W + i, 2W + i + v_i),
i = 1, …, q: their rows are distinct, their columns increase and lie to the right of W, and their
diagonals are v_i. Apply Lemma 5 with Z = 3W + q + 2 and m = W, where U_r and U_c are the rows and
columns of the edge squares and of the excluders, and put pieces on all filling squares. The
resulting set P is admissible: the diagonals of excluders are even and smaller than W in absolute
value, while the filling diagonals are odd or larger than W in absolute value. Exactly the rows R and
columns C are free; a square of R × C is not attacked by P if and only if its diagonal is not in D,
that is, if and only if it is an edge square. So the completions of P are the valid matchings of
H′. ∎

*Proof of Corollary 1.* Take Π empty. Then H′ = H, and in the construction of Theorem 3 placements
correspond one-to-one to perfect matchings of an arbitrary bipartite graph H; counting them is
#P-complete (Valiant, 1979). Membership in #P is clear. ∎

**Remark on size.** For a formula with M literal occurrences, k = M, |Π| ≤ M²/4, s ≤ M + M²/2, and
the board side is O(s³). The reduction is not economical, but it is polynomial. Example (the
implementation uses smaller constants): for the formula (x) ∧ (¬x) we get s = 4, the board of
Theorem 2 has side 2588, and the completion instance has side 6058 with 6054 pieces pre-placed and
four free rows.

## 4.7. Verification by code

All steps are implemented (`code/reduction.py`); the log is `code/verify.log`.

| what was compared | instances | discrepancies |
|---|---|---|
| number of valid matchings (independent enumeration) and number of placements on edge squares after Lemmas 2 and 4; both items of Lemma 4 | 3000 (2157 with pairs; 1557 solvable, 826 with more than one solution) | 0 |
| properties of the filling (Theorem 2) and of completion (Theorem 3): P admissible, free squares are exactly the edge squares | 300 boards, side up to 81,219 | 0 |
| answer for the full board of Theorem 2 (CaDiCaL) and for the source problem | 60 boards, side up to 9501 (39 solvable) | 0 |
| satisfiability of the formula and solvability of the constructed instance | 400 formulas (269 satisfiable) | 0 |
| number of placements and number of perfect matchings (Corollary 1) | 300 | 0 |

Rows were placed in two ways: by Lemma 3 and by a greedily built Sidon set.

## 4.8. What the theorems do not give

- Theorem 3 says nothing about excluded diagonals on the **whole** board (R and C are all rows and
  columns): our construction needs free rows and columns outside the gadget. The complexity of that
  variant is open.
- Nor about the toroidal board where every diagonal must be occupied exactly once.
- The theorems are about the worst case. Random instances may be easy (Section 7).

# 5. Queens

From the literature (Gent, Jefferson, Nightingale, 2017; read through a summary): queens completion
is NP-complete and #P-complete; the reduction goes from restricted 1-in-3-SAT through a problem with
excluded diagonals of both directions, and every step preserves the number of solutions. The gadgets
use both diagonal directions. Theorems 2 and 3 show that one is enough for hardness.

# 6. Toroidal board

**Proposition 1 (proved).** Toroidal n × n board; every row, every column and every diagonal
(c − r) mod n carries exactly one piece. For even n there is no placement. Counting and the local
check do not see this. The check modulo 2 sees it if and only if n ≡ 2 (mod 4).

*Proof.* (1) The columns c_r form a permutation, so Σ(c_r − r) ≡ 0 (mod n). The diagonals are all
different, so the same sum equals n(n − 1)/2 ≡ n/2 (mod n) — a contradiction for even n. (2) The
fractional solution "1/n on every square" is feasible and every line has n squares, so counting and
the local check are blind. (3) The system modulo 2 is inconsistent if and only if there is a set of
rows, columns and diagonals with indicators f, g, h such that f(r) + g(c) + h(c − r) = 0 for all r, c
and the number of chosen lines is odd. Substituting r = c and r = 0 gives f = g + h(0),
h = g + g(0) + h(0) and G(c) = G(r) + G(c − r) for G = g + g(0). So G is a homomorphism from the
integers modulo n to the integers modulo 2: zero or, for even n, the parity of the number. In the
first case 0 or 2n lines are chosen. In the second each indicator equals 1 on exactly n/2 values,
3n/2 lines in total; this is odd exactly when n ≡ 2 (mod 4). ∎

Part (1) is known. Checked by code for even n from 2 to 40.

# 7. Measurements: where hardness shows in practice

## 7.1. Method

For each step and kind of input, random instances were generated near the threshold (about half have
a solution). For each: the answer (CaDiCaL 1.5.3; if its limit is exhausted — backtracking, then
CP-SAT), the local check (a line with no allowed square or with one), counting (linear program), the
check modulo 2, and the number of steps of backtracking without memory. An "invisible" instance has
no solution yet passes all three checks. Predictions were committed before the runs; those that
failed are listed in `queens/LADDER.md`. 40–100 instances per point.

## 7.2. Summary table

| step | input | worst case | at threshold: invisible among unsolvable | median backtracking steps at threshold |
|---|---|---|---|---|
| rooks | blocked squares | P | 0 % | at most 35 (maximum) |
| one diagonal | blocked squares | NP-complete (Theorem 2) | 3–10 % | no growth up to n = 40 |
| part of the second diagonal (share q) | blocked squares | NP-complete | over the whole grid at n = 20: 2 → 7 → 14 → 18 → 33 % for q from 0 to 1 | grows with q |
| queens | blocked squares | NP-complete (Gent et al.) | 90–93 % at n = 40–56 | 49,501 (n = 40) → 1,077,866 (n = 56) |
| one diagonal | excluded diagonals, whole board | open | 26–31 % | 43,607 at n = 16 |
| queens | excluded diagonals, whole board | NP-complete (Gent et al.) | 61–78 % | 393 (n = 12), 6010 (16), 193,943 (20) |
| torus, one diagonal (obligatory) | blocked squares | open | 6 → 34 % (n = 11 → 23) | 11 → 85 |
| torus, queens | blocked squares | not found | 65–100 % | 46 → 13,749 (n = 13 → 23) |

## 7.3. Observations

1. **Worst case and random instances differ.** With one diagonal the problem is NP-complete, but with
   randomly blocked squares almost all unsolvable instances are caught by cheap checks, and
   backtracking does not grow up to n = 40. On such instances hardness appears with the second
   diagonal, and smoothly: the share of invisible instances grows with the share of second-direction
   diagonals that count.
2. **With excluded diagonals one diagonal is already hard.** At n = 16 the median at the threshold is
   43,607 backtracking steps — more than for queens (6010); on some instances CaDiCaL needs up to 775
   thousand conflicts. At the same time counting refutes most unsolvable instances at once (185 of
   218 at n = 12, 127 of 170 at n = 16), so for a solver with counting they may be easy.
3. **Queens at the threshold are almost invisible to cheap checks**; backtracking grows on average
   2.3 times per four squares of side (n from 24 to 56).

# 8. Open questions

1. Excluded diagonals of one direction on the whole board: is the problem NP-complete? Measurements
   indicate hardness for backtracking, but counting sees most instances.
2. The toroidal board with one obligatory diagonal and blocked squares (transversals of the cyclic
   Latin square through allowed cells).
3. How far the board in Theorems 2 and 3 can be shrunk, and how many pieces must be pre-placed for
   completion to stay hard (for queens, n/60 pieces can always be completed).
4. Why randomly blocked squares with one diagonal give easy instances: is there an algorithm that is
   polynomial on average.
5. Whether the main result is known: a search through the literature on rainbow matchings and Latin
   arrays.

# 9. Relation to previous work

Problem CPM and the difference between an obligatory and an optional third coordinate come from the
author's previous work on the unique selection problem (USP); that work also contains the case where
the third coordinate is obligatory and occurs at most twice (it is polynomial). That work and its
data are kept in `archive/CBCS_USP_2026-12-17/`.

# References

- Bernhardsson B. Explicit solutions to the N-queens problem for all N. ACM SIGART Bulletin 2(2), 1991.
- Bell J., Stevens B. A survey of known results and research areas for n-queens. Discrete Mathematics 309(1), 2009.
- Bowtell C., Keevash P. The n-queens problem. arXiv 2109.08083, 2021.
- Colbourn C. J. The complexity of completing partial Latin squares. Discrete Applied Mathematics 8, 1984.
- Erdős P., Turán P. On a problem of Sidon in additive number theory, and on some related problems. Journal of the London Mathematical Society 16, 1941.
- Gent I. P., Jefferson C., Nightingale P. Complexity of n-Queens Completion. Journal of Artificial Intelligence Research 59, 2017, 815–848.
- Glock S., Munhá Correia D., Sudakov B. The n-queens completion problem. arXiv 2111.11402, 2022.
- Hoffman E. J., Loessi J. C., Moore R. C. Constructions for the solution of the m queens problem. Mathematics Magazine, 1969.
- Itai A., Rodeh M., Tanimoto S. L. Some matching problems for bipartite graphs. Journal of the ACM 25(4), 1978, 517–525.
- Le V. B., Pfender F. Complexity results for rainbow matchings. Theoretical Computer Science, 2014.
- Simkin M. The number of n-queens configurations. arXiv 2107.13460, 2021.
- Valiant L. G. The complexity of computing the permanent. Theoretical Computer Science 8, 1979.
- Wanless I. M. Transversals in Latin squares. Quasigroups and Related Systems 15, 2007.
- Zaker M. Maximum transversal in partial Latin squares and rainbow matchings. Discrete Applied Mathematics, 2007.
