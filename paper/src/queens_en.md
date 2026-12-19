---
title: "Queens between P and NP-completeness: where the hardness appears. New terms of the sequence A099152"
subtitle: "Preprint, version 1.2 (19 December 2026)"
author: "Sergii Cherepanov (Independent Researcher, Canada; che.sergii@gmail.com)"
lang: en
---

**Abstract.** The usual n-queens problem (place n queens on an empty board) is solved by an explicit
formula. Its variants with additional input are NP-complete: blocked squares, completion of a partial
placement, excluded diagonals on a sub-board (Gent, Jefferson, Nightingale, 2017). For rooks the same
variants are in P. A queen is a rook plus two diagonal directions, and we ask where between rooks and
queens NP-completeness appears. The paper has three parts. *Theory.* Hardness appears with the first
diagonal: for the piece that attacks along its row, its column and the diagonals of one direction,
the problems with blocked squares, with excluded diagonals on a sub-board, and the completion problem
are NP-complete, and counting is #P-complete. For the sub-board problem this fact is known in other
terms: consistency of binary tomographic data in three directions (Brunetti, Del Lungo, Gritzmann,
de Vries, 2008) and numerical 3-dimensional matching with pairwise distinct numbers (Hulett, Will,
Woeginger, 2008); the boundary "two line directions — P, three — NP-complete" has been known since
1999 (Gardner, Gritzmann, Prangenberg). We did not find the whole-board statements — blocked squares
and completion — in the literature; for these we give a construction and an elementary proof from
satisfiability through matching with conflicting pairs of edges and a Sidon set. We then shorten the
diagonal: if the piece attacks only h squares along the diagonal, the blocked-squares problem is
NP-complete already for h = 1, while completion is solvable in polynomial time for every bounded h.
All reductions were checked by code on thousands of small instances. *Measurements.*
On random boards one diagonal stays easy for solvers at every range, and hardness appears with the
second diagonal and builds up gradually as the range becomes comparable with the side of the board;
the single square of diagonal that suffices for NP-completeness is not noticeable on random boards. With excluded diagonals one diagonal is already hard for backtracking and for a CDCL
solver, although under the conjecture on binary X-rays of permutations (verified up to n = 20) the
whole-board problem itself is polynomial. *Counting.* The number of placements of rooks with one
diagonal on the empty board is OEIS A099152, known up to n = 22. Carrying over to one diagonal the
board-splitting idea of the author's ColorSplit and merging placements with the same sets of rows and
columns, we reproduced all known terms and obtained two new ones:
a(23) = 2,452,698,322,587,379,741 and a(24) = 38,599,821,607,389,728,249 (both checked modulo 4 by an
independent program, a(23) also by a recount that does not use the symmetry; there is no independent
recount by another method yet). They agree with the growth rate 0.65545… claimed in the unrefereed
preprint of Oakwood (2026); the value of a(24) fell within the forecast committed before the
computation. For pieces of bounded range we give the exact numbers of placements for n ≤ 14, and for
h = 2, 3, 4 up to n = 23, 19, 17. For a
fixed range h their share among the placements of rooks tends to e^(−h) with one diagonal and to
e^(−2h) with two (Proposition 3, a standard argument). 90% of the effect of the whole diagonal is
reached at a range between 0.54 and 0.70 of the side of the board (n from 9 to 14); a simple
explanation is given by counting pairs of squares: 90% of the pairs of squares of one diagonal lie at
a distance of at most 0.54 of the side. Five of these sequences were not found in the OEIS. Nothing is claimed about P
versus NP.

# 1. Introduction

## 1.1. What is known

| problem | complexity | source |
|-----------------|--------------|-------------------|
| Is there a placement of n queens on an empty board | P: "yes" for all n except 2 and 3; a placement is given by a formula | Pauls (1874), first proof, see Bell, Stevens (2009), Theorem 3; explicit constructions: Hoffman, Loessi, Moore (1969); Bernhardsson (1991) |
| Number of queen placements | exact values known only for small n; asymptotics known | Simkin (2023) |
| Queens: completion, blocked squares, excluded diagonals with prescribed sets of rows and columns | NP-complete and #P-complete | Gent, Jefferson, Nightingale (2017): Theorem 37, Corollary 38 and the remark after the proof of Theorem 37 (Problem 4) |
| Rows, columns and one diagonal direction; all prescribed line sums are 0 or 1 | NP-complete; with two line directions — P | Brunetti, Del Lungo, Gritzmann, de Vries (2008); Gardner, Gritzmann, Prangenberg (1999) |
| One piece in every row, column and coloured region; pieces are not adjacent, even diagonally (the Parks puzzle) | NP-complete | Minevich, Cunningham, Karan, Gyllinsky (2024) |
| m queens on the white squares of a rectangular board; black squares block the lines of attack | NP-complete; remains NP-complete when a queen attacks at most two squares away | Martin (2007) |
| A largest set of mutually non-attacking queens on a polyomino (pieces do not attack across holes) | NP-complete, counting is #P-complete; for rooks the search is polynomial | Langlois-Rémillard, Müßig (2026); Alpert, Roldán (2021) |
| Rooks with blocked squares | P (perfect matching) | classical |

The usual n-queens problem cannot be NP-hard unless P = NP: its input is one number and the answer
is known. Gent and co-authors note that it is often wrongly called NP-hard. NP-completeness makes
sense only for problems with additional input.

## 1.2. Question and answer

A queen attacks along its row, its column and two diagonal directions. Without diagonals it is a
rook, and the problems with restrictions are easy. **Where between rooks and queens does
NP-completeness appear?** There are two ways from the rook to the queen: adding diagonal directions
and lengthening the diagonal.

*The ladder of directions.*

| step | is there a placement (with restrictions) | number of placements |
|----------|--------------------|------------|
| rooks | P | #P-complete (Valiant, 1979) |
| rooks and one diagonal | NP-complete: on a sub-board — Brunetti et al. (2008), Hulett, Will, Woeginger (2008); **on the whole board — Theorems 2 and 3 of this paper** | **#P-complete (Corollary 1)** |
| queens | NP-complete (Gent et al., 2017) | #P-complete (same) |

Hardness of the decision question appears with the first diagonal; the second one is not needed.
For counting, hardness is already there for rooks. For problems with prescribed line sums the same
boundary is known in discrete tomography: two directions — P, three — NP-complete (Gardner,
Gritzmann, Prangenberg, 1999; for 0/1 data — Brunetti et al., 2008).

*The ladder of range.* Let the piece attack at most h squares along the diagonal (Section 5).

| diagonal range h | blocked squares | completion |
|--------------|--------------|--------------|
| 0 (rook) | P | P |
| any fixed h ≥ 1 | **NP-complete (Theorem 4)** | **P (Proposition 2)** |
| h = n − 1 (the whole diagonal) | NP-complete (Theorem 2) | NP-complete (Theorem 3) |

With blocked squares the diagonal becomes a problem at once, from a single square. For completion it
does so only when the range grows with the board.

## 1.3. Status of the statements and contribution

"Proved" — proof in the text, checked by code. "From the literature" — source given; the level of
verification of every source (full text, abstract, secondary source) is given in the reviews
`literature/RESEARCH_1.md`, `literature/RESEARCH_2.md` and in the report `literature/literature_check.md`
(all in Russian). "Measured" — sizes and numbers of instances given.

The statement of Theorem 3 about Problem E is known in other terms (Brunetti et al., 2008, Theorem 1;
Hulett, Will, Woeginger, 2008). We did not find Theorem 2 and the statement of Theorem 3 about
Problem C in the literature (check of 18 December 2026: 73 queries and 66 papers citing Gent and
co-authors); this does not prove that no such results exist. Gent and co-authors consider queens
only, and their constructions use both diagonal directions.

We regard as our contribution: (1) the whole-board statements (Theorems 2 and 3), the filling lemma
and the elementary proof through a Sidon set; (2) Theorem 4 and Proposition 2 on the diagonal of
bounded range; (3) measurements along three ladders — by directions, by the share of the second
diagonal and by range; (4) the counting method and new terms of the sequence A099152; (5) the numbers
of placements for bounded range (Section 5.4), five rows of which were not found in the OEIS.

For items (2), (4) and (5) a separate search was made on 19 December 2026 (report
`literature/range_search.md`). We did not find Theorem 4; the closest results are listed in
Section 5.6. The qualitative part of Proposition 2 follows from a known theorem on conflict-free
matchings (Coulson, Perarnau, 2017); what remains ours is the explicit constants and the exhaustive
search on small boards. The growth rate of A099152 is claimed in the preprint of Oakwood (2026), which
appeared a week before this paper; the new terms agree with it (Section 9.5). The limits for the
numbers T(n, h) (Proposition 3) follow by a standard argument. The search does not prove that no other
results exist.

The proofs were checked by programs on small instances (Sections 4.7 and 5.5) but have not been
independently refereed.

# 2. Problems

An n × n board, squares (r, c), 0 ≤ r, c < n. The **diagonal** of a square is the number c − r. A
piece that attacks along its row, its column and its diagonal c − r is called a **semi-queen**
(semi-queen or semiqueen in the literature: Eberhard, Manners, Mrazović, 2019; Bowtell, Keevash,
2021). Placements of semi-queens are the permutations σ with pairwise distinct σ(i) − i, the
permutation matrices with a binary diagonal X-ray (Bebeacua, Mansour, Postnikov, Severini, 2005) and
the transversals of the matrix with entries i + j (Cavenagh, Wanless, 2010); their number is OEIS
A099152. A set of pieces is *admissible* if no two share a row, a column or a diagonal. A *placement*
is an admissible set of n pieces; then every row and every column contains exactly one piece.

**Problem B (blocked squares).** Given n and a set A of allowed squares. Is there a placement with
all pieces in A?

**Problem C (completion).** Given n and an admissible set P. Is there a placement containing P?

**Problem E (excluded diagonals on a sub-board).** Given n, sets of rows R and columns C of equal
size and a set of numbers D. Is there an admissible set of |R| pieces, one in each row of R and each
column of C, none of them on a diagonal from D?

For rooks (diagonals ignored) and for queens (r + c counts as well) the problems are defined in the
same way. We take the input size to be at least n (n is written in unary), as Gent and co-authors do
(2017, p. 820); then all three problems are in NP: the certificate is the set of squares. Problem E
is the analogue of their Problem 4 with one diagonal direction. In their Problem 2 the set P may
contain diagonal attacks (the answer is then "no"); in Problem C the set P is admissible by
definition.

# 3. Rooks

**Theorem 1 (classical).** For rooks, Problems B, C and E are solvable in polynomial time.

*Proof.* Rows form one side of a graph, columns the other, an allowed square is an edge. A placement
is a perfect matching, found by the Hopcroft–Karp algorithm (Hopcroft, Karp, 1973) in O(n^2.5)
time. ∎

The number of rook placements on allowed squares is the permanent of a 0–1 matrix; computing it is
#P-complete (Valiant, 1979). For rooks the counting check (linear program) is exact: this is a
classical fact — all vertices of the bipartite perfect matching polytope are integral (the constraint
matrix is totally unimodular). The implementation was checked against this fact on 3300 instances,
with no discrepancy.

# 4. One diagonal: NP-completeness

## 4.1. Results

**Theorem 2.** Problem B for semi-queens is NP-complete.

**Theorem 3.** Problems E and C for semi-queens are NP-complete.

**Corollary 1.** Counting the solutions of Problems B, C and E for semi-queens is #P-complete.

Theorem 2 follows from Theorem 3 (completion is a special case of blocked squares), but it has a
shorter proof, so it is given separately.

**What is known here.** The statement of Theorem 3 about Problem E is not new. When there are as many
allowed diagonals as rows in R, it is the consistency problem for binary tomographic data in the
directions (1,0), (0,1), (1,1), which is NP-complete by Brunetti, Del Lungo, Gritzmann and de Vries
(2008, Theorem 1); it is also numerical 3-dimensional matching with pairwise distinct numbers,
strongly NP-hard by Hulett, Will and Woeginger (2008). The published proofs start from
three-dimensional binary tables and from problems of the 3-PARTITION type; ours starts from
satisfiability and goes through matching with conflicting pairs and a Sidon set. The whole board
(Theorem 2 and Problem C) needs in addition Lemma 5 and the excluder pieces; for queens the same
device is used by Gent and co-authors (2017, Definition 16, Theorems 19 and 13). Hardness of counting
for Problem E also follows from solution-preserving reductions (MIT Hardness Group, 2024,
Theorem 3.3). #P-completeness in Corollary 1 is with respect to polynomial-time Turing reductions, as
in Valiant (1979).

## 4.2. Source problem: matching with conflicting pairs

**Problem CPM.** Given a bipartite graph H with sides X and Y of equal size k and a set Π of pairs
of edges. Is there a perfect matching containing at most one edge of each pair? Such a matching is
called *valid*.

**Lemma 1 (Itai, Rodeh, 1977; Itai, Rodeh, Tanimoto, 1978, Theorems 1 and 2).** CPM is NP-complete.

*Proof (it repeats their reduction from satisfiability; the pairs of edges in it may overlap).* We reduce satisfiability. Let the formula have clauses C_1, …, C_m with M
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

**Remark.** NP-completeness of CPM for disjoint pairs is stated in the comment to problem GT55
(MULTIPLE CHOICE MATCHING) of Garey and Johnson (1979) and given without proof by Cameron (1997,
Theorem 3); it does not follow from the proof of Itai, Rodeh and Tanimoto, because the pairs overlap
there (Rusu, 2008). The published proofs for disjoint pairs concern matchings of a given size (Rusu,
2008, Theorem 1: bipartite graphs of degree at most 3) and maximum matchings (Darmann, Pferschy,
Schauer, Woeginger, 2011). Lemmas 1 and 2 give a short proof for perfect matchings. Related results:
maximum rainbow matching is hard already on properly coloured paths (Le, Pfender, 2014); deciding
whether a partial Latin square with two cells in every row and column has a transversal of a given
size is NP-complete (Zaker, 2007); completing a partial Latin square is NP-complete (Colbourn, 1984).
We have not checked the text of GT55 against the book.

## 4.4. Layout on the board

A set of integers is a *Sidon set* if all differences of pairs of its distinct elements are distinct.

**Lemma 3 (Erdős, Turán, 1941).** For a prime p ≥ 3 the numbers a_i = 2pi + (i² mod p),
i = 0, …, p − 1, form a Sidon set. In the 1941 paper the indices run from 1 to p − 1 and the property is
stated for sums; we add a_0 = 0 and use the equivalent formulation with differences.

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
|------------------------|------------|---------|
| number of valid matchings (independent enumeration) and number of placements on edge squares after Lemmas 2 and 4; both items of Lemma 4 | 3000 (2157 with pairs; 1557 solvable, 826 with more than one solution) | 0 |
| properties of the filling (Theorem 2) and of completion (Theorem 3): P admissible, free squares are exactly the edge squares | 300 boards, side up to 81,219 | 0 |
| answer for the full board of Theorem 2 (CaDiCaL) and for the source problem | 60 boards, side up to 9501 (39 solvable) | 0 |
| satisfiability of the formula and solvability of the constructed instance | 400 formulas (269 satisfiable) | 0 |
| number of placements and number of perfect matchings (Corollary 1) | 300 | 0 |

Rows were placed in two ways: by Lemma 3 and by a greedily built Sidon set.

## 4.8. What the theorems do not give

- Theorem 3 says nothing about excluded diagonals on the **whole** board (R and C are all rows and
  columns): our construction needs free rows and columns outside the gadget. The complexity of that
  variant is open. With exactly n allowed diagonals it is a known open problem: recognising binary
  diagonal X-rays of permutations (Brunetti et al., 2008; Nordh, 2017, Problem 14). By the conjecture
  of Bebeacua, Mansour, Postnikov and Severini (2005), the diagonals numbered a_1 < … < a_n (a
  diagonal has number a = c − r + n) are occupied by some placement if and only if
  a_1 + … + a_k ≥ k² for all k and a_1 + … + a_n = n². The conjecture has been verified by exhaustive
  search for n ≤ 20 (Nordh, 2008) and is still open (Li, Liu, Yao, 2026). If it holds, the
  whole-board problem is solved by dynamic programming in O(n⁴) steps. The variant with
  multiplicities, where the number of pieces on every diagonal is prescribed, is NP-complete
  (Brunetti et al., 2008, Theorem 2).
- Nor about the toroidal board where every diagonal must be occupied exactly once. We found no
  complexity results for that variant in the literature; for queens on the torus the hardness of
  completion is listed as an open question (Brunner et al., 2025).
- The theorems are about the worst case. Random instances may be easy (Section 8).

# 5. A diagonal of bounded range

## 5.1. Setting and results

There are intermediate pieces between the rook and the semi-queen. Let h ≥ 0. A **rook with a
diagonal of range h** attacks along its row and its column, and along the diagonal c − r only the
squares (r ± t, c ± t) with 1 ≤ t ≤ h. For h = 0 it is a rook, for h ≥ n − 1 a semi-queen. In the
*two-sided* variant the piece also attacks the squares (r ± t, c ∓ t), 1 ≤ t ≤ h; for h ≥ n − 1 this
is a queen, and for h = 1 a rook that also moves as a king (placements of such pieces on the empty
board are counted by Hertzsprung's problem, OEIS A002464). Problems B_h and C_h are Problems B and C
for such a piece; the number h is fixed.

From which range does the diagonal become a problem? The two problems give different answers.

**Theorem 4.** For every fixed h ≥ 1, Problem B_h is NP-complete — for one diagonal direction and for
two. Counting the solutions is #P-complete for every h ≥ 0.

**Proposition 2.** Let h ≥ 1 and let an admissible set P leave m rows free. If m ≥ 64h + 1 (for two
directions, m ≥ 128h + 1), then P can be completed to a placement. Hence for fixed h Problem C_h is
solvable in polynomial time.

With blocked squares hardness appears already at h = 1: it is enough that the piece attacks one
adjacent square on the diagonal. For completion the picture is the opposite: it is easy for every
bounded range and becomes hard only when the range grows with the board (for h = n − 1 see
Theorem 3). The reason is that a piece of range h covers at most 2h squares of another row (4h with
two directions), so pre-placed pieces cannot forbid almost all squares of a row, as they do in the
proof of Theorem 3.

## 5.2. Proof of Theorem 4

**Lemma 6 (strict normal form).** From an instance (H, Π) of CPM one can build in polynomial time an
instance (H″, Π″) with a one-to-one correspondence of valid matchings such that the pairs are
disjoint and, for every edge A = (x_A, y_A) that belongs to a pair: (a) the row x_A and the column
y_A have degree 2; (b) neither x_A nor y_A is an endpoint of another edge that belongs to a pair;
(c) the second edge of the row x_A leads to a column, and the second edge of the column y_A to a row,
that are not endpoints of edges belonging to pairs.

*Proof.* As in Lemma 2, but the path is twice as long. Replace an edge e = (x, y) that belongs to p
pairs by a path with new vertices x_1, …, x_{2p} and y_1, …, y_{2p} and edges A_1 = (x, y_1),
B_1 = (x_1, y_1), A_2 = (x_1, y_2), …, B_{2p} = (x_{2p}, y_{2p}), A_{2p+1} = (x_{2p}, y). A perfect
matching contains either all edges A or all edges B. Move the q-th pair to the edge
A_{2q} = (x_{2q−1}, y_{2q}). Its row x_{2q−1} contains only one more edge, B_{2q−1}, which leads to
the column y_{2q−1}; its column y_{2q} contains only one more edge, B_{2q}, which leads to the row
x_{2q}. The edges carrying pairs lie in rows with odd indices and columns with even indices, so
x_{2q} and y_{2q−1} are not their endpoints. H″ has s = k + 4|Π| rows and as many columns. ∎

**Layout.** Let M = h + 2 and m = |Π″|. Number the pairs j = 0, …, m − 1. For the pair {A, A′} with
number j put ρ(x_A) = Mj, ρ(x_A′) = Mj + 1, γ(y_A) = Mj, γ(y_A′) = Mj + 1. The remaining s − 2m rows
get the numbers M(m + t), t = 0, 1, …, s − 2m − 1; the remaining columns likewise.

**Lemma 7.** Two edge squares of H″ attack each other diagonally (at range h, in the one-sided and in
the two-sided variant) if and only if the edges form a pair of Π″.

*Proof.* Row numbers leave remainder 0 or 1 modulo M, so two different rows differ either by 1 (the
rows of one pair) or by at least M − 1 = h + 1; the same holds for columns. Squares that attack each
other diagonally differ in row and in column by the same number between 1 and h; hence by 1, their
rows are the rows x_A and x_A′ of one pair, and their columns are the columns of one pair. The row
x_A contains two squares: A and a square in a column that belongs to no pair (Lemma 6 (c)); the row
x_A′ contains A′ and a square of the same kind. So the squares are A and A′. Conversely, the squares
A = (Mj, Mj) and A′ = (Mj + 1, Mj + 1) are adjacent on a diagonal c − r. ∎

**Filling.** Take W ≥ M(s − m) + h + 1 such that g = W − s is coprime to h + 1 and at least
(h + 1)² + h + 1. Let r_0 < … < r_{g−1} be the rows of [0, W) not used by the graph,
c_0 < … < c_{g−1} the unused columns, and τ(i) = (h + 1)·i mod g. The board has side N = W + g. The
allowed squares are the edge squares and the *forced* squares (r_i, W + τ(i)) and (W + τ(i), c_i),
i = 0, …, g − 1.

**Lemma 8.** Every forced square is the only allowed square of its row and of its column; the rows
and columns of the graph contain no forced squares; a forced square attacks no allowed square
diagonally (at range h, both directions).

*Proof.* The numbers h + 1 and g are coprime, so τ is a permutation of 0, …, g − 1; this gives the
first two claims. If two squares attack each other diagonally, their rows differ by t, 1 ≤ t ≤ h, and
so do their columns. (1) The squares (r_i, W + τ(i)) and (r_j, W + τ(j)), i < j: r_j − r_i ≤ h
implies j − i ≤ h, and τ(j) − τ(i) equals (h + 1)(j − i) or (h + 1)(j − i) − g; both exceed h in
absolute value, because (h + 1)(j − i) ≤ h(h + 1) and g ≥ (h + 1)² + h + 1. The same argument works
for two squares of the second kind. (2) The squares (r_i, W + τ(i)) and (W + τ(j), c_j): the row
difference W + τ(j) − r_i is at most h only if r_i ≥ W − h, that is, r_i = W − 1 − e with 0 ≤ e < h
(the last h + 1 lines of the zone are free); then i = g − 1 − e, τ(i) = g − (h + 1)(e + 1) > h, and
the column difference W + τ(i) − c_j exceeds h. (3) A forced square and an edge square: the row and
column numbers of the graph are at most W − 2h − 2, while a forced square has either its column or
its row at least W. ∎

*Proof of Theorem 4.* From a formula build (H, Π) (Lemma 1), (H″, Π″) (Lemma 6) and the board. By
Lemma 8 the forced pieces belong to every placement and attack nothing diagonally. The other pieces
stand on edge squares, one in every row and every column of the graph, so they form a perfect
matching of H″; by Lemma 7 it is admissible if and only if it is valid. The board side
N = 2W − s = O(hs + h²) is polynomial, and membership in NP is clear. For counting take Π empty:
placements correspond to perfect matchings of an arbitrary bipartite graph (for h = 0 these are
simply rooks). ∎

Example: for the formula (x) ∧ (¬x) and h = 1 we get s = 6 and a 28 × 28 board with 32 allowed
squares (in Theorem 2 the side is 2588).

## 5.3. Proof of Proposition 2

Let the rows R′ and the columns C′ be free, |R′| = |C′| = m, and let σ be a uniformly random
bijection R′ → C′. There are bad events of two kinds: (1) σ(ρ) = γ for a square (ρ, γ) attacked
diagonally by a piece of P; (2) σ(ρ) = γ and σ(ρ′) = γ′ for two squares that attack each other
diagonally. Their probabilities are 1/m and 1/(m(m − 1)). Put D = 2h for one direction and D = 4h for
two. A free row contains at most D squares of the first kind: every piece in the rows ρ ± t, t ≤ h,
attacks one square of the row ρ (two with two directions); the same holds for a column. Every square
belongs to at most D events of the second kind.

For random bijections, events of the form "σ contains a given set of squares" form a negative
dependency graph when two events are joined whenever they share a row or a column (Erdős, Spencer,
1991; Lu, Székely, 2007). An event of the first kind is adjacent to at most 2D events of the first
kind and 2mD events of the second; an event of the second kind to at most 4D and 4mD. In the
asymmetric local lemma take the weights x_1 = 2/m and x_2 = 2/(m(m − 1)). The condition for an event
of the second kind,

1/(m(m − 1)) ≤ x_2·(1 − x_1)^(4D)·(1 − x_2)^(4mD),

holds if (1 − 8D/m)(1 − 8D/(m − 1)) ≥ 1/2, in particular for m − 1 ≥ 32D; the condition for an event
of the first kind is weaker. For D = 2h this is m ≥ 64h + 1, for D = 4h it is m ≥ 128h + 1. Then with
positive probability no bad event occurs, that is, a completion exists. If m is below this bound, the
number of free rows is bounded by a constant, and a completion can be found by exhaustive search in
time independent of n. ∎

That a completion exists when there are enough free rows also follows from a general theorem on
conflict-free matchings (Coulson, Perarnau, 2017, Theorem 4): if in a bipartite graph with m vertices
in each part all degrees are at least (1/2 + ε)m and every edge lies in at most μm conflicting pairs,
then for m large enough there is a perfect matching without conflicting pairs (μ depends on ε). In
our case the vertices are the free rows and columns, the edges are the squares not attacked by the
pieces of P (the degrees are at least m − D), and the conflicting pairs are the pairs of squares that
attack each other diagonally (every square lies in at most D pairs). That theorem gives no explicit
constants; applying the local lemma directly to the nearly complete graph gives the bounds 64h + 1 and
128h + 1.

The constants were not optimised; the true bound is much lower. Exhaustive search over all admissible
partial placements on small boards (`count/complete_range.c`) gives the largest number of free rows
for which a non-completable placement still exists:

| range and number of diagonals | n = 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|------------------------------|--------|--------|--------|--------|--------|--------|--------|
| h = 1, one | 2 | 2 | 3 | 3 | 3 | 3 | 3 |
| h = 2, one | 3 | 3 | 3 | 4 | 4 | 4 | — |
| h = 3, one | 3 | 4 | 4 | 4 | 5 | 5 | — |
| h = 1, two | 3 | 4 | 4 | 4 | 5 | 5 | — |
| h = 2, two | 3 | 4 | 5 | 5 | 6 | 6 | — |
| h = 3, two | 3 | 4 | 5 | 5 | 6 | 6 | — |

For h = 1 and one direction, on boards of side up to 11 every admissible partial placement with four
or more free rows can be completed (for n = 11, 2.03·10⁹ partial placements were checked). In the
other rows of the table the value still grows with the board: the boards are small compared with the
range.

## 5.4. Number of placements on the empty board

Let T(n, h) be the number of placements of n pieces of range h on the empty n × n board. For h = 0 it
is n!, and for h ≥ n − 1 it is the number of semi-queen placements A099152(n) (one diagonal) or of queen
placements A000170(n) (two). The table gives the values for n = 10, 12 and 14; the column headings give
the number of diagonals ("one" or "two") and n. The values for all n ≤ 14, and the rows h = 2 (up to n = 23), h = 3 (up to n = 19) and h = 4 (up to n = 17), are in `count/range_all.txt`.

| h | one, 10 | one, 12 | one, 14 | two, 10 | two, 12 | two, 14 |
|----|---------|-----------|--------------|---------|-----------|--------------|
| 0 | 3628800 | 479001600 | 87178291200 | 3628800 | 479001600 | 87178291200 |
| 1 | 1468457 | 190899411 | 34361893981 | 479306 | 63779034 | 11661506218 |
| 2 | 660232 | 82948157 | 14574813942 | 93566 | 11230254 | 1935993604 |
| 3 | 332695 | 39474991 | 6671940717 | 32100 | 2937150 | 435427406 |
| 4 | 187514 | 20645594 | 3305519528 | 12000 | 830700 | 108701428 |
| 5 | 123799 | 11962009 | 1780135798 | 3896 | 274404 | 31486360 |
| 6 | 97193 | 7921210 | 1049954424 | 1752 | 97324 | 10249676 |
| 7 | 86384 | 6067013 | 696041450 | 1028 | 44132 | 3883684 |
| 8 | 82962 | 5214097 | 524053722 | 780 | 24052 | 1753312 |
| 9 | 82297 | 4845806 | 437451903 | 724 | 16336 | 878584 |
| 10 | — | 4721800 | 394812979 | — | 14392 | 543612 |
| 11 | — | 4698655 | 375850368 | — | 14200 | 410972 |
| 12 | — | — | 369158166 | — | — | 371116 |
| 13 | — | — | 367854835 | — | — | 365596 |

![Fig. 1. The number of placements T(n, h) on the empty board for n = 4, …, 14. Logarithmic scale; the left point of every line is the rooks (n!), the right point is the full range.](figures/fig1-en.png){width=6.4in}

*What is seen.* The first square of the diagonal removes the most: at n = 14 the ratio T(n, 0)/T(n, 1)
is 2.54 for one diagonal and 7.48 for two, and the limits for growing n are e and e². For one diagonal
this follows from the classical identity T(n, 1) = D(n) + D(n − 1), where D(n) is the number of
derangements (we checked it for n ≤ 14); for two diagonals the asymptotics n!/e² is given in the OEIS
entry A002464; the general case is Proposition 3 below. Every further square removes less. At n = 14 with one diagonal the number of placements
drops at successive steps by factors of 2.54, 2.36, 2.18, 2.02, 1.86, 1.70, 1.51, 1.33, 1.20, 1.11,
1.05, 1.02 and 1.00, and with two diagonals by factors of 7.48, 6.02, 4.45, 4.01, 3.45, 3.07, 2.64,
2.22, 2.00, 1.62, 1.32, 1.11 and 1.02. The whole diagonal reduces the number of placements 237 times
with one diagonal and 238 thousand times with two.

Call ln(n!/T(n, h)) the effect of the diagonal. At n = 14, ninety per cent of the effect of the full
diagonal is reached by h = 8 (one diagonal) and by h = 9 (two), and for n from 9 to 14 at a range
between 0.54n and 0.70n (Fig. 2). In this range there is no constant number of squares after which the
diagonal "switches on": the boundary grows with the board. The same scale — the range relative to the side of
the board — is seen in Proposition 2 and in the measurements of Section 8.4; this is an observation,
not a proved connection.

![Fig. 2. The share of the effect of the diagonal reached by range h: ln(n!/T(n, h)) as a percentage of its value at full range. The horizontal dashed line is 90%. The black dashed curve is the share of the pairs of squares of a diagonal at distance at most h for n = 14.](figures/fig2-en.png){width=6.4in}

*Where the 90% comes from: counting pairs.* There are exactly (n − t)² pairs of squares of one diagonal
at distance t: distant pairs are few. In a random placement of rooks a given pair of squares is occupied
with probability 1/(n(n − 1)), so the mean number of pairs of pieces attacking each other diagonally at
distance at most h is

λ(n, h) = Σ (n − t)²/(n(n − 1)), the sum over t from 1 to h,

for one direction and twice that for two. The share λ(n, h)/λ(n, n − 1) is close to 1 − (1 − h/n)³ and
reaches 90% at h ≈ 0.54n. For one diagonal the range at which 90% of the effect is reached coincided
with the range at which 90% of the pairs are reached for every n from 9 to 14 (h = 5, 6, 6, 7, 7, 8). For
two diagonals it is one square larger for n from 10 to 14 (7, 7, 8, 8, 9 against 6, 6, 7, 7, 8). So half
of the diagonal is almost as good as the whole because the far half accounts for a small part of the
possible attacks.

The effect itself is larger than the mean number of pairs. At n = 14 the ratio ln(n!/T(n, h))/λ(n, h)
grows from 1.00 at h = 1 to 1.22 at full range for one diagonal and from 1.08 to 1.38 for two
(`count/pair_count.py`). In the limit at full range the effect equals 0.944n for queens (Simkin, 2023;
counting pairs gives 2n/3) and 0.422n for semi-queens according to the preprint of Oakwood (2026;
counting pairs gives n/3). Counting pairs is a heuristic. It is exact only for a fixed range
(Proposition 3), and the law by which the share of the effect depends on h/n on large boards remains
open (Section 10, question 9).

**Proposition 3.** For a fixed h ≥ 0 and n → ∞ the ratio T(n, h)/n! tends to e^(−h) for one direction
of the diagonal and to e^(−2h) for two.

*Proof* (standard: sums over sets of events and the Bonferroni inequalities). Let σ be a uniformly
random permutation, with pieces on the squares (i, σ(i)). An event is "the pieces in rows i and i + t
attack each other diagonally": σ(i + t) = σ(i) + t, and for the second direction σ(i + t) = σ(i) − t;
here 1 ≤ t ≤ h. For every t and every direction there are n − t events, each of probability
(n − t)/(n(n − 1)), so the sum of the probabilities S_1 = λ(n, h) tends to λ = h (one direction) or
λ = 2h (two). Let S_r be the sum, over all sets of r events, of the probabilities that all the events
of the set occur. We show that S_r → λ^r/r! for every r.

The number of sets in which the rows of all r events are pairwise distinct is (λn)^r/r!·(1 + O(1/n)),
and each has probability n^(−r)(1 + O(1/n)): the values of σ in the 2r rows are given by r numbers, and
almost all such tuples of numbers give 2r distinct values. The contribution of these sets tends to
λ^r/r!. For the other sets consider the graph whose vertices are the rows and whose edges are the
events. The rows of a connected component lie in a window of height at most h(v − 1), where v is the
number of its rows, and all the values of σ in the component are determined by one of them. Hence
there are O(n^c) sets with a given shape of the graph and each has probability O(n^(c − v)), where c is
the number of components and v the total number of rows; their contribution is O(n^(2c − v)). If some
component has more than two rows, then 2c − v ≤ −1. If every component has two rows but there are more
events than components, then some two events concern the same pair of rows and different directions,
and they are incompatible. For given r and h there are finitely many shapes, so the contribution of the
other sets is O(1/n).

By the Bonferroni inequalities the probability that no event occurs is at most the sum Σ (−1)^r S_r
over r from 0 to R for even R, and at least that sum for odd R. Passing to the limit first in n and
then in R gives e^(−λ). ∎

For h = 1 the statement is classical: for one diagonal it is the identity with derangements, for two it
is a result of Kaplansky (1944; from secondary sources). For pieces that attack diagonally only at
distance exactly k the limits n!/e and n!/e² with corrections are known (Tauraso, 2006; OEIS entries
A110128, A117574, A189281). We did not find the statement for all distances from 1 to h at once in the
literature; it follows by the same standard argument, and we do not claim novelty. The convergence is
slow: for finite n the mean number of pairs is below its limit by about h²/n per direction. For two
diagonals and h = 2 the ratio T/n! equals 0.0222 at n = 14 and 0.0201 at n = 24 (from A396796), the
limit being e^(−4) = 0.0183; extrapolating the exact terms of A396796 by a polynomial in 1/n gives
between 0.0182 and 0.0186. A Monte Carlo count on 100 × 100 and 400 × 400 boards agrees with the limit
(`count/mc_limit.py`): at n = 400, h = 2 and one diagonal the share is 0.1355 ± 0.0005 against
e^(−2) = 0.1353.

*Which rows are known.* Every row of the table for a fixed h is a sequence in n.

| range | one diagonal | two diagonals |
|--------------|--------------------|--------------------|
| h = 1 | OEIS A000255 with the index shifted by one | OEIS A002464 (Hertzsprung's problem) |
| h = 2 | not found | OEIS A396796 (D. Ngo, 2026; terms up to n = 24 by M. Fuller) |
| h = 3 and h = 4 | not found | not found |
| h ≥ n − 1 | OEIS A099152 | OEIS A000170 |

The search of the OEIS by terms was done on 18 December 2026; the rows with h ≥ 5 were not checked. The
OEIS has related sequences in which only the distance exactly k is forbidden: the triangle A333706 for
two diagonals and A189281–A189284 for one (k from 2 to 5). In our setting all distances from 1 to h are
forbidden at once. For a single forbidden shift there are formulas and a general counting method
(Tauraso, 2006; Spahn, Zeilberger, 2023). The generalization of Hertzsprung's problem by Claesson
(2022) concerns adjacent positions and does not extend to distances greater than one (according to the
abstract).

*How the numbers were obtained and checked.* For n ≤ 11 — exhaustive search (`count/counts_range.c`);
for n = 12, 13 and 14 — a row-by-row dynamic program (`count/counts_range_dp.c`) whose state is the set
of occupied columns together with the columns of the last h rows. The dynamic program agrees with the
exhaustive search for n ≤ 11; the values for n = 12, 13 and 14 are confirmed by a second, separately
written exhaustive search (`count/time_range.c`). For h = 1 and for the full range the values agree with the
known sequences, and the row h = 2 for two diagonals agrees with A396796 for n ≤ 23. The comparison
with A396796 exposed an error in the first version of the dynamic program for n ≥ 16 (the number of
column 15 coincided with an internal marker); the error is fixed, and it did not affect the values for
n ≤ 14.

*Extending the rows.* On the author's server the same dynamic program extended the rows h = 2 to
n = 23, h = 3 to n = 19 and h = 4 to n = 17 for both numbers of diagonals
(`count/results/range_droplet/`); the largest computation, h = 2 at n = 23, took 36 to 40 minutes and
about 12 GB of memory. For two diagonals and h = 2 all 9 new values agree with A396796; for the other
rows there is no check by another method for n ≥ 15, apart from internal consistency (T decreases as h
grows). The ratio of T(n, h)/n! to the limit of Proposition 3 at the largest n is 1.14 (one diagonal,
h = 2), 1.37 (h = 3), 1.81 (h = 4); 1.10, 1.55 and 2.72 for two diagonals. It decreases with n in all
six rows, but slowly.

*Work of backtracking.* As a reference point we measured the work of a plain backtracking search that
counts all placements row by row (`count/time_range.c`; a node is a placed piece).

| | rooks | h = 1 | h = 2 | h = 4 | full range |
|----------------------------|----------|----------|----------|----------|-------------|
| one diagonal: nodes at n = 13 | 1.69·10¹⁰ | 7.25·10⁹ | 3.39·10⁹ | 9.76·10⁸ | 2.64·10⁸ |
| one diagonal: growth from n = 12 to n = 13, times | 13.00 | 12.84 | 12.57 | 11.71 | 8.63 |
| two diagonals: nodes at n = 13 | 1.69·10¹⁰ | 2.68·10⁹ | 5.60·10⁸ | 5.89·10⁷ | 4.67·10⁶ |
| two diagonals: growth from n = 12 to n = 13, times | 13.00 | 12.83 | 12.13 | 9.90 | 5.46 |

For rooks the number of nodes grows almost exactly n times from the board n − 1 to the board n. For a
fixed h the growth factor is close to n, and in the measured range its lag behind n on the whole
decreases as the board grows (one diagonal, h = 1: 0.22, 0.19, 0.18, 0.16 for n = 10, …, 13; two
diagonals, h = 4: 3.68, 3.71, 3.39, 3.10). At full range the factor is noticeably smaller than n and
falls further behind. A diagonal of fixed range shortens the search but leaves the character of its
growth the same; it changes only when the range grows with the board. This is a measurement of one
algorithm on the empty board, not a statement about the complexity of the problems of Section 5.1. The
number of placements itself, for a fixed h, grows as n!/e^h for one diagonal and as n!/e^(2h) for two
(Proposition 3).

## 5.5. Verification by code

The construction of Theorem 4 is implemented in `code/range_reduction.py`; the log is
`code/range_verify.log`.

| what was compared | instances | discrepancies |
|------------------------|------------|---------|
| number of valid matchings before and after Lemma 6; properties of the strict normal form | 2000 (1249 with pairs) | 0 |
| properties of the board (Lemmas 7 and 8) and the number of placements on the board against the number of valid matchings; h = 1, 2, 3, 4; one and two directions | 1800 boards, side up to 150 | 0 |
| answer for the full board (CaDiCaL, constraint "at most one piece on h + 1 consecutive squares of a diagonal") and for the source problem | 240 boards | 0 |
| satisfiability of the formula and solvability of the constructed board | 240 formulas (210 satisfiable) | 0 |

## 5.6. What is known

The literature search for this section was made on 19 December 2026; the queries, the sources and the
level at which each source was checked are in the report `literature/range_search.md`. We did not find
Theorem 4. The closest results we found:

- *The Parks puzzle* (also known as Star Battle; a special case is the LinkedIn game Queens): one
  piece in every row, column and coloured region, pieces not adjacent even diagonally. It is
  NP-complete (Minevich, Cunningham, Karan, Gyllinsky, 2024). This is the two-sided case h = 1 with an
  additional condition on regions, and the proof there is built entirely on the regions; the paper
  does not address the variant without regions and with blocked squares (the text was read through an
  extraction tool). The generalization of the sequence A002464 in that paper goes by the number of
  pieces per row and column, not by range (according to the abstract).
- *Queens of bounded range with walls.* Martin (2007): on a rectangular board of white and black
  squares, place m queens on white squares; black squares block the lines of attack. The problem is
  NP-complete (by a reduction from planar 3-SAT) and remains NP-complete when a queen attacks at most
  two squares away in any direction. The differences from Theorem 4: the number of pieces is given by
  the number m, not by the condition "one in every row and column"; walls interrupt the attack; the
  range is bounded in all directions, whereas ours is full along the row and the column.
- *Boards with holes.* Finding a largest set of mutually non-attacking queens on a polyomino is
  NP-complete, and counting such sets is #P-complete (Langlois-Rémillard, Müßig, 2026); for rooks the
  search is polynomial (Alpert, Roldán, 2021). There the pieces do not attack across holes, and the
  hardness comes from the shape of the board.
- *Tomography with a non-adjacency condition.* Reconstructing a zero-one matrix from its row and
  column sums under the condition that the ones are not adjacent, for several kinds of adjacency
  (Costa, Jarray, Picouleau, 2005; Brunetti, Costa, Frosini, Jarray, Picouleau, 2007 — according to
  the abstracts); with the condition "every one has exactly one neighbour" the problem is NP-complete
  (Frosini, Picouleau, Rinaldi, 2008); with window constraints the complexity depends on the kind of
  window (Alpers, Gritzmann, 2017). In these papers the row and column sums are arbitrary and there
  are no blocked squares; the case "all sums equal 1, some squares blocked", to which Problem B_h
  corresponds, is not singled out in them. We did not read the full texts of the first two papers.
- *Matchings with a proximity constraint.* Manurangsi, Segal-Halevi, Suksompong (2023): the vertices
  of one part of a bipartite graph lie on a line, and the matched vertices of this part must be more
  than s apart. For every fixed s ≥ 1 it is NP-hard to decide whether there is such a matching that
  covers the other part. The constraint there concerns one part; ours concerns the row and the column
  at once.

Theorem 4, like Theorems 2 and 3, is obtained from matching with conflicting pairs of edges
(Section 4.2); the reductions in the papers listed above are different.

The qualitative part of Proposition 2 follows from the theorem of Coulson and Perarnau (2017), see
Section 5.3; it is also a standard application of the local lemma for permutations. We regard only the
explicit constants and the data of the exhaustive search as new. For queens of full range the
completion problem has been studied separately (Glock, Munhá Correia, Sudakov, 2022).

Numbers of placements on the empty board for a rook with an added short move are collected by
Kotesovec (2013) and in the OEIS. The piece of range 2 with two diagonals appeared in the OEIS in
September 2026 as a counting problem (A396796, Section 5.4); the entry has no formula, no asymptotics
and nothing about complexity. We did not find the observation about the range at which 90% of the
effect of the diagonal is reached in the literature; its explanation by counting pairs (Section 5.4)
is elementary.

The search does not prove that no such results exist.

# 6. Queens

From the literature (Gent, Jefferson, Nightingale, 2017; checked against the full text): queens
completion is NP-complete and #P-complete (Theorem 37), and so is the blocked-squares problem
(Corollary 38). The reduction goes from restricted 1-in-3-SAT through a problem with excluded
diagonals of both directions and prescribed sets of rows and columns (their Problem 4); the four
steps of the chain (Theorems 36, 23, 19, 13) preserve the number of solutions. The gadgets use both
diagonal directions: sum-diagonals link the gadgets, difference-diagonals are excluded inside the
clause gadget. The authors do not ask whether the second direction is needed and do not consider
pieces weaker than a queen. One direction is enough for hardness: on a sub-board this follows from
results of discrete tomography (Brunetti et al., 2008), on the whole board from Theorems 2 and 3; and
with blocked squares one square of the diagonal is enough (Theorem 4).

# 7. Toroidal board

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

Part (1) goes back to Euler (1782): the cyclic Latin square of even order has no transversal
(Wanless, 2011, Theorem 2.2, with generalisations). Placements of semi-queens on the torus are the
transversals of the cyclic Latin square and the orthomorphisms of the integers modulo n (Eberhard,
Manners, Mrazović, 2019). Part (3) is an elementary observation: we did not find it stated
explicitly; it follows from the description of the dependencies between the lines of a 3-net by
characters (Moorhouse, 1991, Theorem 4.2 and Corollary 4.3). More precisely, the system modulo m is
inconsistent if and only if m is divisible by the largest power of two dividing n; a certificate
modulo that power is contained in the proof of Hall and Paige (1955, Theorem 5). Checked by code for
even n from 2 to 40.

# 8. Measurements: where hardness shows in practice

## 8.1. Method

For each step and kind of input, random instances were generated near the threshold (about half have
a solution). For each: the answer (CaDiCaL 1.5.3; if its limit is exhausted — backtracking, then
CP-SAT), the local check (a line with no allowed square or with one), counting (linear program), the
check modulo 2, and the number of steps of backtracking without memory. An "invisible" instance has
no solution yet passes all three checks. Predictions were committed before the runs; those that
failed are listed in `queens/LADDER.md`. 40–100 instances per point. Unlike the generators of Gent
and co-authors (2017, Section 5), which keep at least four free squares in every row and column, ours
do not reject empty or nearly empty lines: these are caught by the local check. CaDiCaL conflict
counts depend on the encoding of the at-most-one constraints; we use the pairwise encoding (for every
line, one clause for every pair of its squares).

## 8.2. Summary table

| step | input | worst case | at threshold: invisible among unsolvable | median backtracking steps at threshold |
|----------|----------|----------------|--------------|--------------|
| rooks | blocked squares | P | 0 % | at most 35 (maximum) |
| one diagonal | blocked squares | NP-complete (Theorem 2) | 3–10 % | no growth up to n = 40 |
| part of the second diagonal (share q) | blocked squares | NP-complete | over the whole grid at n = 20: 2 → 7 → 14 → 18 → 33 % for q from 0 to 1 | grows with q |
| queens | blocked squares | NP-complete (Gent et al.) | 90–93 % at n = 40–56 | 49,501 (n = 40) → 1,077,866 (n = 56) |
| one diagonal | excluded diagonals, whole board | open; in P if the binary X-ray conjecture holds (Section 4.8) | 26–31 % | 43,607 at n = 16 |
| queens | excluded diagonals, whole board | NP-complete with prescribed sets of rows and columns (Gent et al.); the whole board is not addressed there | 61–78 % | 393 (n = 12), 6010 (16), 193,943 (20) |
| torus, one diagonal (obligatory) | blocked squares | open | 6 → 34 % (n = 11 → 23) | 11 → 85 |
| torus, queens | blocked squares | open (Brunner et al., 2025) | 65–100 % | 46 → 13,749 (n = 13 → 23) |

## 8.3. Observations

1. **Worst case and random instances differ.** With one diagonal the problem is NP-complete, but with
   randomly blocked squares almost all unsolvable instances are caught by cheap checks, and
   backtracking does not grow up to n = 40. On such instances hardness appears with the second
   diagonal, and smoothly: the share of invisible instances grows with the share of second-direction
   diagonals that count. The position of the threshold for queens is known: in Gent et al. (2017,
   Section 5.2) the transition lies at κ ≈ 0.97, that is, at about 6.5·n^0.03 free squares per row
   (n up to 60).
2. **With excluded diagonals one diagonal is already hard for backtracking and CDCL.** At n = 16 the
   median at the threshold is 43,607 backtracking steps — more than for queens (6010); on some
   instances CaDiCaL needs up to 775 thousand conflicts. At the same time counting refutes most
   unsolvable instances at once (185 of 218 at n = 12, 127 of 170 at n = 16). This is the known gap
   between resolution and counting arguments: the pigeonhole principle needs exponential resolution
   refutations, while cutting planes refute it in polynomial time (Buss, Nordström, 2021). The
   measurements do not show hardness of the problem itself: the criterion derived from the binary
   X-ray conjecture (Section 4.8) gave the correct answer on all 2400 instances of this row
   (n = 12, 16, 20).
3. **Queens at the threshold are almost invisible to cheap checks**; backtracking grows on average
   2.3 times per four squares of side (n from 24 to 56), i.e. roughly as 1.23^n; this is consistent
   with the 2^Ω(n) lower bound under ETH for boards with blocked squares and with the O\*(8^n) upper
   bound (Brunner et al., 2025).

## 8.4. The ladder of diagonal range

The third ladder answers the question from which range the diagonal is noticeable on random
boards (Section 5 answers it for the worst case). The piece attacks h squares along the diagonal; one
diagonal or two; n = 12, 16, 20, 24; the share of allowed squares p from 0.10 to 0.60 in steps of
0.025; 100 instances per point, 142,800 in total (`queens/ladder3.py`; the predictions committed
before the run are in `queens/PREDICTIONS3.md`, the full table in `queens/range_table.md`). All
answers were obtained by CaDiCaL within its limit. The threshold p* is the share of allowed squares at
which half of the instances are solvable; invisible instances are counted at the grid point nearest to
the threshold.

| h | one diagonal: threshold | one: invisible, % | two diagonals: threshold | two: invisible, % | two: median backtracking steps |
|----------|------------|------------|------------|------------|------------|
| 0 | 0.168 | 0 | 0.168 | 0 | 24 |
| 1 | 0.173 | 0 | 0.177 | 0 | 7 |
| 2 | 0.173 | 0 | 0.177 | 0 | 8 |
| 3 | 0.174 | 0 | 0.173 | 2 | 24 |
| 4 | 0.173 | 0 | 0.188 | 3 | 24 |
| 5 | 0.168 | 0 | 0.191 | 11 | 25 |
| 6 | 0.182 | 0 | 0.195 | 17 | 31 |
| 8 | 0.177 | 2 | 0.213 | 56 | 41 |
| 23 (full) | 0.195 | 7 | 0.271 | 89 | 960 |

The table above is for n = 24. The share of invisible instances among unsolvable ones with two diagonals,
for all sizes, %:

| h | n = 12 | n = 16 | n = 20 | n = 24 |
|----------------|----------------|----------------|----------------|----------------|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 2 | 0 | 0 | 0 |
| 2 | 7 | 6 | 4 | 0 |
| 3 | 12 | 11 | 3 | 2 |
| 4 | 31 | 19 | 7 | 3 |
| 5 | 54 | 37 | 20 | 11 |
| 6 | 56 | 31 | 36 | 17 |
| 8 | 64 | 53 | 36 | 56 |
| n − 1 | 91 | 92 | 96 | 89 |

A median number of backtracking steps equal to n means that a solution was found without backtracking;
a value below n means that at this grid point more than half of the instances are unsolvable and the
search detects this at once.

1. **One square of the diagonal is not noticeable on random boards.** At h = 1 the threshold moves by
   at most 0.02 (by 0.021 at n = 12), and of the 4466 unsolvable instances with h = 1 the local check,
   counting and parity together missed six. In the worst case the problem is already NP-complete at h = 1 (Theorem 4).
2. **One diagonal stays easy at every range**: the threshold rises by 0.03–0.06, at most 14 % are
   invisible, and backtracking does not grow.
3. **With two diagonals hardness builds up gradually.** The share of invisible instances passes
   10 % at h = 3 on the 12 × 12 and 16 × 16 boards and at h = 5 on the 20 × 20 and 24 × 24 boards, and
   becomes dominant when the range is comparable with the side of the board. Backtracking grows only at
   full range: at n = 24 the median is 960 steps against 24 for rooks.
4. **What matters is the range relative to the side, not the number of squares.** Half of the rise of
   the threshold is reached at h = 5 (n = 12 and 16), at h = 8 (n = 20), and only at full range
   (n = 24).

The predictions about monotonicity of the threshold, the small rise with one diagonal, the growth of
backtracking and the exactness of counting for rooks held. Three specific ones failed: at n = 24 the
threshold for two diagonals rose by 0.103 (at least 0.12 was expected), and at n = 20 the midpoint of
the rise fell at h = 8 (3–6 was expected); at n = 12 the shift of the threshold at the first step is
0.021 (at most 0.02 was expected); with one diagonal of full range at n = 20, 13 % are invisible (at
most 8 % was expected). The comparison is in `queens/range_eval.txt`.

# 9. Number of placements: new terms of A099152

## 9.1. What is known

A099152(n) is the number of placements of n semi-queens on the empty board, equivalently the number
of permutations with pairwise distinct p(i) − i. On 18 December 2026 the OEIS entry has 23 terms,
n from 0 to 22: a(14)–a(18) were added by Wanless (2010), a(19)–a(21) by W. Schubert (2011–2012),
a(22) = 162620408199641115 by V. Jovovic (5 December 2026). A counting method is published only for
n ≤ 18: transversals were enumerated and grouped by the sets of occupied diagonals (Cavenagh,
Wanless, 2010). The only program in the OEIS entry is a memoised recursion that gives the terms up
to n = 12; the formula of Pratt (2016) needs about n·8^n operations. How a(19)–a(22) were obtained we
could not establish from open sources.

*Asymptotics.* Bowtell and Keevash (2021) remark that their method should give, for the ordinary
board, the lower bound ((1 + o(1))·n/e²)^n. Kotesovec (2013) fitted the approximation
1.55·n!·0.656^n to the known terms (from a secondary source). In October 2026 the site Piece of DIY
published the numerical estimate 1.59·n!·0.6555^n: the rate comes from a limit-shape calculation and
the multiplier from a Monte Carlo count on boards up to 512 × 512; this is a measurement, not a proof.
On 12 December 2026 the preprint of Oakwood (certXiv:2612.00063) appeared; it claims the theorem
a(n) = n!·exp(nV + o(n)), where V is the value of a variational problem and
ρ = e^V = 0.6554531858683474… The status of this result must be stated. By the preprint's own
account, the arguments, the programs and the formalization were produced with the help of AI, and
there was no human refereeing. In Lean 4 the existence of the limit and the bounds −1/2 ≤ V ≤ −0.4085
are formalized; the decimal digits of ρ come from a separate program in rational arithmetic. The
preprint's page shows the verification tier TCB-3 instead of the tier TCB-0 declared by the author:
the automatic replay of the formalization ended with an error. The subexponential factor and the
convergence of the ratios of consecutive terms are left open in the preprint. Of the known terms of
the sequence the preprint uses only a(4). We did not verify the theorem; Section 9.5 shows that the
known terms and the new terms agree with it.

## 9.2. Method

The idea comes from the author's work on counting queen placements (Cherepanov, 2026, ColorSplit):
the squares are split into two classes so that pieces of different classes do not attack each other
diagonally and are linked only through rows and columns. Then the number of placements is a sum over
sets of rows R and columns C of the products "number of sets of the first class on (R, C)" × "number
of sets of the second class on the complements", and the parts are joined by an exact-key lookup.
Queens have two diagonal directions, and only the chessboard colouring works. Semi-queens have one
direction, and the diagonals themselves can be split — in any way. We split them into the upper ones
(c − r ≥ 1), the main one (c − r = 0) and the lower ones (c − r ≤ −1).

Let F(R, C) be the number of admissible sets on the upper diagonals that occupy exactly the rows R
and the columns C. After transposing the board the lower part is the same function, so

a(n) = Σ F(R, C) · [ F(C̄, R̄) + Σᵣ F(C̄ ∖ {r}, R̄ ∖ {r}) ],

where the outer sum is over all pairs (R, C), the inner one over the r that lie neither in R nor in
C, and the bar denotes the complement. The first term counts the placements without a piece on the
main diagonal, the second those with one piece (r, r).

As in ColorSplit, the sets of one part are collected in a table indexed by (R, C). Here F is
conveniently computed diagonal by diagonal, from the farthest to the nearest,

F_d(R, C) = F_{d+1}(R, C) + Σᵣ F_{d+1}(R ∖ {r}, C ∖ {r + d}),   d = n − 1, …, 1,

and sets with the same (R, C) are merged. Every diagonal carries at most one piece, so distinctness
of the diagonals is ensured by the order of the sweep and the occupied diagonals need not be stored.
The split "above and below the main diagonal" also gives a strong cut. The displacement sum
s = ΣC − ΣR of the upper part equals that of the lower part, and m pieces on distinct lower diagonals
give a sum of at least m(m + 1)/2. A state is discarded if no continuation reaches this bound. The
cut is almost exact: at n = 18 it leaves 7.52 million states in the last layer, of which 7.27 million
are actually needed (experiment `count/experiments/dp2.c`).

The states are kept in "buckets" (layer d, number of pieces j, displacement sum s). The bucket
(d, j, s) is built from the buckets (d + 1, j, s) and (d + 1, j − 1, s − d), so the computation goes
in increasing s, only a narrow band of buckets lies on disk, and memory holds one bucket or a part of
it per thread. The reflection (r, c) → (n − 1 − c, n − 1 − r) preserves every diagonal; one
representative of each pair of states is stored. The program is `count/sqcount.c`.

For comparison we also made a direct transfer of ColorSplit to one diagonal: colouring by the parity
of c − r, enumeration of the sets of one colour one by one, the parity law, no symmetries
(`count/experiments/semi_cs.c`).

| n | direct transfer: search steps | time, s | `sqcount`: states | time, s |
|----|------------|--------|------------|--------|
| 14 | 1.99·10⁸ | 2.5 | 1.03·10⁵ | 0.1 |
| 15 | 1.22·10⁹ | 15 | 4.03·10⁵ | 0.2 |
| 16 | 8.15·10⁹ | 102 | 9.20·10⁵ | 0.3 |

The number of steps of the direct transfer grows 6–7 times per unit of n, the number of states about
three times on average.

## 9.3. Checks

1. All known terms a(1), …, a(22) are reproduced.
2. The partial sums over the triples "number of pieces above the main diagonal, sum of their
   displacements, whether there is a piece on the main diagonal" for n ≤ 12 coincide with an
   independent enumeration of all placements (`count/brute_sums.c`).
3. The first version of the program (without splitting buckets), the working version, and the working
   version with buckets split into 8 parts and a threshold of 2000 records give identical partial
   sums for n ≤ 17.
4. A check modulo 4. The symmetries of the problem are the transposition T, the rotation by 180° and
   their product (which preserves every diagonal, so only the anti-diagonal is fixed by it). Hence
   a(n) ≡ fixT + fixR − 1 (mod 4), where fixT and fixR are the numbers of placements symmetric under
   T and under the rotation. They are counted by a separate program (`count/sym_mod4.c`). The
   formula agrees with all known terms (n from 1 to 22) and with the new one: fixT = 4,815,002,197,
   fixR = 861,237,693, hence a(23) ≡ 1 (mod 4), as obtained. The symmetric placements for n = 23 were
   counted while the value of a(23) was not yet known. For n = 24 (the author's server):
   fixT = 2,430,145,085, fixR = 9,106,121,793, hence a(24) ≡ 1 (mod 4), as obtained.
5. The forecast committed before the run (`count/PREDICTIONS.md`): the ratio a(23)/a(22) = 15.08 ± 0.02 (the
   ratios of consecutive terms grow almost linearly, in steps of about 0.655). Obtained: 15.0824. The
   step 0.655 coincides with the rate ρ of the preprint of Oakwood (2026), which we did not know of
   when the forecast was written.
6. The forecasts for a(24) committed before the result: the ratio a(24)/a(23) = 15.74 ± 0.04 (18
   December) and, from the rate ρ, between 15.7369 and 15.7383 (19 December, commit c58f238). Obtained:
   15.73770; both held.
7. A recount of a(23) with the same program on the author's server (8 threads, 16 bucket parts) gave
   the same value, the same number of states (3,111,473,537) and the same largest bucket. This checks
   reproducibility on another machine; it is not an independent recount.
8. For n = 24 the first rounds (s from 78 to 81) of the computation on the author's server and of the
   cloud run gave the same numbers of states and the same largest bucket.

## 9.4. Results

**New terms: a(23) = 2,452,698,322,587,379,741 and a(24) = 38,599,821,607,389,728,249.**

| n | a(n) | states | time on two cores | memory | disk |
|----|------------------------|----------|----------------|----------|--------|
| 21 | 11271715349614463 | 3.25·10⁸ | 174 s (first version) | 1.1 GB | 2.5 GB |
| 22 | 162620408199641115 | 7.51·10⁸ | 266 s | 3.0 GB | 2.3 GB |
| 23 | **2452698322587379741** | 3.11·10⁹ | 33 min | 1.1 GB | 9.3 GB |
| 24 | **38599821607389728249** | 7.20·10⁹ | 93 min (author's server, two threads) | up to 2.2 GB | 20.9 GB |

For n = 23 the buckets were split into 8 parts, for n = 24 into 16; the time for n = 23 was measured while other computations were running on the same machine. The partial sums for n = 22 and 23 and the log of rounds for n = 24 are in `count/results/`.

## 9.5. Caveats

The values of a(23) and a(24) come from a single program. a(23) is supported by the reproduction of the 22 known terms, by the
agreement of the partial sums with exhaustive enumeration for small n, by the check modulo 4 with a separate
program, and by the forecast. A recount with the build that does not use the symmetry (all states are stored, twice as many; the `-DNOSYM` switch) gave the same value of a(23) and the same 290 partial sums.
There is no independent recount by another method and another program yet, and one is needed before a submission
to the OEIS. A natural way is the direct transfer of ColorSplit to one diagonal on a GPU: a different algorithm and
different code. By the measurements of the prototype it is much more expensive than counting queens: at n = 14 it
makes 15 times more search steps than the same prototype for queens (8 times at n = 12), and the ratio grows
with n.

The method keeps the states on disk. The number of states grows about 9 times per two steps of n (4 times when
passing to odd n and 2.3 times when passing to even n), and so do the time and the disk space. The counters are
64-bit with an overflow check; there was no overflow at n = 23 and 24. For a(24) the checks are the same except the recount without
the symmetry: the check modulo 4 and the forecast.

*Agreement with the growth rate.* The known terms and the new terms agree with the value
ρ = 0.6554531858… of the preprint of Oakwood (2026). The ratio a(n)/a(n − 1) exceeds nρ by 0.0083,
0.0074, 0.0073 and 0.0069 for n = 20, 21, 22 and 23, and the quantity n²·(a(n)/(nρ·a(n − 1)) − 1) lies
between 0.22 and 0.26 for n from 17 to 23. The multiplier C(n) = a(n)/(n!·ρ^n) grows slowly: 1.5661,
1.5705, 1.5713, 1.5721 and 1.5729 for n = 16, 20, 21, 22 and 23. Extrapolation under the assumption
C(n) = C + d/n gives, from consecutive pairs, values between 1.587 and 1.590, in agreement with the
numerical estimate 1.59 (`count/growth_check.py`). This is agreement, not a proof: the rate is taken
from an unrefereed preprint, and the existence of a constant multiplier has not been proved. From
these data a forecast was committed in `count/PREDICTIONS.md` on 19 December 2026, before the result
was obtained: a(24)/a(23) lies between 15.7369 and 15.7383. Obtained: 15.73770; at n = 24 the quantity
n²·(a(n)/(nρ·a(n − 1)) − 1) equals 0.250, and C(24) = 1.5736.

# 10. Open questions

1. Excluded diagonals of one direction on the whole board. This is the known open problem on binary
   X-rays of permutations (Brunetti et al., 2008; Nordh, 2017, Problem 14); the conjecture of
   Bebeacua, Mansour, Postnikov and Severini (2005) implies a polynomial algorithm (Section 4.8), so
   NP-completeness should not be expected here. The question is to prove the conjecture or to find an
   algorithm that does not depend on it. The measurements indicate hardness for backtracking, not for
   the problem.
2. The toroidal board with one obligatory diagonal and blocked squares (transversals of the cyclic
   Latin square through allowed cells). We found no complexity results; only combinatorial theorems
   on completing short partial transversals are known (Kuhl, McGinn, Schroeder, 2021).
3. How far the board in Theorems 2 and 3 can be shrunk, and how many pieces must be pre-placed for
   completion to stay hard (for queens, for all sufficiently large n any n/60 mutually non-attacking
   pieces can be completed, while some sets of about n/4 pieces cannot: Glock, Munhá Correia,
   Sudakov, 2022).
4. Why randomly blocked squares with one diagonal give easy instances: is there an algorithm that is
   polynomial on average.
5. Whether the whole-board statements (blocked squares, completion) are in the literature: the
   sub-board problem is known (Section 4.1); sources behind paywalls have not been examined, first of
   all the original of Hulett, Will, Woeginger (2008).
6. Excluded diagonals of both directions on the whole board (queens): Gent and co-authors prove
   NP-completeness only with prescribed sets of rows and columns; for the whole board, which their
   generator of hard instances uses, we do not know the complexity.
7. Completion with growing range: for fixed h it is polynomial (Proposition 2), for h = n − 1 it is
   NP-complete (Theorem 3). At which growth rate of h(n) does hardness appear? And what is the exact
   bound on the number of free rows in Proposition 2 (for h = 1 and one direction the exhaustive
   search points to 4)?
8. An independent verification of the growth rate of A099152 claimed in the preprint of Oakwood
   (2026), and the question of the constant multiplier (about 1.59 from the known terms; Section 9.5).
   Confirmation of the new terms by an independent method.
9. The sequences T(n, h) for a fixed h ≥ 2 (Section 5.4): a formula or a recurrence, and the
   corrections to the limit of Proposition 3. A range that grows with the board: does the limit Φ(α) of
   ln(n!/T(n, αn))/n exist, and what is it? Only its values at α = 1 are known: 0.944 for queens
   (Simkin, 2023) and, by the preprint of Oakwood (2026), 0.422 for semi-queens. Counting pairs gives
   the approximation (1 − (1 − α)³)/3 per direction; for n from 9 to 14 it correctly predicts the
   range that gives 90% of the effect of one diagonal.

# 11. Relation to previous work

Problem CPM (matching with conflicting pairs of edges), on which the proofs of Theorems 2–4 are
built, is classical: its NP-completeness was proved by Itai and Rodeh (1977) and by Itai, Rodeh and
Tanimoto (1978), see Section 4.2. What is new here is its transfer to the board: conflicting pairs of
edges become squares on one diagonal.

The counting method of Section 9 grew out of the author's ColorSplit work on the number of queen
placements (Cherepanov, 2026). There the board is split into white and black squares, which interact
only through rows and columns; here it is split into the parts above and below the main diagonal,
which interact in the same way. The programs and values of ColorSplit are not used here, only the
splitting idea.

# 12. Code and data

The programs, the logs of the checks and the measurement data accompany the paper as one archive. Paths
in the text are relative to the root of the archive: `code/` — the reductions of Theorems 2–4 and their
verification; `count/` — the counting of A099152 and of the numbers T(n, h), the partial sums, and the
forecast recorded before the runs; `queens/` — the three measurement ladders with the data and the
predictions; `literature/` — the reviews and the report on the literature check; `lib/` — the shared
module and the exact cover solver; `paper/` — the source text of the paper, the figures and the build
script. The working notes in these folders are in Russian.

# 13. Author contributions and use of AI

All of this research was done with the help of Claude, an AI model developed by Anthropic, in December
2026. In short, the paper reports the author's ideas, checked and implemented with Claude.

- **Ideas.** The author set the goal and the direction of the research and proposed its central ideas:
  to go from the simple to the hard and find the step at which NP-completeness appears, from rooks
  through one diagonal to queens; to shorten the diagonal, letting the piece attack 1, 2, …, n squares,
  in order to see where the diagonal becomes a problem; to look at how the number of placements and the
  work of backtracking depend on the range on boards of different sizes; and to carry the
  board-splitting idea of ColorSplit over to one diagonal and extend the sequence A099152.
- **OEIS search and literature.** The author searched the OEIS for the rows T(n, h). The author
  pointed out the preprint of Oakwood (2026) on the growth rate of A099152; the search made by Claude
  had missed it.
- **Large computations.** On a rented server (DigitalOcean, 8 vCPUs, 16 GB of memory) the author ran,
  with the programs of the repository, the computation of a(24) (93 minutes) and of a(24) modulo 4; the
  rows T(n, h) for n from 15 to 23; and a repeated computation of a(23), which gave the same value and
  the same number of states as the cloud run. Claude checked these results: the residue modulo 4, the
  forecasts, the rounds shared with the cloud run, and the row h = 2 for two diagonals against A396796.
- **Checking the text.** The author read the paper as the work went on, pointed out inaccuracies and
  decided what goes into it. Following his remarks, a reference to an unpublished manuscript was
  removed, as were the statement that Claude proposed the counting method (the method is the author's
  ColorSplit) and the description of computations as finished before they had finished. The author
  decided to release the work as a preprint.
- **Proofs, programs and measurements.** Claude searched the literature (including a separate search
  for Section 5), constructed the reductions and the proofs of Theorems 2–4 and Propositions 1–3,
  proposed the explanation of the 90% observation by counting pairs of squares, wrote and tested the
  programs for the counting method of Section 9, ran on a two-core cloud machine the computations up to
  n = 23 for A099152 and up to n = 14 (for h = 2 with two diagonals, up to n = 21) for T(n, h), compared
  the terms of A099152 with the growth rate of the preprint of Oakwood, recorded the predictions before
  the runs and reported which of them failed, and drafted the text and the figures.

The author takes responsibility for the content of the paper.

# References

- Alpers A., Gritzmann P. Reconstructing binary matrices under window constraints from their row and column sums. Fundamenta Informaticae 155(4), 2017. arXiv:1702.06121.
- Alpert H., Roldán É. Art gallery problem with rook and queen vision. Graphs and Combinatorics 37(2), 2021. arXiv:1810.10961 (according to the abstract).
- Bebeacua C., Mansour T., Postnikov A., Severini S. On the X-rays of permutations. Electronic Notes in Discrete Mathematics 20, 2005, 193–203. arXiv:math/0506334.
- Bell J., Stevens B. A survey of known results and research areas for n-queens. Discrete Mathematics 309(1), 2009, 1–31.
- Bernhardsson B. Explicit solutions to the N-queens problem for all N. ACM SIGART Bulletin 2(2), 1991, 7.
- Bowtell C., Keevash P. The n-queens problem. arXiv:2109.08083, 2021.
- Brunetti S., Costa M.-C., Frosini A., Jarray F., Picouleau C. Reconstruction of binary matrices under adjacency constraints. In: Advances in Discrete Tomography and Its Applications, Birkhäuser, 2007, 125–150 (according to the abstract).
- Brunetti S., Del Lungo A., Gritzmann P., de Vries S. On the reconstruction of binary and permutation matrices under (binary) tomographic constraints. Theoretical Computer Science 406(1–2), 2008, 63–71.
- Brunner J., Demaine E. D., Gomez T., Hecher M., Zhang M. (MIT Hardness Group). ETH lower bounds for n-queens: time waits for nobody. IWOCA 2025, LNCS 15885, 287–301.
- Buss S., Nordström J. Proof complexity and SAT solving. In: Handbook of Satisfiability, 2nd ed., 2021.
- Cameron K. Coloured matchings in bipartite graphs. Discrete Mathematics 169, 1997, 205–209.
- Cavenagh N. J., Wanless I. M. On the number of transversals in Cayley tables of cyclic groups. Discrete Applied Mathematics 158, 2010, 136–146.
- Cherepanov S. ColorSplit: counting n-queens solutions by splitting the board into colors. Zenodo, 2026. doi:10.5281/zenodo.23901119.
- Claesson A. From Hertzsprung's problem to pattern-rewriting systems. Algebraic Combinatorics 5(6), 2022, 1257–1277 (according to the abstract).
- Colbourn C. J. The complexity of completing partial Latin squares. Discrete Applied Mathematics 8(1), 1984, 25–30.
- Costa M.-C., Jarray F., Picouleau C. Reconstruction of binary matrices under adjacency constraints. Electronic Notes in Discrete Mathematics 20, 2005, 281–297 (according to the abstract).
- Coulson M., Perarnau G. Rainbow matchings in Dirac bipartite graphs. arXiv:1711.02916, 2017.
- Darmann A., Pferschy U., Schauer J., Woeginger G. J. Paths, trees and matchings under disjunctive constraints. Discrete Applied Mathematics 159(16), 2011, 1726–1735.
- Eberhard S., Manners F., Mrazović R. Additive triples of bijections, or the toroidal semiqueens problem. Journal of the European Mathematical Society 21(2), 2019, 441–463.
- Erdős P., Spencer J. Lopsided Lovász local lemma and Latin transversals. Discrete Applied Mathematics 30(2–3), 1991, 151–154.
- Erdős P., Turán P. On a problem of Sidon in additive number theory, and on some related problems. Journal of the London Mathematical Society 16(4), 1941, 212–215.
- Euler L. Recherches sur une nouvelle espèce de quarrés magiques. Verhandelingen Zeeuwsch Genootschap der Wetenschappen te Vlissingen 9, 1782, 85–239 (cited after Wanless, 2011).
- Frosini A., Picouleau C., Rinaldi S. Reconstructing binary matrices with neighborhood constraints: an NP-hard problem. In: Discrete Geometry for Computer Imagery (DGCI 2008), LNCS 4992, 2008, 392–400.
- Gardner R. J., Gritzmann P., Prangenberg D. On the computational complexity of reconstructing lattice sets from their X-rays. Discrete Mathematics 202, 1999, 45–71.
- Garey M. R., Johnson D. S. Computers and Intractability: A Guide to the Theory of NP-Completeness. 1979 (problem GT55).
- Gent I. P., Jefferson C., Nightingale P. Complexity of n-Queens Completion. Journal of Artificial Intelligence Research 59, 2017, 815–848.
- Glock S., Munhá Correia D., Sudakov B. The n-queens completion problem. Research in the Mathematical Sciences 9(3), 2022, article 41.
- Hall M., Paige L. J. Complete mappings of finite groups. Pacific Journal of Mathematics 5(4), 1955, 541–549.
- Hoffman E. J., Loessi J. C., Moore R. C. Constructions for the solution of the m queens problem. Mathematics Magazine 42(2), 1969, 66–72.
- Hopcroft J. E., Karp R. M. An n^(5/2) algorithm for maximum matchings in bipartite graphs. SIAM Journal on Computing 2(4), 1973, 225–231.
- Hulett H., Will T. G., Woeginger G. J. Multigraph realizations of degree sequences: maximization is easy, minimization is hard. Operations Research Letters 36(5), 2008, 594–596 (after secondary sources).
- Itai A., Rodeh M. Some matching problems. In: Automata, Languages and Programming (ICALP 1977), LNCS 52, 1977, 258–268.
- Itai A., Rodeh M., Tanimoto S. L. Some matching problems for bipartite graphs. Journal of the ACM 25(4), 1978, 517–525.
- Kaplansky I. Symbolic solution of certain problems in permutations. Bulletin of the American Mathematical Society 50, 1944, 906–914 (from secondary sources).
- Kotesovec V. Non-attacking chess pieces, 6th ed., 2013 (electronic book).
- Kuhl, McGinn, Schroeder. Completing partial transversals of Cayley tables of Abelian groups. Electronic Journal of Combinatorics 28(3), 2021, #P3.60.
- Langlois-Rémillard A., Müßig M. Maximum independent queen set on polyominoes is NP-complete. arXiv:2607.24668, 2026.
- Le V. B., Pfender F. Complexity results for rainbow matchings. Theoretical Computer Science 524, 2014, 27–33.
- Li B., Liu Y., Yao Y. Binary X-rays of doubly stochastic matrices. arXiv:2608.01442, 2026.
- Lu L., Székely L. Using Lovász local lemma in the space of random injections. Electronic Journal of Combinatorics 14, 2007, #R63.
- Manurangsi P., Segal-Halevi E., Suksompong W. On maximum bipartite matching with separation. arXiv:2303.02283, 2023 (according to the abstract).
- Martin B. On the complexity of a derivative chess problem. arXiv:cs/0701049, 2007.
- Minevich I., Cunningham G., Karan K. A., Gyllinsky J. V. Parks: a doubly infinite family of NP-complete puzzles and generalizations of A002464. arXiv:2411.02251, 2024.
- MIT Hardness Group et al. Tetris with few piece types. arXiv:2404.10712, 2024.
- Moorhouse G. E. Bruck nets, codes, and characters of loops. Designs, Codes and Cryptography 1, 1991, 7–29.
- Nordh G. Perfect Skolem sets. Discrete Mathematics 308, 2008, 1653–1664. arXiv:math/0506155.
- Nordh G. A note on X-rays of permutations and a problem of Brualdi and Fritscher. arXiv:1707.03928, 2017.
- Oakwood J. The exponential growth rate of semi-queens on an ordinary board. certXiv:2612.00063, version 1, 12 December 2026 (a preprint produced with the help of AI; not refereed).
- OEIS Foundation. The On-Line Encyclopedia of Integer Sequences, sequences A000170, A000255, A002464, A099152, A110128, A117574, A189281–A189284, A333706, A396796. oeis.org (accessed 18–19 December 2026).
- Pauls. Das Maximalproblem der Damen auf dem Schachbrete. Deutsche Schachzeitung 29, 1874, 129–134, 257–267 (cited after Bell, Stevens, 2009).
- Piece of DIY. The semi-queen constant. pieceofdiy.com/queens/lab/semi_queen_constant.html, 3 October 2026, updated 16 October 2026 (a web page; a numerical estimate).
- Pratt K. Closed-form expressions for the n-queens problem and related problems. arXiv:1609.09585, 2016.
- Rusu I. Maximum weight edge-constrained matchings. Discrete Applied Mathematics 156(5), 2008, 662–672.
- Simkin M. The number of n-queens configurations. Advances in Mathematics 427, 2023, article 109127.
- Spahn G., Zeilberger D. Counting permutations where the difference between entries located r places apart can never be s (for any given positive integers r and s). Enumerative Combinatorics and Applications 3(2), 2023, article S2R10. arXiv:2211.02550 (according to the abstract).
- Tauraso R. The dinner table problem: the rectangular case. Integers 6, 2006, article A11. arXiv:math/0507293 (according to the OEIS entry A110128).
- Valiant L. G. The complexity of computing the permanent. Theoretical Computer Science 8(2), 1979, 189–201.
- Wanless I. M. Transversals in Latin squares. Quasigroups and Related Systems 15, 2007, 169–190.
- Wanless I. M. Transversals in latin squares: a survey. In: Surveys in Combinatorics 2011, Cambridge University Press, 2011, 403–437.
- Zaker M. Maximum transversal in partial Latin squares and rainbow matchings. Discrete Applied Mathematics 155(4), 2007, 558–565.
