---
title: "Queens between P and NP-completeness: where the hardness appears"
subtitle: "New terms of the sequence A099152"
author: "Sergii Cherepanov"
affiliation: "Independent Researcher, Canada"
email: "che.sergii@gmail.com"
version: "Preprint, version 3.0 · 19 December 2026"
shorttitle: "Queens between P and NP-completeness"
lang: en
abstract-title: "Abstract"
keywords-title: "Keywords"
toc-title: "Contents"
keywords: "n-queens problem, NP-completeness, #P-completeness, semi-queens, rooks with a diagonal of bounded range, permutations with distinct differences, rooks and bishops on one board, exact enumeration, OEIS A099152, OEIS A396796"
abstract: |
  A queen is a rook that also attacks along the diagonals of two directions. For rooks, the problems
  with additional input — blocked squares, or completion of a partial placement — are solvable in
  polynomial time, whereas for queens they are NP-complete (Gent, Jefferson, Nightingale, 2017). We
  ask where between the rook and the queen the hardness appears. In the worst case it appears with
  the first diagonal: for a rook that attacks along the diagonals of one direction, both problems on
  the whole board are NP-complete (for a sub-board this is known from discrete tomography). If the
  piece attacks only $h$ squares along the diagonal, the blocked-squares problem is NP-complete
  already for $h = 1$, while completion is polynomial for every fixed $h$. On random boards the
  picture is different: one diagonal stays easy for solvers, and hardness builds up gradually with
  the second diagonal. We also find two new terms of the OEIS sequence A099152 (the number of
  placements of rooks with one diagonal on the empty board), $a(23)$ and $a(24)$, and exact numbers
  of placements for pieces of bounded range. Their share among the placements of rooks tends to
  $e^{-h}$ for one diagonal and to $e^{-2h}$ for two, and 90% of the effect of the whole diagonal is
  reached at about half of its length. Finally, we put rooks and bishops on one board as separate
  pieces: for rooks alone and for bishops alone the blocked-squares problem is solved by a matching,
  while for a mixed army it is NP-complete; the armies of all compositions are counted on boards up
  to $11 \times 11$. The proofs were checked by programs on small instances but
  have not been independently refereed. Nothing is claimed about P versus NP.
---

# 1. Introduction

## 1.1. The question

A rook attacks along its row and its column. A queen does the same and also attacks along the
diagonals of two directions. There are intermediate pieces between them (Fig. 1). A rook may attack
only $h$ squares along the diagonal, in one direction or in two. The *semi-queen* is a rook that
attacks along the whole diagonal of one direction.

![**Fig. 1.** From the rook to the queen. In the top row the piece attacks along the diagonal of one direction, in the bottom row along both; $h$ is the range along the diagonal. On the left the rook ($h = 0$), on the right the whole diagonal: the semi-queen and the queen.](figures/fig1-pieces-en.pdf){width=100%}

Placing $n$ mutually non-attacking pieces on the empty $n \times n$ board is easy. For rooks any
permutation works, and for queens with $n \ge 4$ a placement is given by an explicit formula (Pauls,
1874; Hoffman, Loessi, Moore, 1969; Bernhardsson, 1991). The problem can become hard only when it has
additional input. We consider two kinds of input (Fig. 2):

- *blocked squares*: some squares are closed, and pieces may stand only on the others;
- *completion*: several pieces are already on the board, and the rest must be placed.

![**Fig. 2.** Three settings, shown for semi-queens on the $6 \times 6$ board: the empty board, blocked squares, completion.](figures/fig2-tasks-en.pdf){width=82%}

For rooks both problems reduce to finding a perfect matching and are solvable in polynomial time. For
queens both are NP-complete (Gent, Jefferson, Nightingale, 2017). A queen is a rook and a bishop in one piece: it differs
from a rook only in its diagonals, so it is natural to ask: **where between the rook and the queen does NP-completeness
appear?** There are two ways from the rook to the queen: adding diagonal directions (rook, semi-queen,
queen) and lengthening the diagonal ($h = 0, 1, 2, \dots, n - 1$).

## 1.2. The answer

The short answer is collected in Table 1 and in the six items below it.

| piece | blocked squares | completion |
|:-------------------------------------------------|:--------------------------|:--------------------------|
| rook ($h = 0$) | P | P |
| rook with a diagonal of range $h$; the number $h \ge 1$ is fixed, one direction or two | **NP-complete (Theorem 4)** | **P (Proposition 2)** |
| semi-queen: the whole diagonal of one direction | **NP-complete (Theorem 2)** | **NP-complete (Theorem 3)** |
| queen | NP-complete (Gent et al., 2017) | NP-complete (Gent et al., 2017) |
| rooks and bishops on one board (an army, Section 7) | **NP-complete (Theorem 5)** | open |

: **Table 1.** Complexity of the two problems for pieces from the rook to the queen. The results of this paper are in bold.

1. **Hardness appears with the first diagonal.** For the semi-queen both problems are NP-complete, and
   counting the solutions is \#P-complete (Theorems 2 and 3, Corollary 1). The second diagonal
   direction is not needed for hardness. For a related problem on a sub-board this is known from
   discrete tomography (Brunetti et al., 2008); we did not find the whole-board statements in the
   literature.
2. **With blocked squares one square of the diagonal is enough.** The problem is NP-complete already
   when the piece attacks only the adjacent square on the diagonal (Theorem 4).
3. **Completion is hard only when the diagonal is long.** For every fixed range it is solvable in
   polynomial time (Proposition 2): a short diagonal covers too few squares in each row, and pre-placed
   pieces cannot forbid almost a whole row.
4. **On random boards everything is different.** One diagonal stays easy for solvers at every range.
   Hardness builds up gradually with the second diagonal, as the range becomes comparable with the
   side of the board (Section 6).
5. **Counting on the empty board.** The number of placements of $n$ semi-queens is the OEIS sequence
   A099152, known up to $n = 22$. We obtained two new terms (Section 5):
   $$a(23) = 2{,}452{,}698{,}322{,}587{,}379{,}741, \qquad a(24) = 38{,}599{,}821{,}607{,}389{,}728{,}249.$$
   For pieces of bounded range we give the exact numbers of placements $T(n, h)$ (Section 4). For a
   fixed $h$ their share among the placements of rooks tends to $e^{-h}$ for one diagonal and to
   $e^{-2h}$ for two, and 90% of the effect of the whole diagonal is reached at a range between $0.54$
   and $0.70$ of the side of the board.
6. **The rook and the bishop as separate pieces.** If both rooks and bishops are put on one board,
   the blocked-squares problem is NP-complete (Theorem 5), although for rooks alone and for bishops
   alone it is solved by a matching. While the pieces of one kind are few, it remains polynomial
   (Proposition 4). On the empty board the armies of all compositions are counted for $n \le 11$, and
   on random boards the instances invisible to cheap checks occur only for mixed compositions
   (Section 7).

## 1.3. What is new and how reliable it is

The text distinguishes four kinds of statements. *Proved*: the proof is given in Appendices A–C, and
every step of the construction was checked by a program on small instances (Appendix D). *From the
literature*: the source is given; which sources were read in full and which only through the abstract
or through secondary sources is marked in the reference list and in Appendix F. *Computed*: exact
numbers obtained by a program, with the list of checks. *Measured*: experiments on random boards,
with the numbers of instances.

We regard as our contribution the whole-board statements (Theorems 2 and 3) with an elementary proof,
Theorem 4, the explicit constants in Proposition 2, the measurements of Section 6, two new terms of
A099152, the numbers $T(n, h)$, the observation about the 90%, Theorem 5 and the numbers of armies
of rooks and bishops. Here is what is known in this connection and what remains unverified.

- For the semi-queen on a *sub-board* with excluded diagonals, NP-completeness is known in the terms
  of discrete tomography (Brunetti, Del Lungo, Gritzmann, de Vries, 2008) and of numerical
  3-dimensional matching (Hulett, Will, Woeginger, 2008). We did not find the whole-board statements —
  blocked squares and completion — in the literature.
- We did not find Theorem 4 even after a separate search; the closest results are listed in
  Section 3.4.
- The qualitative part of Proposition 2 follows from a theorem on conflict-free matchings (Coulson,
  Perarnau, 2017). What remains ours is the explicit constants and the exhaustive search on small
  boards.
- Proposition 3 (the limits $e^{-h}$ and $e^{-2h}$) follows by a standard argument; we do not claim
  novelty.
- The growth rate of A099152 is claimed in the preprint of Oakwood (2026), which appeared a week
  before this paper and has not been refereed. The new terms agree with it (Section 5.4).
- The value of $a(23)$ was confirmed by a second, separately written program of the same method,
  while $a(24)$ has so far been computed by one program. There is no recount by another method yet.
- In the literature we found, armies of rooks and bishops occur only as problems about the largest
  number of pieces; we found neither Theorem 5 nor counts of armies. Section 7 was added last: its
  numbers were checked by two programs of the archive for $n \le 8$ and against the OEIS at the
  edges, but they were not recomputed by the second AI system or by the author on his server.

A literature search does not prove that no such results exist. The proofs have not been independently
refereed.

## 1.4. How the paper is organised

The main text contains the statements, the ideas of the proofs, the numbers and the figures.
Section 2 gives the definitions. Section 3 is about the worst case: where NP-completeness appears.
Section 4 is about the number of placements on the empty board. Section 5 presents the new terms of
A099152. Section 6 reports the measurements on random boards. Section 7 is about armies of rooks and
bishops. Section 8 lists open questions. Section 9 describes the code, the data and the author's
contribution. The full proofs are in Appendices A–C, the checks by programs and the details of the
counting in Appendix D, the details of the measurements in Appendix E, the literature review in
Appendix F, and everything about armies in Appendix G.

# 2. Problems and notation

The $n \times n$ board consists of the squares $(r, c)$, where $r$ is the row number and $c$ the
column number, $0 \le r, c < n$. The *diagonal* of a square is the number $c - r$: squares with the
same $c - r$ lie on one diagonal. The diagonals of the second direction are given by the number
$r + c$.

**Pieces.** Let $h \ge 0$. A *rook with a diagonal of range $h$* attacks along its row and its
column, and along the diagonal $c - r$ only the squares at distance at most $h$, that is, the squares
$(r \pm t, c \pm t)$ with $1 \le t \le h$. In the *two-sided* variant it also attacks the squares
$(r \pm t, c \mp t)$. For $h = 0$ it is a rook. For $h \ge n - 1$ the one-sided piece attacks along
the whole diagonal; we call it a *semi-queen*. The two-sided piece is a queen for $h \ge n - 1$, and
for $h = 1$ it is a rook that also moves as a king.

A set of pieces is *admissible* if no two of them attack each other. A *placement* is an admissible
set of $n$ pieces. Every row and every column of a placement contains exactly one piece, so a
placement is a permutation $\sigma$: the pieces stand on the squares $(i, \sigma(i))$. Placements of
semi-queens are the permutations with pairwise distinct $\sigma(i) - i$. In the literature they are
also known as permutation matrices with a binary diagonal X-ray (Bebeacua, Mansour, Postnikov,
Severini, 2005) and as transversals of the matrix with entries $i + j$ (Cavenagh, Wanless, 2010). The
name semi-queen (or semiqueen) is used by Eberhard, Manners and Mrazović (2019) and by Bowtell and
Keevash (2021).

**Problems.** The piece is fixed.

::: {.defn title="Problem B" note="blocked squares"}
Given $n$ and a set $A$ of allowed squares. Is there a placement with all pieces in $A$?
:::

::: {.defn title="Problem C" note="completion"}
Given $n$ and an admissible set $P$. Is there a placement containing $P$?
:::

::: {.defn title="Problem E" note="excluded diagonals on a sub-board"}
Given $n$, sets of rows $R$ and columns $C$ of equal size and a set of numbers $D$. Is there an
admissible set of $|R|$ pieces, one in each row of $R$ and each column of $C$, none of them on a
diagonal from $D$?
:::

The problems for the piece of range $h$ are denoted $\mathrm{B}_h$ and $\mathrm{C}_h$; the number $h$
is fixed and is not part of the input. Problem E is needed as an intermediate step and for comparison
with the literature: it is the analogue of Problem 4 of Gent and co-authors with one diagonal
direction.

We take the input size to be at least $n$ (the number $n$ is written in unary), as Gent and
co-authors do (2017, p. 820). Then all these problems are in NP: the certificate is the set of
squares. In Problem 2 of Gent and co-authors the set $P$ may contain diagonal attacks (the answer is
then "no"); in Problem C the set $P$ is admissible by definition.

The usual $n$-queens problem on the empty board cannot be NP-hard unless $\mathrm{P} = \mathrm{NP}$:
its input is one number, and the answer is known in advance. Gent and co-authors note that it is often
wrongly called NP-hard. The question of NP-completeness makes sense only for settings with additional
input.

# 3. The worst case: where NP-completeness appears

## 3.1. Rooks and bishops

::: {.thm title="Theorem 1" note="classical"}
For rooks, Problems B, C and E are solvable in polynomial time.
:::

The rows form one part of a bipartite graph, the columns the other, and an allowed square is an edge.
A placement of rooks is a perfect matching, and the Hopcroft–Karp algorithm (Hopcroft, Karp, 1973)
finds it in $O(n^{2.5})$ time. Counting the placements is harder: their number is the permanent of a zero-one
matrix, and computing it is \#P-complete (Valiant, 1979).

**Bishops.** A bishop attacks only along the diagonals of both directions, and on its own it is as simple
as a rook. A set of mutually non-attacking bishops is a matching in a bipartite graph whose parts are the
diagonals of the two directions and whose edges are the squares of the board, for a board of any shape
(Wahid, 2001). So whether $k$ non-attacking bishops can be placed on allowed squares is decided by the
same matching algorithm. Completion is decided the same way: the placed bishops simply occupy their
diagonals. A rook has two directions of lines, and so does a bishop. Hardness appears when their lines
are joined in one piece: a semi-queen, a rook with half a bishop, has three directions, and the problems
for it are NP-complete (Theorems 2 and 3). The same boundary, "two line directions — P, three —
NP-complete", is known in discrete tomography (Section 3.2).

## 3.2. One whole diagonal

::: {.thm title="Theorem 2"}
Problem B for semi-queens is NP-complete.
:::

::: {.thm title="Theorem 3"}
Problems E and C for semi-queens are NP-complete.
:::

::: {.thm title="Corollary 1"}
Counting the solutions of Problems B, C and E for semi-queens is \#P-complete.
:::

Theorem 2 follows from Theorem 3, because completion is a special case of the blocked-squares
problem. It has a shorter proof, so it is stated separately.

**Idea of the proof.** The source problem is *matching with conflicting pairs* (Problem CPM). Given a
bipartite graph and a set of pairs of its edges, is there a perfect matching that contains at most
one edge of each pair? This problem is NP-complete (Itai, Rodeh, 1977; Itai, Rodeh, Tanimoto, 1978).
The vertices of one part of the graph become rows of the board, the vertices of the other part become
columns, and the edges become allowed squares. It remains to number the rows and the columns so that
the squares sharing a diagonal are exactly the squares of conflicting pairs. Then the ban "two pieces
on one diagonal" expresses the ban "two edges of one pair", and nothing else. This is done by a
*Sidon set*, a set of numbers all of whose pairwise differences are distinct. The row numbers are
taken from such a set, so the difference of two row numbers determines the rows themselves. The rest
of the board is filled with squares that occupy their own rows and columns and disturb nothing; in
the completion problem pieces are placed there in advance. The full proof is given in Appendix A, and
the check of the construction by a program in Appendix D.1.

The reduction is polynomial but not economical: the side of the board grows as the cube of the number
of vertices of the graph. For the formula $(x) \wedge (\neg x)$ the board of Theorem 2 has side 2588.

**What is known here.** The statement of Theorem 3 about Problem E is not new. When there are as many
allowed diagonals as rows in $R$, it is the consistency problem for binary tomographic data in three
directions, which is NP-complete by Brunetti, Del Lungo, Gritzmann and de Vries (2008, Theorem 1). It
is also numerical 3-dimensional matching with pairwise distinct numbers, strongly NP-hard by Hulett,
Will and Woeginger (2008). The boundary "two line directions — P, three — NP-complete" has been known
in discrete tomography since 1999 (Gardner, Gritzmann, Prangenberg, 1999). The published proofs start
from three-dimensional binary tables and from problems of the 3-PARTITION type; ours starts from
satisfiability and goes through Problem CPM and a Sidon set. The whole board (Theorem 2 and
Problem C) needs in addition the filling of the rest of the board and the excluder pieces; for queens
the same device is used by Gent and co-authors (2017, Definition 16, Theorems 19 and 13). Hardness of
counting for Problem E also follows from solution-preserving reductions (MIT Hardness Group, 2024,
Theorem 3.3). \#P-completeness in Corollary 1 is with respect to polynomial-time Turing reductions,
as in Valiant (1979).

## 3.3. A diagonal of bounded range

From which range does the diagonal become a problem? The two problems give different answers.

::: {.thm title="Theorem 4"}
For every fixed $h \ge 1$, Problem $\mathrm{B}_h$ is NP-complete — for one diagonal direction and for
two. Counting the solutions is \#P-complete for every $h \ge 0$.
:::

::: {.thm title="Proposition 2"}
Let $h \ge 1$ and let an admissible set $P$ leave $m$ rows free. If $m \ge 64h + 1$ (for two
directions, $m \ge 128h + 1$), then $P$ can be completed to a placement. Hence for fixed $h$
Problem $\mathrm{C}_h$ is solvable in polynomial time.
:::

With blocked squares hardness appears already at $h = 1$: it is enough that the piece attacks one
adjacent square on the diagonal. For completion the picture is the opposite. It is easy for every
bounded range and becomes hard only when the range grows with the board (for $h = n - 1$ this is
Theorem 3).

**Idea of the proof of Theorem 4.** It is the same reduction from Problem CPM, but arranged more
simply. The two edges of a conflicting pair are put on adjacent squares of one diagonal, and all the
other rows and columns of the graph are moved more than $h$ apart. Then the only squares that attack
each other diagonally are the squares of the pairs. The rest of the board is filled with "forced"
squares, which attack neither each other nor the squares of the graph. The board comes out small: for
the formula $(x) \wedge (\neg x)$ and $h = 1$ it is a $28 \times 28$ board with 32 allowed squares.

**Idea of the proof of Proposition 2.** A piece of range $h$ covers diagonally at most $2h$ squares
of another row ($4h$ with two directions). So pre-placed pieces cannot forbid almost all squares of a
row, as they do in the proof of Theorem 3. If there are many free rows, a random completion contains
no attack with positive probability: this is shown by the Lovász local lemma in its version for
random permutations (Erdős, Spencer, 1991). If there are few free rows, their number is bounded by a
constant, and a completion can be found by exhaustive search.

That a completion exists when there are enough free rows also follows from a general theorem on
conflict-free matchings (Coulson, Perarnau, 2017). Our contribution here is the explicit bounds
$64h + 1$ and $128h + 1$. They are not optimal. Exhaustive search on boards up to $11 \times 11$
shows that for $h = 1$ and one direction every admissible partial placement with four or more free
rows can be completed (Appendix B, Table 8). The proofs of Theorem 4 and Proposition 2 are given in
Appendix B.

## 3.4. Queens and neighbouring results

For queens, completion and the blocked-squares problem are NP-complete and \#P-complete (Gent,
Jefferson, Nightingale, 2017, Theorem 37 and Corollary 38; checked against the full text). The
reduction there goes from a restricted variant of 1-in-3-SAT, and the gadgets use both diagonal
directions. The authors do not ask whether the second direction is needed and do not consider pieces
weaker than a queen. Theorems 2–4 show that one direction is enough, and that with blocked squares
one square of the diagonal is enough.

We did not find Theorem 4 in the literature. The closest results we found are the following.

- *The Parks puzzle* (also known as Star Battle; a special case is the LinkedIn game Queens): one
  piece in every row, column and coloured region, pieces not adjacent even diagonally. It is
  NP-complete (Minevich, Cunningham, Karan, Gyllinsky, 2024). This is the two-sided case $h = 1$ with
  an additional condition on regions, and the proof there is built on the regions.
- *Queens of bounded range on a board with walls*: place $m$ queens on the white squares, with the
  black squares blocking the lines of attack. The problem is NP-complete even when a queen attacks at
  most two squares away (Martin, 2007). The number of pieces there is given by the number $m$, not by
  the condition "one in every row and column", and walls interrupt the attack.
- *Boards with holes*: finding a largest set of mutually non-attacking queens on a polyomino is
  NP-complete (Langlois-Rémillard, Müßig, 2026); for rooks the search is polynomial (Alpert, Roldán,
  2021). There the hardness comes from the shape of the board.
- *Tomography with a non-adjacency condition* and *matchings with a proximity constraint*
  (Appendix F).

The settings of these papers differ from ours: they have regions, walls, holes or arbitrary line
sums. The case "one piece in every row and column, some squares blocked, a short diagonal" is not
singled out in them. A detailed comparison and the level at which each source was checked are in
Appendix F.

## 3.5. What the theorems do not give

**Excluded diagonals on the whole board.** In Theorem 3 the sets $R$ and $C$ are not all rows and
columns: the construction needs free rows and columns outside the graph. If $R$ and $C$ are the whole
board and there are exactly $n$ allowed diagonals, we get a known open problem on binary diagonal
X-rays of permutations (Brunetti et al., 2008; Nordh, 2017, Problem 14). By the conjecture of
Bebeacua, Mansour, Postnikov and Severini (2005), the diagonals numbered $a_1 < \dots < a_n$ (a
diagonal has number $a = c - r + n$) are occupied by some placement if and only if
$a_1 + \dots + a_k \ge k^2$ for all $k$ and $a_1 + \dots + a_n = n^2$. The conjecture has been
verified by exhaustive search for $n \le 20$ (Nordh, 2008) and is still open (Li, Liu, Yao, 2026). If
it holds, the whole-board problem is solved by dynamic programming in $O(n^4)$ steps, and
NP-completeness should not be expected here. The variant with multiplicities, where the number of
pieces on every diagonal is prescribed, is NP-complete (Brunetti et al., 2008, Theorem 2).

**The toroidal board.** On the torus every diagonal $(c - r) \bmod n$ must be occupied exactly once.
For even $n$ there is no placement at all. Neither counting nor the local check sees this, and the
check modulo 2 sees it only for $n \equiv 2 \pmod 4$ (Proposition 1, Appendix C). We found no
complexity results for the blocked-squares problem on the torus in the literature; for queens on the
torus the hardness of completion is listed as an open question (Brunner et al., 2025).

**Random instances.** The theorems are about the worst case. Random instances may be easy
(Section 6).

# 4. The number of placements on the empty board

This section is not about complexity but about numbers: how many placements remain on the empty board
when the piece attacks $h$ squares along the diagonal.

## 4.1. The numbers $T(n, h)$

Let $T(n, h)$ be the number of placements of $n$ pieces of range $h$ on the empty $n \times n$ board.
For one diagonal and for two these are different numbers. For $h = 0$ it is $n!$ (rooks). For
$h \ge n - 1$ it is the number of placements of semi-queens (OEIS A099152) or of queens (A000170). The
values for $n = 14$ are given in Table 2, and for all $n$ from 4 to 14 in Fig. 3.

| $h$ | one diagonal | two diagonals |
|:------------------|-----------------:|-----------------:|
| 0 (rooks) | $87{,}178{,}291{,}200$ | $87{,}178{,}291{,}200$ |
| 1 | $34{,}361{,}893{,}981$ | $11{,}661{,}506{,}218$ |
| 2 | $14{,}574{,}813{,}942$ | $1{,}935{,}993{,}604$ |
| 3 | $6{,}671{,}940{,}717$ | $435{,}427{,}406$ |
| 4 | $3{,}305{,}519{,}528$ | $108{,}701{,}428$ |
| 5 | $1{,}780{,}135{,}798$ | $31{,}486{,}360$ |
| 6 | $1{,}049{,}954{,}424$ | $10{,}249{,}676$ |
| 7 | $696{,}041{,}450$ | $3{,}883{,}684$ |
| 8 | $524{,}053{,}722$ | $1{,}753{,}312$ |
| 9 | $437{,}451{,}903$ | $878{,}584$ |
| 10 | $394{,}812{,}979$ | $543{,}612$ |
| 11 | $375{,}850{,}368$ | $410{,}972$ |
| 12 | $369{,}158{,}166$ | $371{,}116$ |
| 13 (whole diagonal) | $367{,}854{,}835$ | $365{,}596$ |

: **Table 2.** The number of placements $T(14, h)$ on the empty $14 \times 14$ board.

![**Fig. 3.** The number of placements $T(n, h)$ on the empty board for $n = 4, \dots, 14$. Logarithmic scale; the left point of every line is the rooks ($n!$), the right point is the full range.](figures/fig3-counts-en.pdf){width=100%}

The first square of the diagonal removes the most. At $n = 14$ it reduces the number of placements by
a factor of $2.54$ for one diagonal and $7.48$ for two; the limits of these ratios for growing $n$ are
$e$ and $e^2$. Every further square removes less. The whole diagonal reduces the number of placements
237 times with one diagonal and 238 thousand times with two.

## 4.2. A short diagonal: the limit

::: {.thm title="Proposition 3"}
For a fixed $h \ge 0$ and $n \to \infty$ the ratio $T(n, h)/n!$ tends to $e^{-h}$ for one direction
of the diagonal and to $e^{-2h}$ for two.
:::

In other words, on large boards every square of range reduces the share of placements by a factor of
$e$ for one diagonal and $e^2$ for two. The reason is simple. In a random placement of rooks the mean
number of pairs of pieces attacking each other diagonally at distance at most $h$ tends to $h$ (to
$2h$ for two directions), and the number of such pairs is Poisson distributed in the limit. The proof
is standard; it is given in Appendix C.

For $h = 1$ the statement is classical. For one diagonal $T(n, 1) = D(n) + D(n - 1)$, where $D(n)$ is
the number of derangements; we checked this identity for $n \le 14$. For two diagonals it is
Hertzsprung's problem (OEIS A002464; Kaplansky, 1944, from secondary sources). For pieces that attack
diagonally only at distance exactly $k$, the limits $n!/e$ and $n!/e^2$ with corrections are also
known (Tauraso, 2006; OEIS entries A110128, A117574, A189281). We did not find the statement for all
distances from 1 to $h$ at once in the literature. It follows by the same standard argument, and we
do not claim novelty.

The convergence is slow. For $h = 2$ and $n = 23$ the ratio $T(n, h)/n!$ exceeds the limit by a
factor of $1.14$ for one diagonal and $1.10$ for two; for $h = 4$ and $n = 17$ by factors of $1.81$
and $2.72$. It decreases as $n$ grows in all six computed rows. Extrapolation of the exact terms and
a Monte Carlo count on boards up to $400 \times 400$ agree with the limit (Appendix D.2).

## 4.3. Half of the diagonal is almost as good as the whole

Call the quantity $\ln(n!/T(n, h))$ the *effect of the diagonal*: it is the logarithm of the factor
by which a diagonal of range $h$ reduces the number of placements. At $n = 14$, ninety per cent of
the effect of the full diagonal is reached by $h = 8$ for one diagonal and by $h = 9$ for two. For
$n$ from 9 to 14 this happens at a range between $0.54n$ and $0.70n$ (Fig. 4). In this range there is
no constant number of squares after which the diagonal "switches on": the boundary grows with the
board.

![**Fig. 4.** The share of the effect of the diagonal reached by range $h$: the quantity $\ln(n!/T(n, h))$ as a percentage of its value at full range. The horizontal dashed line is 90%. The black dashed curve is the share of the pairs of squares of a diagonal at distance at most $h$ for $n = 14$.](figures/fig4-share-en.pdf){width=100%}

An explanation is given by counting pairs of squares. There are exactly $(n - t)^2$ pairs of squares
of one diagonal at distance $t$: distant pairs are few. In a random placement of rooks a given pair
of squares is occupied with probability $1/(n(n - 1))$. So the mean number of pairs of pieces
attacking each other diagonally at distance at most $h$ is
$$\lambda(n, h) = \sum_{t=1}^{h} \frac{(n - t)^2}{n(n - 1)}$$
for one direction and twice that for two. The share $\lambda(n, h)/\lambda(n, n - 1)$ is close to
$1 - (1 - h/n)^3$ and reaches 90% at $h \approx 0.54n$. For one diagonal the range at which 90% of the
effect is reached coincided with the range at which 90% of the pairs are reached, for every $n$ from
9 to 14 (namely $h = 5, 6, 6, 7, 7, 8$). For two diagonals it is one square larger for $n$ from 10 to
14 ($h = 7, 7, 8, 8, 9$ against $6, 6, 7, 7, 8$). So half of the diagonal is almost as good as the
whole because the far half accounts for a small part of the possible attacks.

Counting pairs is a heuristic, not a proof. The effect itself is larger than the mean number of
pairs: at $n = 14$ the ratio $\ln(n!/T(n, h))/\lambda(n, h)$ grows from $1.00$ at $h = 1$ to $1.22$
at full range for one diagonal and from $1.08$ to $1.38$ for two. In the limit at full range the
effect equals $0.944n$ for queens (Simkin, 2023), while counting pairs gives $2n/3$; for semi-queens
it is $0.422n$ by the preprint of Oakwood (2026) against $n/3$. Counting pairs is exact only for a
fixed range (Proposition 3). The law by which the share of the effect depends on $h/n$ on large
boards remains open (Section 8, question 9). The same scale — the range relative to the side of the
board — is seen in the measurements of Section 6.3; this is an observation, not a proved connection.

## 4.4. Which sequences are known

Every row $T(n, h)$ with $h$ fixed is a sequence in $n$. Table 3 shows which of them are in the
OEIS.

| range | one diagonal | two diagonals |
|:------------------|:--------------------------------------|:--------------------------------------------|
| $h = 1$ | OEIS A000255 with the index shifted by one | OEIS A002464 (Hertzsprung's problem) |
| $h = 2$ | not found | OEIS A396796 (D. Ngo, 2026; terms up to $n = 24$ by M. Fuller) |
| $h = 3$ and $h = 4$ | not found | not found |
| $h \ge n - 1$ | OEIS A099152 | OEIS A000170 |

: **Table 3.** The rows $T(n, h)$ in the OEIS. The search by terms was done on 18 December 2026; the rows with $h \ge 5$ were not checked.

Five rows were not found in the OEIS. We computed them up to $n = 23$ for $h = 2$, up to $n = 19$ for
$h = 3$ and up to $n = 17$ for $h = 4$; their terms are given in Appendix D.2. The row $h = 2$ for two
diagonals agrees with A396796 for all $n \le 23$. The entry A396796 has neither a formula nor
asymptotics.

The OEIS has related sequences in which only the distance exactly $k$ is forbidden: the triangle
A333706 for two diagonals and A189281–A189284 for one ($k$ from 2 to 5). For a single forbidden
distance there are formulas and a general counting method (Tauraso, 2006; Spahn, Zeilberger, 2023). In
our setting all distances from 1 to $h$ are forbidden at once.

# 5. New terms of A099152

## 5.1. What was known

A099152($n$) is the number of placements of $n$ semi-queens on the empty board, that is, the number
of permutations with pairwise distinct $\sigma(i) - i$. On 18 December 2026 the OEIS entry had 23
terms, $n$ from 0 to 22. The terms $a(14)$–$a(18)$ were added by Wanless (2010), $a(19)$–$a(21)$ by
W. Schubert (2011–2012), and $a(22) = 162{,}620{,}408{,}199{,}641{,}115$ by V. Jovovic (5 December
2026). A counting method is published only for $n \le 18$: transversals were enumerated and grouped
by the sets of occupied diagonals (Cavenagh, Wanless, 2010). The only program in the OEIS entry is a
memoised recursion that gives the terms up to $n = 12$; the formula of Pratt (2016) needs about
$n \cdot 8^n$ operations. How $a(19)$–$a(22)$ were obtained we could not establish from open sources.

## 5.2. Method

The method is ColorSplit (Cherepanov, 2026), carried over from queens to one diagonal. The idea of
ColorSplit: the squares are split into two classes so that pieces of different classes do not attack
each other diagonally and are linked only through rows and columns. Then the number of placements is
a sum over sets of rows $R$ and columns $C$ of the products "number of sets of the first class
occupying $R$ and $C$" times "number of sets of the second class on the complements". Queens have two
diagonal directions, and only the chessboard colouring works. Semi-queens have one direction, and the
diagonals themselves can be split. We split them into the upper ones ($c - r \ge 1$), the main one
($c - r = 0$) and the lower ones ($c - r \le -1$).

Let $F(R, C)$ be the number of admissible sets on the upper diagonals that occupy exactly the rows
$R$ and the columns $C$. After transposing the board the lower part is the same function, so
$$a(n) = \sum_{R,\,C} F(R, C)\,\Bigl[F(\bar C, \bar R) + \sum_{r} F(\bar C \setminus \{r\}, \bar R \setminus \{r\})\Bigr],$$
where the bar denotes the complement and the inner sum is over the $r$ that lie neither in $R$ nor in
$C$. The first term counts the placements without a piece on the main diagonal, the second those with
one piece $(r, r)$.

As in ColorSplit, the sets of one part are collected in a table indexed by $(R, C)$. The function $F$
is conveniently computed diagonal by diagonal, from the farthest to the nearest:
$$F_d(R, C) = F_{d+1}(R, C) + \sum_{r} F_{d+1}(R \setminus \{r\}, C \setminus \{r + d\}), \qquad d = n - 1, \dots, 1,$$
and sets with the same $(R, C)$ are merged. Every diagonal carries at most one piece, so distinctness
of the diagonals is ensured by the order of the sweep, and the occupied diagonals need not be stored.
The split into the parts above and below the main diagonal also gives a strong cut. The displacement
sum $s = \sum C - \sum R$ of the upper part equals that of the lower part, and $m$ pieces on distinct
lower diagonals give a sum of at least $m(m + 1)/2$. A state is discarded if no continuation reaches
this bound. The structure of the program (`count/sqcount.c`) and a comparison with a direct transfer
of ColorSplit are described in Appendix D.3.

## 5.3. Results and checks

$$a(23) = 2{,}452{,}698{,}322{,}587{,}379{,}741, \qquad a(24) = 38{,}599{,}821{,}607{,}389{,}728{,}249.$$

Table 4 shows the size of the computation for the last terms.

| $n$ | $a(n)$ | states | time | memory | disk |
|:---|:-----------------------------|:-------------|:-----------------------------|:----------|:----------|
| 21 | $11{,}271{,}715{,}349{,}614{,}463$ | $3.25 \cdot 10^{8}$ | 174 s (first version of the program) | 1.1 GB | 2.5 GB |
| 22 | $162{,}620{,}408{,}199{,}641{,}115$ | $7.51 \cdot 10^{8}$ | 266 s | 3.0 GB | 2.3 GB |
| 23 | $\mathbf{2{,}452{,}698{,}322{,}587{,}379{,}741}$ | $3.11 \cdot 10^{9}$ | 33 min | 1.1 GB | 9.3 GB |
| 24 | $\mathbf{38{,}599{,}821{,}607{,}389{,}728{,}249}$ | $7.20 \cdot 10^{9}$ | 93 min (author's server) | up to 2.2 GB | 20.9 GB |

: **Table 4.** Computation of the last terms of A099152 on two cores. The new terms are in bold.

Checks:

1. The program reproduces all known terms $a(1), \dots, a(22)$.
2. The partial sums for $n \le 12$ coincide with an independent enumeration of all placements.
3. *Residue modulo 4.* The symmetries of the problem imply
   $a(n) \equiv \mathrm{fix}_T + \mathrm{fix}_R - 1 \pmod 4$, where $\mathrm{fix}_T$ and
   $\mathrm{fix}_R$ are the numbers of placements symmetric under transposition and under the rotation
   by 180°. They are counted by a separate program. The formula agrees with all known terms and with
   both new ones: for $n = 23$ and for $n = 24$ the residue is 1.
4. A recount of $a(23)$ that does not use the symmetry (all states are stored, twice as many) gave
   the same value and the same 290 partial sums.
5. A recount of $a(23)$ with the same program on the author's server, with a different number of
   threads and a different split of the data, gave the same value, the same number of states and the
   same 290 partial sums. This checks reproducibility; it is not an independent recount.
6. *Another program.* At the author's request, an agent of Meta AI wrote its own program of the same
   method and computed $a(21)$, $a(22)$ and $a(23)$ with it. The program is built differently: the
   states are kept in sorted arrays rather than in hash tables, and the symmetry is not used. All 290
   partial sums for $n = 23$ agree with ours. We checked that the logs were produced by this program
   (Appendix D.4).
7. *Forecasts committed before the computation.* For the ratio $a(23)/a(22)$ the forecast was
   $15.08 \pm 0.02$; obtained: $15.0824$. For $a(24)/a(23)$ the forecast was between $15.7369$ and
   $15.7383$; obtained: $15.73770$.

**Caveat.** The value of $a(23)$ was computed by two separately written programs of one method, and
$a(24)$ by one. Agreement of two programs checks the implementation but not the method itself: an
error in the method would be common to both. The method is justified in Section 5.2 and checked on all
known terms. There is no recount by another method yet. A natural way is a direct transfer of
ColorSplit to one diagonal on a GPU: it is a different algorithm and different code, but it is much
more expensive (Appendix D.3). Before a submission to the OEIS, $a(24)$ should be recomputed by a
second program. The full list of checks with the numbers is given in Appendix D.4.

## 5.4. Growth of the sequence

Bowtell and Keevash (2021) remark that their method should give, for the ordinary board, the lower
bound $((1 + o(1))\,n/e^2)^n$. Kotesovec (2013) fitted the approximation
$1.55 \cdot n! \cdot 0.656^n$ to the known terms (from a secondary source). In October 2026 the site
Piece of DIY published the numerical estimate $1.59 \cdot n! \cdot 0.6555^n$; this is a measurement,
not a proof. On 12 December 2026 the preprint of Oakwood (certXiv:2612.00063) appeared; it claims the
theorem
$$a(n) = n! \cdot \exp\bigl(nV + o(n)\bigr), \qquad \rho = e^V = 0.6554531858683474\ldots$$
The status of this result must be stated. By the preprint's own account, the arguments, the programs
and the formalisation were produced with the help of AI, and there was no human refereeing. The
preprint's page shows a verification tier lower than the one declared by the author: the automatic
replay of the formalisation ended with an error. We did not verify the theorem; details about the
preprint are in Appendix F.

The known terms and the new terms agree with this rate (Table 5). The ratio $a(n)/a(n - 1)$ exceeds
$n\rho$ by a few thousandths, and the quantity $k(n) = n^2\bigl(a(n)/(n\rho\,a(n - 1)) - 1\bigr)$ lies
between $0.22$ and $0.26$ for $n$ from 17 to 24. The multiplier $C(n) = a(n)/(n!\,\rho^n)$ grows
slowly. Extrapolation under the assumption $C(n) = C + d/n$ gives, from consecutive pairs, values
between $1.587$ and $1.590$, in agreement with the numerical estimate $1.59$.

| $n$ | $a(n)/a(n - 1)$ | $a(n)/a(n - 1) - n\rho$ | $k(n)$ | $C(n)$ |
|:----|-------------:|-------------:|---------:|---------:|
| 17 | 11.15134 | 0.0086 | 0.224 | 1.5673 |
| 18 | 11.80639 | 0.0082 | 0.226 | 1.5684 |
| 19 | 12.46253 | 0.0089 | 0.258 | 1.5695 |
| 20 | 13.11732 | 0.0083 | 0.252 | 1.5705 |
| 21 | 13.77191 | 0.0074 | 0.237 | 1.5713 |
| 22 | 14.42730 | 0.0073 | 0.246 | 1.5721 |
| 23 | 15.08235 | 0.0069 | 0.243 | 1.5729 |
| 24 | 15.73770 | 0.0068 | 0.250 | 1.5735 |

: **Table 5.** Agreement of the terms of A099152 with the growth rate $\rho = 0.65545\ldots$ of the preprint of Oakwood (2026).

This is agreement, not a proof: the rate is taken from an unrefereed preprint, and the existence of a
constant multiplier has not been proved. From these data a forecast for $a(24)$ was committed before
the result was obtained (Section 5.3, check 7). The same method gives a forecast for the next term:
the ratio $a(25)/a(24)$ lies between $16.3921$ and $16.3934$, that is,
$a(25) \approx 6.3276 \cdot 10^{20}$.

# 6. Measurements on random boards

## 6.1. How we measured

The theorems of Section 3 are about the worst case. To see where hardness shows in practice, we
generated random instances near the *threshold*, the share of allowed squares at which about half of
the instances have a solution. For every instance the exact answer was found (the SAT solver CaDiCaL;
if its limit was exhausted, backtracking, then CP-SAT), and three cheap checks were run, each of which
can prove that there is no solution:

- the *local check*: there is a line with no allowed square or with one allowed square;
- *counting*: a linear program in which pieces may be placed "in fractions";
- the *check modulo 2*: a system of equations modulo 2.

An instance is called *invisible* if it has no solution and passes all three checks. The share of
invisible instances among unsolvable ones and the number of steps of plain backtracking show how hard
the instances are in practice. Predictions were committed before the runs. The details of the method
and the predictions that failed are given in Appendix E.

## 6.2. From the rook to the queen: directions

The first two series of measurements are summarised in Table 6: pieces from the rook to the queen,
different kinds of input, and the toroidal board.

| piece | input | worst case | invisible among unsolvable | median backtracking steps |
|:----------------|:----------------|:--------------------------|:----------------------|:----------------------|
| rooks | blocked squares | P | 0% | at most 35 (maximum) |
| one diagonal | blocked squares | NP-complete (Theorem 2) | 3–10% | no growth up to $n = 40$ |
| part of the second diagonal (share $q$) | blocked squares | NP-complete | at $n = 20$: 2, 7, 14, 18 and 33% for $q$ from 0 to 1 | grows with $q$ |
| queens | blocked squares | NP-complete (Gent et al.) | 90–93% for $n$ from 40 to 56 | 49,501 at $n = 40$; 1,077,866 at $n = 56$ |
| one diagonal | excluded diagonals, whole board | open; in P if the conjecture of Section 3.5 holds | 26–31% | 43,607 at $n = 16$ |
| queens | excluded diagonals, whole board | NP-complete with prescribed sets of rows and columns (Gent et al.); the whole board is not addressed in the source | 61–78% | 393 at $n = 12$; 6010 at $n = 16$; 193,943 at $n = 20$ |
| torus, one diagonal (obligatory) | blocked squares | open | from 6 to 34% for $n$ from 11 to 23 | from 11 to 85 |
| torus, queens | blocked squares | open (Brunner et al., 2025) | 65–100% | from 46 to 13,749 for $n$ from 13 to 23 |

: **Table 6.** Random instances at the threshold: from the rook to the queen by diagonal directions.

1. **The worst case and random instances differ.** With one diagonal the problem is NP-complete, but
   with randomly blocked squares almost all unsolvable instances are caught by the cheap checks, and
   backtracking does not grow up to $n = 40$. On such instances hardness appears with the second
   diagonal, and smoothly: the share of invisible instances grows with the share of second-direction
   diagonals that count.
2. **With excluded diagonals one diagonal is already hard for backtracking and for a SAT solver.** At
   $n = 16$ the median at the threshold is 43,607 backtracking steps — more than for queens (6010). At
   the same time counting refutes most unsolvable instances at once. These measurements do not show
   hardness of the problem itself: the criterion derived from the conjecture on binary X-rays
   (Section 3.5) gave the correct answer on all 2400 instances of this row.
3. **Queens at the threshold are almost invisible to the cheap checks.** Backtracking grows on average
   $2.3$ times per four squares of side ($n$ from 24 to 56), that is, roughly as $1.23^n$. This is
   consistent with the lower bound $2^{\Omega(n)}$ under the ETH for boards with blocked squares and
   with the upper bound $O^*(8^n)$ (Brunner et al., 2025).

## 6.3. From the rook to the queen: range

The third series of measurements answers the question from which range the diagonal is noticeable on
random boards. The piece attacks $h$ squares along the diagonal; one diagonal or two;
$n = 12, 16, 20, 24$; 100 instances per point, 142,800 in total. Table 7 gives the data for $n = 24$;
the rest is in Appendix E.

| $h$ | one diagonal: threshold | one diagonal: invisible, % | two diagonals: threshold | two diagonals: invisible, % | two diagonals: median backtracking steps |
|:---------|:------------|:-------------|:------------|:-------------|:--------------|
| 0 | 0.168 | 0 | 0.168 | 0 | 24 |
| 1 | 0.173 | 0 | 0.177 | 0 | 7 |
| 2 | 0.173 | 0 | 0.177 | 0 | 8 |
| 3 | 0.174 | 0 | 0.173 | 2 | 24 |
| 4 | 0.173 | 0 | 0.188 | 3 | 24 |
| 5 | 0.168 | 0 | 0.191 | 11 | 25 |
| 6 | 0.182 | 0 | 0.195 | 17 | 31 |
| 8 | 0.177 | 2 | 0.213 | 56 | 41 |
| 23 (whole) | 0.195 | 7 | 0.271 | 89 | 960 |

: **Table 7.** Random $24 \times 24$ boards: the threshold (the share of allowed squares at which half of the instances are solvable), the share of invisible instances among unsolvable ones, and the work of backtracking, depending on the range $h$. The last row is the whole diagonal.

A median number of backtracking steps below $n$ means that at this point more than half of the
instances are unsolvable and the search detects this at once.

1. **One square of the diagonal is not noticeable on random boards.** At $h = 1$ the threshold moves
   by at most $0.02$, and of the 4466 unsolvable instances with $h = 1$ the three checks together
   missed six. In the worst case the problem is already NP-complete at $h = 1$ (Theorem 4).
2. **One diagonal stays easy at every range.** The threshold rises by $0.03$–$0.06$, at most 14% of
   the instances are invisible, and backtracking does not grow.
3. **With two diagonals hardness builds up gradually.** The share of invisible instances passes 10% at
   $h = 3$ on the $12 \times 12$ and $16 \times 16$ boards and at $h = 5$ on the $20 \times 20$ and
   $24 \times 24$ boards, and becomes dominant when the range is comparable with the side of the
   board. Backtracking grows only at full range: at $n = 24$ the median is 960 steps against 24 for
   rooks.
4. **What matters is the range relative to the side of the board, not the number of squares.** Half
   of the rise of the threshold is reached at $h = 5$ for $n = 12$ and $n = 16$, at $h = 8$ for
   $n = 20$, and only at full range for $n = 24$.

# 7. The rook and the bishop as separate pieces: armies

A queen is a rook and a bishop in one piece (Section 3.1). So far we strengthened one piece: we added
diagonals to the rook. There is another way: to keep the rook and the bishop as separate pieces and
put them on one board. Each of the two pieces alone is easy. The question is the same — where does
the hardness appear — but now it is asked about the composition: from rooks only to bishops only.
This section was added in version 3.0; its results have passed fewer checks than the rest
(Section 9.3).

## 7.1. Setting

An *army* is a set of $r$ rooks and $b$ bishops on the $n \times n$ board in which no piece attacks
another. A rook attacks along its row and column, a bishop along the diagonals of both directions. A
piece cannot shield another from an attack: the piece nearest to a rook on its row is already
attacked. So the condition "no piece attacks another" is equivalent to three conditions:

- two rooks stand in different rows and different columns (they may share a diagonal);
- two bishops stand on different diagonals of both directions (they may share a row or a column);
- a rook and a bishop share neither a row, nor a column, nor a diagonal.

A rook and a bishop behave towards each other like two queens, and towards the pieces of their own
kind each in its own way.

::: {.defn title="Problem A" note="an army on a board with blocked squares"}
Given $n$, a set $A$ of allowed squares and numbers $r$ and $b$. Is there an army of $r$ rooks and $b$
bishops all of whose pieces stand in $A$?
:::

As in Problem B, blocked squares do not shield attacks. For $b = 0$ this is the problem for rooks, for
$r = 0$ the problem for bishops; both are solved by finding a matching (Section 3.1). Bishops on white
squares and bishops on black squares never attack each other; they are tied together only by the
rooks. So in the counts we distinguish how many bishops stand on the squares of each colour.

## 7.2. The worst case: easy at the edges, NP-complete in the middle

::: {.thm title="Theorem 5"}
Problem A is NP-complete. It remains NP-complete if the bishop attacks along the diagonals of one
direction only.
:::

::: {.thm title="Proposition 4"}
Let the number $k$ be fixed. If $r \le k$ or $b \le k$, Problem A is solvable in polynomial time:
$O(n^{2k})$ searches for a maximum matching suffice. The same holds for the completion of an army if
at most $k$ pieces of one of the kinds remain to be added.
:::

The result is a hill: at the edges, where the pieces of one kind are absent or few, the problem is in
P, and in the general case, when both numbers grow, it is NP-complete. In the construction of
Theorem 5 there are as many rooks as the formula has variables, and several times more bishops than
clauses. Proposition 4 is proved by exhaustive search: the pieces of the kind that is scarce are
placed in all possible ways, and the others are placed by a matching (Appendix G.2).

**Idea of the proof of Theorem 5.** The reduction is from 3-SAT (Garey, Johnson, 1979; Fig. 5). Every variable gets a column
with two allowed squares; the rook in this column chooses the value of the variable. Every literal
gets a row. The rook that chooses the value "true" for $x_i$ stands in the row of the literal
$\neg x_i$ and attacks the whole row; the rook that chooses "false" stands in the row of the literal
$x_i$. A clause has one square in the row of each of its literals, and all squares of one clause lie
on a common diagonal, so at most one bishop can stand on them. A bishop can be put in the row of a
literal only if no rook attacks the row, that is, if the literal is true. One bishop per clause is
required. It remains to prevent rooks from standing on the squares of the bishops, and bishops on the
squares of the rooks. For this purpose one more allowed square is added below every clause square in
each of three distant rows — the *ballast* — and bishops are required on all ballast squares as well.
A rook that enters the column of a clause takes three ballast squares away from the bishops and frees
at most two squares for them in the column of a variable, so the required number of bishops can no
longer be reached. The full proof is given in Appendix G.1, the check by a program in Appendix G.4.

![**Fig. 5.** The construction of Theorem 5 for the formula $(x_1 \vee x_2) \wedge (\neg x_1 \vee x_2) \wedge (x_1 \vee \neg x_2)$: the top four rows of the $121 \times 121$ board. Blue squares are variable squares, orange squares are clause squares. The rooks (R) set $x_1 = x_2 = 1$; each attacks the row of the literal that became false (lines). The squares of one clause lie on a common diagonal (dashed); the bishop (B) of a clause stands on the square of a true literal, and the squares attacked by the rooks are marked ×.](figures/fig5-army-gadget-en.pdf){width=100%}

For the formula $(x) \wedge (\neg x)$ the result is a $49 \times 49$ board with ten allowed squares,
one rook and eight bishops. The ballast is necessary: without it the construction yields an army for
495 of the 692 unsatisfiable formulas of the test set.

**What is known.** Armies of different pieces are an old topic of recreational mathematics, but the
questions asked there are about the largest number of pieces: the largest product of the numbers of
pieces of two kinds (Jelliss, 2005), the largest "value" of an army (Nagy, 2003), armies that occupy
more than half of the board (Chatham, 2024). The related problem of "peaceable armies" of queens of
two colours (OEIS A250000) is different: there the pieces of one colour may attack each other. The
number of placements is well studied for pieces of one kind (Kotesovec, 2013; Santos, 2025); in the
general theory of such counts, pieces with different moves are named as a direction for the future
(Chaiken, Hanusa, Zaslavsky, 2014). We found in the literature neither complexity results for armies
of pieces of two kinds nor counts of such armies (Appendix G.7).

## 7.3. The number of armies on the empty board

Let $M(n, b)$ be the number of armies of $n - b$ rooks and $b$ bishops on the empty $n \times n$
board: $n$ pieces in total, as in the queens problem. At the edges these are known numbers:
$M(n, 0) = n!$, and $M(n, n)$ is the number of placements of $n$ bishops (OEIS A002465). We counted
the armies of all compositions $(r, b)$, split by the colours of the bishops, for $n \le 11$
(Appendix G.5). For the $8 \times 8$ board:
$$\begin{gathered} M(8, b) = 40{,}320,\ \ 88{,}488,\ \ 294{,}296,\ \ 1{,}001{,}736,\ \ 2{,}938{,}536, \\ 7{,}107{,}240,\ \ 14{,}086{,}608,\ \ 22{,}084{,}888,\ \ 22{,}522{,}960 \end{gathered}$$
for $b = 0, 1, \dots, 8$. The dependence on the composition for $n$ from 5 to 11 is shown in Fig. 6.

![**Fig. 6.** The number of armies of $n$ pieces on the empty $n \times n$ board as a function of the number of bishops, divided by $n!$ (the number of placements of rooks only). Left: bishops; right: semi-bishops (Section 7.5). The scale is logarithmic.](figures/fig6-army-counts-en.pdf){width=100%}

1. **Every bishop in place of a rook adds placements.** For $n \ge 5$ the number of armies grows with
   every replacement of a rook by a bishop almost to the end. For $n = 11$ the best composition gives
   17 thousand times more placements than rooks only.
2. **On larger boards it pays to keep one rook.** For $n \le 8$ bishops only give the most placements,
   and for $n = 9$, 10 and 11 the composition of one rook and $n - 1$ bishops does.
3. **Colours.** On a board of even size the splits of the bishops by colour are symmetric. On an odd
   board there are more placements where more bishops stand on the squares of the colour of the
   corners: for $n = 9$ there are 1280 armies of one white and eight black bishops, and 656 armies of
   eight white bishops and one black (black is the colour of the corners).
4. **More than $2n - 2$ pieces do not fit.** This is the largest number of bishops on the board. For
   $2 \le n \le 11$ it remains the largest number of pieces for every mixed composition as well, but
   an army of $2n - 2$ pieces may contain rooks: up to six for $n = 11$.
5. **One bishop.** An army of $n - 1$ rooks and one bishop is a placement of $n$ rooks in which one of
   the rooks has no other rook on its diagonals; this rook is replaced by the bishop.

::: {.thm title="Proposition 5"}
The number of armies of $n - 1$ rooks and one bishop equals
$$M(n, 1) = \sum_{(i,\,j)} \sum_{k \ge 0} (-1)^k\, r_k(i, j)\, (n - 1 - k)!,$$
where the sum is over the squares of the board and $r_k(i, j)$ is the coefficient of $x^k$ in the
product over $t = 1, 2, \dots$ of the polynomials
$1 + (a_t + c_t)x + \bigl([a_t = 2] + [c_t = 2]\bigr)x^2$; here $a_t$ and $c_t$ are the numbers of
squares of the board at distance $t$ from the square $(i, j)$ on its diagonal of one direction and of
the other. As $n \to \infty$, the share $M(n, 1)/(n \cdot n!)$ tends to $2/e^2 \approx 0.2707$.
:::

The share $M(n, 1)/(n \cdot n!)$ is the probability that a randomly chosen rook of a random placement
is alone on its diagonals. For $n$ from 6 to 11 it stays near $0.274$; it equals $0.27114$ for
$n = 100$ and $0.27072$ for $n = 1000$; the difference from the limit decreases as $0.048/n$. The
proof is standard (Appendix G.3); we did not check the novelty of the proposition beyond the general
search.

Four rooks and nine bishops fit on the $8 \times 8$ board (there are 56 such armies), and the product
$r \cdot b$ never exceeds 36. In the problem of Jelliss (2005) on the largest product of the numbers
of pieces of two kinds, the result given for rooks and bishops is $5 \times 7 = 35$ (S. Ylikarjula),
as the best one found; checked against the page of the journal. A short search gave no later results
on this problem; we do not claim that the number 36 is new.

The counting program enumerates the placements of the rooks and counts the bishops for each of them.
Most of the work goes into the compositions with about half rooks, and the least into the edges
(Appendix G.5): this method has the same hill as the worst case.

## 7.4. Random boards

The experiment is arranged as in Section 6. A square of the board is open with probability $p$;
$n - b$ rooks and $b$ bishops must be placed; $n = 12$, 16, 20 and 24, nine compositions from rooks
only to bishops only, $47{,}430$ boards in total. For every board the exact answer was found and two
cheap checks were applied. The *separate check* asks whether the rooks fit without the bishops and
the bishops without the rooks (two matchings). *Counting* is a linear program in which pieces may be
placed "in fractions". A board is *invisible* if there is no army and both checks pass it. The results
are shown in Fig. 7, the numbers are in Appendix G.6.

![**Fig. 7.** Armies on random boards. Left: the threshold (the share of open squares at which half of the boards have an army); centre: the share of invisible boards among the unsolvable ones near the threshold; right: the median number of conflicts of the SAT solver on the boards that passed both checks (logarithmic scale; a zero median is shown as 1). Horizontal axis: the share of bishops in an army of $n$ pieces.](figures/fig7-army-random-en.pdf){width=100%}

1. **One bishop changes nothing.** If there is an army of $n - 1$ rooks and one bishop, there is also
   a placement of $n$ rooks: the bishop stands in the only square that has no rook in its row and
   column, and a rook can be put in its place. On random boards the converse is almost always true:
   among 6060 boards the answers for $b = 0$ and $b = 1$ differed on one. The threshold for $b = 1$ is
   the same as for rooks ($0.165$ for $n = 24$), and counting rejects all unsolvable boards.
2. **Bishops need half as many open squares.** For $n = 24$ the threshold falls from $0.165$ for
   rooks only to $0.084$ for bishops only; the lowest threshold, $0.076$, belongs to the composition
   with three quarters of bishops.
3. **Invisible boards occur only for mixed compositions.** At the edges there are none by
   construction: there the separate check is exact. With one bishop there are none either, and with
   one or two rooks at most 2.2%. Already with two bishops one fifth of the unsolvable boards is
   invisible (22–26%), and the largest share, 32%, belongs to the composition with a quarter of
   bishops ($n = 20$ and 24). For comparison: for queens with blocked squares, 90–93% of the
   unsolvable boards are invisible (Table 6).
4. **The solver finds the middle the hardest.** The median number of conflicts of CaDiCaL on the
   boards that passed both checks is, for $n = 24$, 320 for rooks only, 6574 for the half-and-half
   composition and 65 for bishops only. For the half-and-half composition it grows by a factor of
   $2.5$–$3.6$ per four squares of the side: 233, 743, 2651 and 6574 for $n = 12$, 16, 20 and 24; on
   the additional boards with $n = 28$ and 32 it is $25{,}687$ and $36{,}393$. But this is a
   difficulty for a resolution solver, not for the problem. The solver CP-SAT, which reasons with
   counting (a linear relaxation), finds the answer for the same boards in 10–79 conflicts (the
   medians for $n$ from 12 to 32) and in less than a second. The same is known for rooks
   (Appendix E).

These are measurements on small boards, not a statement about hardness: the boards near the threshold
are sparse (for $n = 24$ and the half-and-half composition about 46 squares are open), and the number
of conflicts depends on the solver and on the encoding.

## 7.5. A weaker bishop: semi-bishops and a short diagonal

Like the rook in Sections 3–6, the bishop can be weakened in two ways.

A **semi-bishop** attacks along the diagonals of one direction. Theorem 5 remains true for it: the
construction uses only one diagonal direction of the bishops. We counted the armies with semi-bishops
for $n \le 10$ (Fig. 6, right; Appendix G.5). At the edge $b = n$ this gives the OEIS sequence A187235
(the number of placements of $n$ semi-bishops), and all its terms up to $n = 10$ agree with ours.
There are more armies with semi-bishops than with bishops: for $n = 10$, twice as many with one
bishop and 49 times as many with nine. On random boards the hill for semi-bishops is lower: for the
half-and-half composition 3–8% of the unsolvable boards are invisible instead of 20–29%, and the
median number of conflicts of CaDiCaL for $n = 24$ is 617 instead of 6574 (Appendix G.6). As with
queens (Section 6), noticeable difficulty on random boards is tied to the second diagonal direction.

A **bishop of range $h$** attacks along a diagonal no farther than $h$ squares. For such bishops we
counted the armies of $n$ pieces for $n \le 8$ (Appendix G.5). On the $8 \times 8$ board there are 17
times more armies of four rooks and four bishops of range 1 than with ordinary bishops
($50{,}121{,}686$ against $2{,}938{,}536$), and 45 times more armies of eight bishops. We did not study
the complexity of Problem A for bishops of bounded range.

# 8. Open questions

1. **Excluded diagonals of one direction on the whole board.** This is the known open problem on
   binary X-rays of permutations (Section 3.5). The conjecture of Bebeacua, Mansour, Postnikov and
   Severini implies a polynomial algorithm, so NP-completeness should not be expected here. The
   question is to prove the conjecture or to find an algorithm that does not depend on it. The
   measurements indicate hardness for backtracking, not for the problem.
2. **The toroidal board** with one obligatory diagonal and blocked squares (a transversal of the
   cyclic Latin square through allowed cells). We found no complexity results; only combinatorial
   theorems on completing short partial transversals are known (Kuhl, McGinn, Schroeder, 2021).
3. **The size of the board.** How far can the board in Theorems 2 and 3 be shrunk, and how many
   pieces must be pre-placed for completion to stay hard? For queens, for all sufficiently large $n$
   any $n/60$ mutually non-attacking pieces can be completed, while some sets of about $n/4$ pieces
   cannot (Glock, Munhá Correia, Sudakov, 2022).
4. **Random boards with one diagonal.** Why do randomly blocked squares give easy instances, and is
   there an algorithm that is polynomial on average?
5. **Literature on the whole board.** Are the whole-board statements (blocked squares, completion)
   in the literature? The sub-board problem is known (Section 3.2). Sources behind paywalls have not
   been examined, first of all the original of Hulett, Will, Woeginger (2008).
6. **Queens: excluded diagonals on the whole board.** Gent and co-authors prove NP-completeness only
   with prescribed sets of rows and columns. For the whole board, which their generator of hard
   instances uses, we do not know the complexity.
7. **Completion with growing range.** For fixed $h$ it is polynomial (Proposition 2), for
   $h = n - 1$ it is NP-complete (Theorem 3). At which growth rate of $h(n)$ does hardness appear?
   And what is the exact bound on the number of free rows in Proposition 2? For $h = 1$ and one
   direction the exhaustive search points to 4.
8. **Growth of A099152.** What is needed is an independent verification of the growth rate claimed
   in the preprint of Oakwood (2026), an answer to the question of the constant multiplier (about
   $1.59$ from the known terms), and a confirmation of the new terms by an independent method.
9. **The numbers $T(n, h)$.** Is there a formula or a recurrence for a fixed $h \ge 2$, and what are
   the corrections to the limit of Proposition 3? A search for short recurrences with polynomial
   coefficients in the available terms for $h = 2$ and $h = 3$ found nothing
   (`count/guess_recurrence.py`); there are not enough terms for long recurrences. For a range that
   grows with the board: does the limit $\Phi(\alpha)$ of $\ln(n!/T(n, \alpha n))/n$ exist, and what
   is it? Only its values at $\alpha = 1$ are known: $0.944$ for queens (Simkin, 2023) and, by the
   preprint of Oakwood (2026), $0.422$ for semi-queens. Counting pairs gives the approximation
   $(1 - (1 - \alpha)^3)/3$ per direction; for $n$ from 9 to 14 it correctly predicts the range that
   gives 90% of the effect of one diagonal.
10. **Armies: the worst case.** What is the complexity of the completion of an army? In the
    construction of Theorem 5 the rooks are few and the bishops are many; is the problem hard when
    the bishops are few, and at what growth rate of the smaller of the numbers $r$ and $b$ does the
    hardness appear? For $\min(r, b) = O(\log n)$ the algorithm of Proposition 4 is
    quasi-polynomial. Armies with bishops of bounded range have not been studied either.
11. **Armies: counting.** Is it true for all $n \ge 2$ that an army has at most $2n - 2$ pieces
    (checked for $n \le 11$)? Are there formulas for $M(n, b)$ with $b \ge 2$, and why, from $n = 9$
    on, does the composition of one rook and $n - 1$ bishops give more placements than bishops only?
    The sequences of Section 7.3 have not been searched for in the OEIS by their terms.
12. **Armies: random boards.** Why does a placement of $n$ rooks on a random board almost always
    allow one of the rooks to be replaced by a bishop? Are mixed compositions hard on larger boards
    for solvers that reason with counting? For $n \le 32$ the median number of conflicts of CP-SAT
    grows slowly: from 10 to 79.

# 9. Code, data and author contributions

## 9.1. Relation to previous work

Problem CPM (matching with conflicting pairs of edges), on which the proofs of Theorems 2–4 are
built, is classical: its NP-completeness was proved by Itai and Rodeh (1977) and by Itai, Rodeh and
Tanimoto (1978). What is new here is its transfer to the board: conflicting pairs of edges become
squares on one diagonal.

The counting method of Section 5 is ColorSplit, the author's method for the number of queen
placements (Cherepanov, 2026). There the board is split into white and black squares, which interact
only through rows and columns; here it is split into the parts above and below the main diagonal,
which interact in the same way. The programs and values of ColorSplit are not used here.

## 9.2. Code and data

The programs, the logs of the checks and the measurement data accompany the paper as one archive.
Paths in the text are relative to the root of the archive: `code/` — the reductions of Theorems 2–4
and their verification; `count/` — the counting of A099152 and of the numbers $T(n, h)$, the partial
sums, and the forecasts recorded before the runs, with the program and logs of the Meta AI recount and
our check of them in `count/recount_meta_ai/`; `queens/` — the measurements on random boards with
the data and the predictions; `armies/` — armies of rooks and bishops: the counts on the empty board,
the experiments on random boards and the predictions (the reduction of Theorem 5 is
`code/army_reduction.py`); `literature/` — the reviews and the reports on the literature check;
`lib/` — the shared module and the exact cover solver; `paper/` — the source text of the paper, the
figures and the build script. The working notes in these folders are in Russian.

## 9.3. How the work was done: author contributions and use of AI

The work was done in December 2026 in four stages. In the first two the author worked together with
Claude, an AI model developed by Anthropic. In the third the results were checked separately by another
AI system, and in the fourth the author checked them himself.

1. **Hypotheses.** The author set the goal and the direction of the research and, together with
   Claude, tested hypotheses about where between the rook and the queen the hardness appears: what of
   it is known, what can be proved and what does not hold. The central ideas are the author's: to go
   from the simple to the hard and find the step at which NP-completeness appears, from rooks through
   one diagonal to queens; to shorten the diagonal, letting the piece attack 1, 2, …, $n$ squares, in
   order to see where the diagonal becomes a problem; to look at how the number of placements and the
   work of backtracking depend on the range; to carry ColorSplit over to one diagonal and extend
   the sequence A099152; and to put rooks and bishops on one board as separate pieces and go from
   rooks only to bishops only, distinguishing bishops on white and on black squares. Claude searched the literature, constructed the reductions and the proofs of
   Theorems 2–4 and Propositions 1–3, and proposed the explanation of the 90% observation by counting
   pairs of squares.
2. **Computations with Claude.** The author decided what to compute. Claude wrote and tested the
   programs: the verification of the reductions, the counting of A099152 by the method of Section 5,
   the counting of the numbers $T(n, h)$ and the measurements on random boards. On a two-core cloud
   machine Claude computed $a(23)$ and $T(n, h)$ up to $n = 14$ (for $h = 2$ with two diagonals, up to
   $n = 21$), compared the terms of A099152 with the growth rate of the preprint of Oakwood, recorded
   the predictions before the runs and reported which of them failed.
3. **A separate check by another AI.** At the author's request, an agent of Meta AI wrote its own
   program of the same method and recomputed $a(21)$, $a(22)$ and $a(23)$ on its own virtual machine;
   all partial sums agree with ours (Section 5.3). Claude checked this program and its logs
   (Appendix D.4).
4. **The author's own check.** The author searched the OEIS for the rows $T(n, h)$ himself and himself
   found the preprint of Oakwood (2026) on the growth rate of A099152, which Claude's search had
   missed. On a rented server (DigitalOcean, 8 vCPUs, 16 GB of memory) the author used the programs of
   the archive to compute $a(24)$ (93 minutes) and its residue modulo 4, extended the rows $T(n, h)$
   for $h = 2$, 3 and 4 to $n = 23$, 19 and 17, and repeated the computation of $a(23)$: the value,
   the number of states and all 290 partial sums agree. Claude checked the results of the server: the
   residue modulo 4, the forecasts, and the row $h = 2$ for two diagonals against A396796.

Section 7 on armies was added on 19 December 2026, after these stages. The idea and the setting are
the author's; Claude did the reduction, the proofs, the programs, the counts and the experiments in
one day. The third and the fourth stage were not carried out for this section.

The author read the paper as the work went on, pointed out inaccuracies and decided what goes into it.
Following his remarks, a reference to an unpublished manuscript was removed, as were the statement that
Claude proposed the counting method (the method is the author's ColorSplit) and the description of
computations as finished before they had finished. At his request the paper was restructured: the
main text was shortened, and the proofs were moved to appendices. Claude prepared the text, the
figures and the typesetting. The author decided to release the work as a preprint and takes
responsibility for its content.

# References

::: refs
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
- Chaiken S., Hanusa C. R. H., Zaslavsky T. A $q$-queens problem. I. General theory. Electronic Journal of Combinatorics 21(3), 2014, #P3.33. arXiv:1303.1879 (from the text of the preprint, in part).
- Chatham D. Arrangements of mutually non-attacking chess pieces of mixed type. Recreational Mathematics Magazine 11(18), 2024, 1–16 (from the abstract).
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
- Garey M. R., Johnson D. S. Computers and Intractability: A Guide to the Theory of NP-Completeness. 1979 (problems GT55 and LO2).
- Gent I. P., Jefferson C., Nightingale P. Complexity of n-Queens Completion. Journal of Artificial Intelligence Research 59, 2017, 815–848.
- Glock S., Munhá Correia D., Sudakov B. The n-queens completion problem. Research in the Mathematical Sciences 9(3), 2022, article 41.
- Hall M., Paige L. J. Complete mappings of finite groups. Pacific Journal of Mathematics 5(4), 1955, 541–549.
- Hoffman E. J., Loessi J. C., Moore R. C. Constructions for the solution of the m queens problem. Mathematics Magazine 42(2), 1969, 66–72.
- Hopcroft J. E., Karp R. M. An $n^{5/2}$ algorithm for maximum matchings in bipartite graphs. SIAM Journal on Computing 2(4), 1973, 225–231.
- Hulett H., Will T. G., Woeginger G. J. Multigraph realizations of degree sequences: maximization is easy, minimization is hard. Operations Research Letters 36(5), 2008, 594–596 (after secondary sources).
- Itai A., Rodeh M. Some matching problems. In: Automata, Languages and Programming (ICALP 1977), LNCS 52, 1977, 258–268.
- Itai A., Rodeh M., Tanimoto S. L. Some matching problems for bipartite graphs. Journal of the ACM 25(4), 1978, 517–525.
- Jelliss G. P. Chess-piece arrangement problems, part 4: Multiple unguard arrangements. The Games and Puzzles Journal 39, May–June 2005 (online, mayhematics.com/j/gpj39.htm).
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
- Nagy G. Non attacking chess pieces. IBM Research, Ponder This Challenge, August 2003 (the page of the problem: research.ibm.com/blog/ponder-this-august-2003).
- Nordh G. Perfect Skolem sets. Discrete Mathematics 308, 2008, 1653–1664. arXiv:math/0506155.
- Nordh G. A note on X-rays of permutations and a problem of Brualdi and Fritscher. arXiv:1707.03928, 2017.
- Oakwood J. The exponential growth rate of semi-queens on an ordinary board. certXiv:2612.00063, version 1, 12 December 2026 (a preprint produced with the help of AI; not refereed).
- OEIS Foundation. The On-Line Encyclopedia of Integer Sequences, sequences A000170, A000255, A002464, A002465, A099152, A110128, A117574, A187235, A189281–A189284, A250000, A274106, A333706, A378590, A396796. oeis.org (accessed 18–19 December 2026).
- Pauls. Das Maximalproblem der Damen auf dem Schachbrete. Deutsche Schachzeitung 29, 1874, 129–134, 257–267 (cited after Bell, Stevens, 2009).
- Piece of DIY. The semi-queen constant. pieceofdiy.com/queens/lab/semi_queen_constant.html, 3 October 2026, updated 16 October 2026 (a web page; a numerical estimate).
- Pratt K. Closed-form expressions for the n-queens problem and related problems. arXiv:1609.09585, 2016.
- Rusu I. Maximum weight edge-constrained matchings. Discrete Applied Mathematics 156(5), 2008, 662–672.
- Santos E. G. Counting nonattacking chess piece placements: bishops and anassas. Journal of Integer Sequences 28, 2025, article 25.8.6. arXiv:2411.16492 (in part).
- Simkin M. The number of n-queens configurations. Advances in Mathematics 427, 2023, article 109127.
- Spahn G., Zeilberger D. Counting permutations where the difference between entries located r places apart can never be s (for any given positive integers r and s). Enumerative Combinatorics and Applications 3(2), 2023, article S2R10. arXiv:2211.02550 (according to the abstract).
- Tauraso R. The dinner table problem: the rectangular case. Integers 6, 2006, article A11. arXiv:math/0507293 (according to the OEIS entry A110128).
- Valiant L. G. The complexity of computing the permanent. Theoretical Computer Science 8(2), 1979, 189–201.
- Wahid S. A. On the distribution of non-attacking bishops on a chessboard. Revista de Matemática: Teoría y Aplicaciones 8(1), 2001, 47–62.
- Wanless I. M. Transversals in Latin squares. Quasigroups and Related Systems 15, 2007, 169–190.
- Wanless I. M. Transversals in latin squares: a survey. In: Surveys in Combinatorics 2011, Cambridge University Press, 2011, 403–437.
- Zaker M. Maximum transversal in partial Latin squares and rainbow matchings. Discrete Applied Mathematics 155(4), 2007, 558–565.
:::

# Appendix A. Proofs of Theorems 2 and 3

## A.1. Source problem: matching with conflicting pairs

::: {.defn title="Problem CPM"}
Given a bipartite graph $H$ with parts $X$ and $Y$ of equal size $k$ and a set $\Pi$ of pairs of
edges. Is there a perfect matching that contains at most one edge of each pair? Such a matching is
called *valid*.
:::

::: {.thm title="Lemma 1" note="Itai, Rodeh, 1977; Itai, Rodeh, Tanimoto, 1978, Theorems 1 and 2"}
Problem CPM is NP-complete.
:::

::: {.proof}
We repeat the reduction of Itai, Rodeh and Tanimoto from satisfiability; the pairs of edges in it may
overlap. Let the formula consist of the clauses $C_1, \dots, C_m$ with $M$ literal occurrences in
total. Vertices of $X$: one per clause and $M - m$ additional ones. Vertices of $Y$: one per
occurrence. A clause is joined to its occurrences, and every additional vertex to all vertices of
$Y$. Pairs: the edges of two occurrences of one variable with opposite signs in different clauses. A
perfect matching chooses one occurrence in every clause; the other occurrences go to the additional
vertices. It is valid if and only if no two chosen occurrences are opposite, that is, if and only if
the chosen literals can be made true simultaneously. This is possible if and only if the formula is
satisfiable.
:::

From now on the vertices of the part $X$ are called rows and the vertices of the part $Y$ columns:
this is what they become on the board.

## A.2. Normal form

::: {.thm title="Lemma 2"}
From an instance $(H, \Pi)$ of Problem CPM one can build in polynomial time an instance $(H', \Pi')$
with a one-to-one correspondence of valid matchings such that: (a) the pairs are disjoint; (b) for
every edge $A$ that belongs to a pair, its column $y_A$ has degree 2; the other edge of that column
is denoted $B_A$; (c) the two edges of a pair lie in different rows.
:::

::: {.proof}
Pairs whose edges share a vertex forbid nothing; we drop them. An edge $e = (x, y)$ that belongs to
$p \ge 1$ remaining pairs is replaced by the path that passes in order through the vertices
$x, y_1, x_1, y_2, \dots, y_p, x_p, y$, where $x_q$ and $y_q$ are new vertices. The edges of the path
in order: $A_1 = (x, y_1)$, $B_1 = (x_1, y_1)$, $A_2 = (x_1, y_2)$, …, $B_p = (x_p, y_p)$,
$A_{p+1} = (x_p, y)$. The new vertices have degree 2, so a perfect matching contains either all edges
$A_q$ ("$e$ is taken") or all edges $B_q$ ("$e$ is not taken"). The $q$-th pair of the edge $e$ is
moved to the edge $A_q$, $q = 1, \dots, p$. Properties (a) and (b) hold by construction: the column
$y_q$ contains only $A_q$ and $B_q$. Property (c): the rows of the two edges of a pair differ, because
either at least one of them is new, or they are rows of original edges without a common vertex. The
graph $H'$ has $s = k + 2|\Pi|$ rows and as many columns.
:::

**Remark.** NP-completeness of Problem CPM for disjoint pairs is stated in the comment to problem
GT55 (MULTIPLE CHOICE MATCHING) of Garey and Johnson (1979) and given without proof by Cameron (1997,
Theorem 3). It does not follow from the proof of Itai, Rodeh and Tanimoto, because the pairs overlap
there (Rusu, 2008). The published proofs for disjoint pairs concern matchings of a given size (Rusu,
2008, Theorem 1: bipartite graphs of degree at most 3) and maximum matchings (Darmann, Pferschy,
Schauer, Woeginger, 2011). Lemmas 1 and 2 give a short proof for perfect matchings. Related results:
maximum rainbow matching is hard already on properly coloured paths (Le, Pfender, 2014); deciding
whether a partial Latin square with two cells in every row and column has a transversal of a given
size is NP-complete (Zaker, 2007); completing a partial Latin square is NP-complete (Colbourn, 1984).
We have not checked the text of GT55 against the book.

## A.3. Layout on the board

A set of integers is called a *Sidon set* if all differences of pairs of its distinct elements are
distinct.

::: {.thm title="Lemma 3" note="Erdős, Turán, 1941"}
For a prime $p \ge 3$ the numbers $a_i = 2pi + (i^2 \bmod p)$, $i = 0, \dots, p - 1$, form a Sidon
set.
:::

In the 1941 paper the indices run from 1 to $p - 1$ and the property is stated for sums; we add
$a_0 = 0$ and use the equivalent formulation with differences.

::: {.proof}
Let $a_i + a_j = a_k + a_l$. The residues $i^2 \bmod p$ are less than $p$ and their sums less than
$2p$, so $i + j = k + l$ and $i^2 + j^2 \equiv k^2 + l^2 \pmod p$. Then $i - k = l - j$ and
$(i - k)(i + k) \equiv (l - j)(l + j)$. If $i \ne k$, then $i + k \equiv l + j$; together with
$i + j = k + l$ this gives $2(k - j) \equiv 0$, that is, $k = j$ and $i = l$.
:::

::: {.thm title="Lemma 4" note="layout"}
Let $(H', \Pi')$ be as in Lemma 2 and let $s$ be the number of rows. There are even numbers
$\rho(x)$ for the rows and $\gamma(y)$ for the columns, computable in polynomial time, distinct
within each kind and smaller than $W = O(s^3)$, such that:

1. two different edges $(x, y)$ and $(x', y')$ of the graph $H'$ lie on the same diagonal, that is,
   $\gamma(y) - \rho(x) = \gamma(y') - \rho(x')$, if and only if they form a pair of $\Pi'$;
2. if $(x, y)$ is not an edge, the number $\gamma(y) - \rho(x)$ is not the diagonal of any edge.
:::

*Construction.* Take a prime $p$ with $\max(s, 3) \le p < 2s + 3$, number the rows $x_0, x_1, \dots$
and put $\rho(x_i) = 2a_i$ (Lemma 3); then $\rho < R = 8p^2$. Let $L = 4R$. Split the columns into
*clusters*: every original column is a cluster of its own; the two columns $y_A$, $y_{A'}$ of the
edges of one pair $\{A, A'\}$ form one cluster. Number the clusters $j = 1, 2, \dots$ and give them
the centres $g_j = jL$. The column of an original cluster gets $\gamma = g_j$. In the cluster of a
pair, $\gamma(y_A) = g_j$ and $\gamma(y_{A'}) = g_j + \rho(a') - \rho(a)$, where $a$ and $a'$ are the
rows of the edges $A$ and $A'$.

::: {.proof}
For a column of cluster $j$ and any row, the number $\gamma - \rho$ lies in the interval
$(g_j - 2R, g_j + R)$. Since $L = 4R$, the intervals of different clusters are disjoint, so only
squares of one cluster can share a diagonal. Within one column the diagonals of different rows
differ. There remain the two columns of a pair cluster: the equality
$\gamma(y_A) - \rho(x) = \gamma(y_{A'}) - \rho(x')$ is equivalent to
$\rho(x') - \rho(x) = \rho(a') - \rho(a)$. By Lemma 2 (c) $a \ne a'$, and by the Sidon property
$x = a$, $x' = a'$. So the only squares with equal diagonals are $(a, y_A)$ and $(a', y_{A'})$, that
is, the edges $A$ and $A'$. This gives both items. Distinctness of $\gamma$ within a cluster follows
from $a \ne a'$.
:::

## A.4. Filling the rest of the board

::: {.thm title="Lemma 5" note="filling"}
Let $Z \ge 1$, let $U_r$ and $U_c$ be sets of rows and columns in $[0, Z)$ of equal size, let $m$ be
even, $u = Z - |U_r|$ and $N = Z + m + u$. Take squares of three kinds:

- F1: the $i$-th smallest row of $[0, Z)$ outside $U_r$ and the column $N - i$, $i = 1, \dots, u$;
- F2: the row $N - i$ and the $i$-th smallest column of $[0, Z)$ outside $U_c$;
- F3: the squares $(Z + j, Z + m - 1 - j)$, $j = 0, \dots, m - 1$.

Then every row outside $U_r$ and every column outside $U_c$ of the $N \times N$ board contains exactly
one of these squares, and the rows of $U_r$ and the columns of $U_c$ contain none; the diagonals of
all the squares are distinct; the diagonals of F1 are at least $m + 1$, those of F2 are at most
$-(m + 1)$, and those of F3 are the odd numbers from $-(m - 1)$ to $m - 1$.
:::

::: {.proof}
Rows: outside $U_r$ in $[0, Z)$ — F1, $[Z, Z + m)$ — F3, $[Z + m, N)$ — F2; columns symmetrically. In
F1 the column decreases as the row grows, so the diagonals strictly decrease; the smallest is at least
$(N - u) - (Z - 1) = m + 1$. F2 is symmetric. The diagonal of a square of F3 is $m - 1 - 2j$.
:::

## A.5. Proofs of the theorems

::: {.proof title="Proof of Theorem 2"}
From a formula we build $(H, \Pi)$ (Lemma 1), then $(H', \Pi')$ (Lemma 2) and the numbers $\rho$,
$\gamma$, $W$ (Lemma 4). Take $Z = m = W$, $U_r = \{\rho(x)\}$, $U_c = \{\gamma(y)\}$ and the
$N \times N$ board of Lemma 5. The allowed squares are the squares $(\rho(x), \gamma(y))$ for the
edges of $H'$ and the filling squares. The diagonals of edge squares are even and smaller than $W$ in
absolute value, so they differ from the filling diagonals. A filling square is the only allowed
square of its row, so it belongs to every placement and disturbs nothing. The other pieces stand on
edge squares and form a perfect matching of the graph $H'$ with pairwise distinct diagonals; by
Lemma 4 (1) these are exactly the valid matchings. So a placement exists if and only if the formula
is satisfiable. The board size $N = O(W) = O(s^3)$ is polynomial.
:::

::: {.proof title="Proof of Theorem 3"}
*Problem E.* Put $n = W$, $R = \{\rho(x)\}$, $C = \{\gamma(y)\}$, and let $D$ be the set of the
numbers $\gamma(y) - \rho(x)$ over all pairs $(x, y)$ that are not edges. By Lemma 4 (2) edge squares
are not on diagonals from $D$, and all other squares of $R \times C$ are. So the solutions are the
valid matchings.

*Problem C.* Let $D = \{v_1 < \dots < v_q\}$. Put excluder pieces on the squares
$(2W + i, 2W + i + v_i)$, $i = 1, \dots, q$: their rows are distinct, their columns increase and lie
to the right of $W$, and their diagonals are $v_i$. Apply Lemma 5 with $Z = 3W + q + 2$ and $m = W$,
where $U_r$ and $U_c$ are the rows and columns of the edge squares and of the excluders, and put
pieces on all filling squares. The resulting set $P$ is admissible: the diagonals of the excluders
are even and smaller than $W$ in absolute value, while the filling diagonals are odd or larger than
$W$ in absolute value. Exactly the rows $R$ and the columns $C$ are free; a square of $R \times C$ is
not attacked by $P$ if and only if its diagonal is not in $D$, that is, if and only if it is an edge
square. So the completions of $P$ are the valid matchings of $H'$.
:::

::: {.proof title="Proof of Corollary 1"}
Take $\Pi$ empty. Then $H' = H$, and in the construction of Theorem 3 placements correspond
one-to-one to perfect matchings of an arbitrary bipartite graph $H$; counting them is \#P-complete
(Valiant, 1979). Membership in \#P is clear.
:::

**Remark on size.** For a formula with $M$ literal occurrences, $k = M$, $|\Pi| \le M^2/4$,
$s \le M + M^2/2$, and the board side is $O(s^3)$. The reduction is not economical, but it is
polynomial. Example (the implementation uses smaller constants): for the formula
$(x) \wedge (\neg x)$ we get $s = 4$, the board of Theorem 2 has side 2588, and the completion
instance has side 6058 with 6054 pieces pre-placed and four free rows.

# Appendix B. Proofs of Theorem 4 and Proposition 2

## B.1. Theorem 4

::: {.thm title="Lemma 6" note="strict normal form"}
From an instance $(H, \Pi)$ of Problem CPM one can build in polynomial time an instance
$(H'', \Pi'')$ with a one-to-one correspondence of valid matchings such that the pairs are disjoint
and, for every edge $A = (x_A, y_A)$ that belongs to a pair: (a) the row $x_A$ and the column $y_A$
have degree 2; (b) neither $x_A$ nor $y_A$ is an endpoint of another edge that belongs to a pair;
(c) the second edge of the row $x_A$ leads to a column, and the second edge of the column $y_A$ to a
row, that are not endpoints of edges belonging to pairs.
:::

::: {.proof}
As in Lemma 2, but the path is twice as long. An edge $e = (x, y)$ that belongs to $p$ pairs is
replaced by a path with new vertices $x_1, \dots, x_{2p}$ and $y_1, \dots, y_{2p}$ and the edges
$A_1 = (x, y_1)$, $B_1 = (x_1, y_1)$, $A_2 = (x_1, y_2)$, …, $B_{2p} = (x_{2p}, y_{2p})$,
$A_{2p+1} = (x_{2p}, y)$. A perfect matching contains either all edges $A$ or all edges $B$. The
$q$-th pair is moved to the edge $A_{2q} = (x_{2q-1}, y_{2q})$. Its row $x_{2q-1}$ contains only one
more edge, $B_{2q-1}$, which leads to the column $y_{2q-1}$; its column $y_{2q}$ contains only one
more edge, $B_{2q}$, which leads to the row $x_{2q}$. The edges carrying pairs lie in rows with odd
indices and columns with even indices, so $x_{2q}$ and $y_{2q-1}$ are not their endpoints. The graph
$H''$ has $s = k + 4|\Pi|$ rows and as many columns.
:::

**Layout.** Let $M = h + 2$ and $m = |\Pi''|$. Number the pairs $j = 0, \dots, m - 1$. For the pair
$\{A, A'\}$ with number $j$ put $\rho(x_A) = Mj$, $\rho(x_{A'}) = Mj + 1$, $\gamma(y_A) = Mj$,
$\gamma(y_{A'}) = Mj + 1$. The remaining $s - 2m$ rows get the numbers $M(m + t)$,
$t = 0, 1, \dots, s - 2m - 1$; the remaining columns likewise.

::: {.thm title="Lemma 7"}
Two edge squares of the graph $H''$ attack each other diagonally (at range $h$, in the one-sided and
in the two-sided variant) if and only if the edges form a pair of $\Pi''$.
:::

::: {.proof}
Row numbers leave remainder 0 or 1 modulo $M$, so two different rows differ either by 1 (the rows of
one pair) or by at least $M - 1 = h + 1$; the same holds for columns. Squares that attack each other
diagonally differ in row and in column by the same number between 1 and $h$. Hence by 1; their rows
are the rows $x_A$ and $x_{A'}$ of one pair, and their columns are the columns of one pair. The row
$x_A$ contains two squares: $A$ and a square in a column that belongs to no pair (Lemma 6 (c)); the
row $x_{A'}$ contains $A'$ and a square of the same kind. So the squares are $A$ and $A'$.
Conversely, the squares $A = (Mj, Mj)$ and $A' = (Mj + 1, Mj + 1)$ are adjacent on a diagonal
$c - r$.
:::

**Filling.** Take $W \ge M(s - m) + h + 1$ such that the number $g = W - s$ is coprime to $h + 1$ and
at least $(h + 1)^2 + h + 1$. Let $r_0 < \dots < r_{g-1}$ be the rows of $[0, W)$ not used by the
graph, $c_0 < \dots < c_{g-1}$ the unused columns, and $\tau(i) = (h + 1) \cdot i \bmod g$. The board
has side $N = W + g$. The allowed squares are the edge squares and the *forced* squares
$(r_i, W + \tau(i))$ and $(W + \tau(i), c_i)$, $i = 0, \dots, g - 1$.

::: {.thm title="Lemma 8"}
Every forced square is the only allowed square of its row and of its column; the rows and columns of
the graph contain no forced squares; a forced square attacks no allowed square diagonally (at range
$h$, both directions).
:::

::: {.proof}
The numbers $h + 1$ and $g$ are coprime, so $\tau$ is a permutation of $0, \dots, g - 1$; this gives
the first two claims. If two squares attack each other diagonally, their rows differ by $t$,
$1 \le t \le h$, and so do their columns.

(1) The squares $(r_i, W + \tau(i))$ and $(r_j, W + \tau(j))$, $i < j$. From $r_j - r_i \le h$ it
follows that $j - i \le h$, and $\tau(j) - \tau(i)$ equals $(h + 1)(j - i)$ or $(h + 1)(j - i) - g$.
Both numbers exceed $h$ in absolute value, because $(h + 1)(j - i) \le h(h + 1)$ and
$g \ge (h + 1)^2 + h + 1$. The same argument works for two squares of the second kind.

(2) The squares $(r_i, W + \tau(i))$ and $(W + \tau(j), c_j)$. The row difference
$W + \tau(j) - r_i$ is at most $h$ only if $r_i \ge W - h$, that is, $r_i = W - 1 - e$ with
$0 \le e < h$ (the last $h + 1$ lines of the zone are free). Then $i = g - 1 - e$,
$\tau(i) = g - (h + 1)(e + 1) > h$, and the column difference $W + \tau(i) - c_j$ exceeds $h$.

(3) A forced square and an edge square. The row and column numbers of the graph are at most
$W - 2h - 2$, while a forced square has either its column or its row at least $W$.
:::

::: {.proof title="Proof of Theorem 4"}
From a formula we build $(H, \Pi)$ (Lemma 1), $(H'', \Pi'')$ (Lemma 6) and the board. By Lemma 8 the
forced pieces belong to every placement and attack nothing diagonally. The other pieces stand on edge
squares, one in every row and every column of the graph, so they form a perfect matching of $H''$; by
Lemma 7 it is admissible if and only if it is valid. The board side $N = 2W - s = O(hs + h^2)$ is
polynomial, and membership in NP is clear. For counting take $\Pi$ empty: placements correspond to
perfect matchings of an arbitrary bipartite graph (for $h = 0$ these are simply rooks).
:::

Example: for the formula $(x) \wedge (\neg x)$ and $h = 1$ we get $s = 6$ and a $28 \times 28$ board
with 32 allowed squares (in Theorem 2 the side is 2588).

## B.2. Proposition 2

::: {.proof title="Proof of Proposition 2"}
Let the rows $R'$ and the columns $C'$ be free, $|R'| = |C'| = m$, and let $\sigma$ be a uniformly
random bijection $R' \to C'$. There are bad events of two kinds: (1) $\sigma(\rho) = \gamma$ for a
square $(\rho, \gamma)$ attacked diagonally by a piece of $P$; (2) $\sigma(\rho) = \gamma$ and
$\sigma(\rho') = \gamma'$ for two squares that attack each other diagonally. Their probabilities are
$1/m$ and $1/(m(m - 1))$. Put $D = 2h$ for one direction and $D = 4h$ for two. A free row contains at
most $D$ squares of the first kind: every piece in the rows $\rho \pm t$, $t \le h$, attacks one
square of the row $\rho$ (two with two directions); the same holds for a column. Every square belongs
to at most $D$ events of the second kind.

For random bijections, events of the form "$\sigma$ contains a given set of squares" form a negative
dependency graph when two events are joined whenever they share a row or a column (Erdős, Spencer,
1991; Lu, Székely, 2007). An event of the first kind is adjacent to at most $2D$ events of the first
kind and $2mD$ events of the second; an event of the second kind to at most $4D$ and $4mD$. In the
asymmetric local lemma take the weights $x_1 = 2/m$ and $x_2 = 2/(m(m - 1))$. The condition for an
event of the second kind,
$$\frac{1}{m(m - 1)} \le x_2\,(1 - x_1)^{4D}\,(1 - x_2)^{4mD},$$
holds if $(1 - 8D/m)(1 - 8D/(m - 1)) \ge 1/2$, in particular for $m - 1 \ge 32D$; the condition for
an event of the first kind is weaker. For $D = 2h$ this is $m \ge 64h + 1$, for $D = 4h$ it is
$m \ge 128h + 1$. Then with positive probability no bad event occurs, that is, a completion exists.
If $m$ is below this bound, the number of free rows is bounded by a constant, and a completion can be
found by exhaustive search in time independent of $n$.
:::

**Relation to a known theorem.** That a completion exists when there are enough free rows also
follows from a general theorem on conflict-free matchings (Coulson, Perarnau, 2017, Theorem 4). If in
a bipartite graph with $m$ vertices in each part all degrees are at least $(1/2 + \varepsilon)m$ and
every edge lies in at most $\mu m$ conflicting pairs, then for $m$ large enough there is a perfect
matching without conflicting pairs ($\mu$ depends on $\varepsilon$). In our case the vertices are the
free rows and columns, the edges are the squares not attacked by the pieces of $P$ (the degrees are
at least $m - D$), and the conflicting pairs are the pairs of squares that attack each other
diagonally (every square lies in at most $D$ pairs). That theorem gives no explicit constants;
applying the local lemma directly to the nearly complete graph gives the bounds $64h + 1$ and
$128h + 1$.

**Exhaustive search on small boards.** The constants were not optimised; the true bound is much
lower. Exhaustive search over all admissible partial placements on small boards
(`count/complete_range.c`) gives the largest number of free rows for which a non-completable
placement still exists (Table 8).

| range and number of diagonals | $n = 5$ | 6 | 7 | 8 | 9 | 10 | 11 |
|:------------------------------|:-------|:-------|:-------|:-------|:-------|:-------|:-------|
| $h = 1$, one | 2 | 2 | 3 | 3 | 3 | 3 | 3 |
| $h = 2$, one | 3 | 3 | 3 | 4 | 4 | 4 | — |
| $h = 3$, one | 3 | 4 | 4 | 4 | 5 | 5 | — |
| $h = 1$, two | 3 | 4 | 4 | 4 | 5 | 5 | — |
| $h = 2$, two | 3 | 4 | 5 | 5 | 6 | 6 | — |
| $h = 3$, two | 3 | 4 | 5 | 5 | 6 | 6 | — |

: **Table 8.** The largest number of free rows for which the $n \times n$ board has an admissible partial placement that cannot be completed.

For $h = 1$ and one direction, on boards of side up to 11 every admissible partial placement with
four or more free rows can be completed (for $n = 11$, $2.03 \cdot 10^9$ partial placements were
checked). In the other rows of the table the value still grows with the board: the boards are small
compared with the range.

# Appendix C. Proofs of Propositions 1 and 3

## C.1. The toroidal board

::: {.thm title="Proposition 1"}
Consider the toroidal $n \times n$ board on which every row, every column and every diagonal
$(c - r) \bmod n$ must carry exactly one piece. For even $n$ there is no placement. Counting and the
local check do not see this. The check modulo 2 sees it if and only if $n \equiv 2 \pmod 4$.
:::

::: {.proof}
(1) The columns $c_r$ form a permutation, so $\sum_r (c_r - r) \equiv 0 \pmod n$. The diagonals are
all different, so the same sum equals $n(n - 1)/2 \equiv n/2 \pmod n$ — a contradiction for even $n$.

(2) The fractional solution "$1/n$ on every square" is feasible and every line has $n$ squares, so
counting and the local check are blind.

(3) The system modulo 2 is inconsistent if and only if there is a set of rows, columns and diagonals
with indicators $f$, $g$, $w$ such that $f(r) + g(c) + w(c - r) = 0$ for all $r$, $c$ and the number
of chosen lines is odd. Substituting $r = c$ and $r = 0$ gives $f = g + w(0)$,
$w = g + g(0) + w(0)$ and $G(c) = G(r) + G(c - r)$ for $G = g + g(0)$. So $G$ is a homomorphism from
the integers modulo $n$ to the integers modulo 2: zero or, for even $n$, the parity of the number. In
the first case 0 or $2n$ lines are chosen. In the second each indicator equals 1 on exactly $n/2$
values, $3n/2$ lines in total; this is odd exactly when $n \equiv 2 \pmod 4$.
:::

Part (1) goes back to Euler (1782): the cyclic Latin square of even order has no transversal
(Wanless, 2011, Theorem 2.2, with generalisations; in the survey of Wanless, 2007, the same fact is
given as a consequence of a theorem of Maillet). Placements of semi-queens on the torus are the
transversals of the cyclic Latin square and the orthomorphisms of the integers modulo $n$ (Eberhard,
Manners, Mrazović, 2019). Part (3) is an elementary observation. We did not find it stated
explicitly; it follows from the description of the dependencies between the lines of a 3-net by
characters (Moorhouse, 1991, Theorem 4.2 and Corollary 4.3). More precisely, the system modulo $m$ is
inconsistent if and only if $m$ is divisible by the largest power of two dividing $n$; a certificate
modulo that power is contained in the proof of Hall and Paige (1955, Theorem 5). Part (3) was checked
by a program for even $n$ from 2 to 40.

## C.2. The limit for a fixed range

::: {.proof title="Proof of Proposition 3"}
The argument is standard: sums over sets of events and the Bonferroni inequalities. Let $\sigma$ be a
uniformly random permutation, with pieces on the squares $(i, \sigma(i))$. An event is "the pieces in
the rows $i$ and $i + t$ attack each other diagonally": $\sigma(i + t) = \sigma(i) + t$, and for the
second direction $\sigma(i + t) = \sigma(i) - t$; here $1 \le t \le h$. For every $t$ and every
direction there are $n - t$ events, each of probability $(n - t)/(n(n - 1))$, so the sum of the
probabilities $S_1 = \lambda(n, h)$ tends to $\lambda = h$ (one direction) or $\lambda = 2h$ (two).
Let $S_r$ be the sum, over all sets of $r$ events, of the probabilities that all the events of the
set occur. We show that $S_r \to \lambda^r/r!$ for every $r$.

The number of sets in which the rows of all $r$ events are pairwise distinct is
$(\lambda n)^r/r! \cdot (1 + O(1/n))$, and each has probability $n^{-r}(1 + O(1/n))$: the values of
$\sigma$ in the $2r$ rows are given by $r$ numbers, and almost all such tuples of numbers give $2r$
distinct values. The contribution of these sets tends to $\lambda^r/r!$. For the other sets consider
the graph whose vertices are the rows and whose edges are the events. The rows of a connected
component lie in a window of height at most $h(v - 1)$, where $v$ is the number of its rows, and all
the values of $\sigma$ in the component are determined by one of them. Hence there are $O(n^c)$ sets
with a given shape of the graph, and each has probability $O(n^{c - v})$, where $c$ is the number of
components and $v$ the total number of rows; their contribution is $O(n^{2c - v})$. If some component
has more than two rows, then $2c - v \le -1$. If every component has two rows but there are more
events than components, then some two events concern the same pair of rows and different directions,
and they are incompatible. For given $r$ and $h$ there are finitely many shapes of the graph, so the
contribution of the other sets is $O(1/n)$.

By the Bonferroni inequalities the probability that no event occurs is at most the sum
$\sum_{r=0}^{R} (-1)^r S_r$ for even $R$, and at least that sum for odd $R$. Passing to the limit
first in $n$ and then in $R$ gives $e^{-\lambda}$.
:::

The convergence is slow: for finite $n$ the mean number of pairs is below its limit by about $h^2/n$
per direction. Numerical checks of the proposition are given in Appendix D.2.

# Appendix D. Verification by code and details of the counting

## D.1. Verification of the reductions

All steps of the constructions are implemented and compared with exhaustive search or a SAT solver on
small instances. Theorems 2 and 3: the program `code/reduction.py`, the log `code/verify.log`
(Table 9). Theorem 4: the program `code/range_reduction.py`, the log `code/range_verify.log`
(Table 10).

| what was compared | instances | discrepancies |
|:------------------------------------------------------|:----------------------------|:----------------|
| number of valid matchings (independent enumeration) and number of placements on edge squares after Lemmas 2 and 4; both items of Lemma 4 | 3000 (2157 with pairs; 1557 solvable, 826 with more than one solution) | 0 |
| properties of the filling (Theorem 2) and of completion (Theorem 3): the set $P$ is admissible, the free squares are exactly the edge squares | 300 boards, side up to 81,219 | 0 |
| answer for the full board of Theorem 2 (CaDiCaL) and for the source problem | 60 boards, side up to 9501 (39 solvable) | 0 |
| satisfiability of the formula and solvability of the constructed instance | 400 formulas (269 satisfiable) | 0 |
| number of placements and number of perfect matchings (Corollary 1) | 300 | 0 |

: **Table 9.** Verification of the constructions of Theorems 2 and 3 and of Corollary 1.

Rows were placed in two ways: by Lemma 3 and by a greedily built Sidon set.

| what was compared | instances | discrepancies |
|:------------------------------------------------------|:----------------------------|:----------------|
| number of valid matchings before and after Lemma 6; properties of the strict normal form | 2000 (1249 with pairs) | 0 |
| properties of the board (Lemmas 7 and 8) and the number of placements on the board against the number of valid matchings; $h = 1, 2, 3, 4$; one and two directions | 1800 boards, side up to 150 | 0 |
| answer for the full board (CaDiCaL, the constraint "at most one piece on $h + 1$ consecutive squares of a diagonal") and for the source problem | 240 boards | 0 |
| satisfiability of the formula and solvability of the constructed board | 240 formulas (210 satisfiable) | 0 |

: **Table 10.** Verification of the construction of Theorem 4.

## D.2. The numbers $T(n, h)$

Table 11 gives the values of $T(n, h)$ for $n = 10$, 12 and 14.

| $h$ | one, 10 | one, 12 | one, 14 | two, 10 | two, 12 | two, 14 |
|:---|----------:|------------:|---------------:|----------:|------------:|---------------:|
| 0 | $3{,}628{,}800$ | $479{,}001{,}600$ | $87{,}178{,}291{,}200$ | $3{,}628{,}800$ | $479{,}001{,}600$ | $87{,}178{,}291{,}200$ |
| 1 | $1{,}468{,}457$ | $190{,}899{,}411$ | $34{,}361{,}893{,}981$ | $479{,}306$ | $63{,}779{,}034$ | $11{,}661{,}506{,}218$ |
| 2 | $660{,}232$ | $82{,}948{,}157$ | $14{,}574{,}813{,}942$ | $93{,}566$ | $11{,}230{,}254$ | $1{,}935{,}993{,}604$ |
| 3 | $332{,}695$ | $39{,}474{,}991$ | $6{,}671{,}940{,}717$ | $32{,}100$ | $2{,}937{,}150$ | $435{,}427{,}406$ |
| 4 | $187{,}514$ | $20{,}645{,}594$ | $3{,}305{,}519{,}528$ | $12{,}000$ | $830{,}700$ | $108{,}701{,}428$ |
| 5 | $123{,}799$ | $11{,}962{,}009$ | $1{,}780{,}135{,}798$ | $3{,}896$ | $274{,}404$ | $31{,}486{,}360$ |
| 6 | $97{,}193$ | $7{,}921{,}210$ | $1{,}049{,}954{,}424$ | $1{,}752$ | $97{,}324$ | $10{,}249{,}676$ |
| 7 | $86{,}384$ | $6{,}067{,}013$ | $696{,}041{,}450$ | $1{,}028$ | $44{,}132$ | $3{,}883{,}684$ |
| 8 | $82{,}962$ | $5{,}214{,}097$ | $524{,}053{,}722$ | $780$ | $24{,}052$ | $1{,}753{,}312$ |
| 9 | $82{,}297$ | $4{,}845{,}806$ | $437{,}451{,}903$ | $724$ | $16{,}336$ | $878{,}584$ |
| 10 | — | $4{,}721{,}800$ | $394{,}812{,}979$ | — | $14{,}392$ | $543{,}612$ |
| 11 | — | $4{,}698{,}655$ | $375{,}850{,}368$ | — | $14{,}200$ | $410{,}972$ |
| 12 | — | — | $369{,}158{,}166$ | — | — | $371{,}116$ |
| 13 | — | — | $367{,}854{,}835$ | — | — | $365{,}596$ |

: **Table 11.** The number of placements $T(n, h)$ for $n = 10$, 12 and 14. The column headings give the number of diagonals and $n$.

At $n = 14$ with one diagonal the number of placements drops at successive steps of the range by
factors of $2.54$, $2.36$, $2.18$, $2.02$, $1.86$, $1.70$, $1.51$, $1.33$, $1.20$, $1.11$, $1.05$,
$1.02$ and $1.00$, and with two diagonals by factors of $7.48$, $6.02$, $4.45$, $4.01$, $3.45$,
$3.07$, $2.64$, $2.22$, $2.00$, $1.62$, $1.32$, $1.11$ and $1.02$.

**How the numbers were obtained and checked.** For $n \le 11$: exhaustive search
(`count/counts_range.c`); for $n = 12$, 13 and 14: a row-by-row dynamic program
(`count/counts_range_dp.c`) whose state is the set of occupied columns together with the columns of
the last $h$ rows. The dynamic program agrees with the exhaustive search for $n \le 11$; the values
for $n = 12$, 13 and 14 are confirmed by a second, separately written exhaustive search
(`count/time_range.c`). For $h = 1$ and for the full range the values agree with the known sequences,
and the row $h = 2$ for two diagonals agrees with A396796 for $n \le 23$. The comparison with A396796
exposed an error in the first version of the dynamic program for $n \ge 16$ (the number of column 15
coincided with an internal marker); the error is fixed, and it did not affect the values for
$n \le 14$. All the values are in `count/range_all.txt`.

**Extending the rows.** On the author's server the same dynamic program extended the rows $h = 2$ to
$n = 23$, $h = 3$ to $n = 19$ and $h = 4$ to $n = 17$ for both numbers of diagonals
(`count/results/range_droplet/`). The largest computation, $h = 2$ at $n = 23$, took 36 to 40 minutes
and about 12 GB of memory. For two diagonals and $h = 2$ all 9 new values agree with A396796. For the
other rows there is no check by another method for $n \ge 15$, apart from internal consistency ($T$
decreases as $h$ grows). The terms of the five rows not found in the OEIS are given in Table 12.

| piece | terms, starting from $n = 0$ |
|:------------------|:------------------------------------------------------------------------------|
| one diagonal, $h = 2$ | 1, 1, 1, 3, 8, 30, 157, 1048, 7929, 68251, 660232, 7069407, 82948157, 1058074881, 14574813942, 215575225911, 3407132220806, 57297666954631, 1021483869401190, 19241858439177545, 381867237059332778, 7963188457134665417, 174076897218450173977, 3980526409884799058207 |
| one diagonal, $h = 3$ | 1, 1, 1, 3, 7, 23, 104, 625, 4446, 35887, 332695, 3451519, 39474991, 493046217, 6671940717, 97190501908, 1515896926936, 25199348865019, 444675889028552, 8300567134868874 |
| one diagonal, $h = 4$ | 1, 1, 1, 3, 7, 23, 86, 452, 2819, 21283, 187514, 1867270, 20645594, 250445635, 3305519528, 47134354131, 721722431285, 11806182209759 |
| two diagonals, $h = 3$ | 1, 1, 0, 0, 2, 10, 24, 96, 612, 4268, 32100, 285268, 2937150, 34040108, 435427406, 6074760940, 91561906608, 1480891461918, 25557754647426, 468480032026130 |
| two diagonals, $h = 4$ | 1, 1, 0, 0, 2, 10, 8, 56, 304, 1820, 12000, 88712, 830700, 8989664, 108701428, 1443294456, 20812451098, 324156199246 |

: **Table 12.** The terms of the five sequences $T(n, h)$ not found in the OEIS, starting from $n = 0$.

**Checks of Proposition 3.** The ratio of $T(n, h)/n!$ to the limit at the largest computed $n$ is
$1.14$ (one diagonal, $h = 2$), $1.37$ ($h = 3$) and $1.81$ ($h = 4$); for two diagonals it is
$1.10$, $1.55$ and $2.72$. It decreases as $n$ grows in all six rows, but slowly. For two diagonals
and $h = 2$ the ratio $T(n, h)/n!$ equals $0.0222$ at $n = 14$ and $0.0201$ at $n = 24$ (from
A396796), the limit being $e^{-4} = 0.0183$; extrapolating the exact terms of A396796 by a polynomial
in $1/n$ gives between $0.0182$ and $0.0186$ (`count/pair_count.py`). A Monte Carlo count on
$100 \times 100$ and $400 \times 400$ boards agrees with the limit (`count/mc_limit.py`): at
$n = 400$, $h = 2$ and one diagonal the share is $0.1355 \pm 0.0005$ against $e^{-2} = 0.1353$.

**Work of backtracking.** As a reference point we measured the work of a plain backtracking search
that counts all placements row by row (`count/time_range.c`; a node is a placed piece). The results
are given in Table 13.

| | rooks | $h = 1$ | $h = 2$ | $h = 4$ | full range |
|:----------------------------------|:----------|:----------|:----------|:----------|:-------------|
| one diagonal: nodes at $n = 13$ | $1.69 \cdot 10^{10}$ | $7.25 \cdot 10^{9}$ | $3.39 \cdot 10^{9}$ | $9.76 \cdot 10^{8}$ | $2.64 \cdot 10^{8}$ |
| one diagonal: growth from $n = 12$ to $n = 13$, times | 13.00 | 12.84 | 12.57 | 11.71 | 8.63 |
| two diagonals: nodes at $n = 13$ | $1.69 \cdot 10^{10}$ | $2.68 \cdot 10^{9}$ | $5.60 \cdot 10^{8}$ | $5.89 \cdot 10^{7}$ | $4.67 \cdot 10^{6}$ |
| two diagonals: growth from $n = 12$ to $n = 13$, times | 13.00 | 12.83 | 12.13 | 9.90 | 5.46 |

: **Table 13.** The work of backtracking on the empty board.

For rooks the number of nodes grows almost exactly $n$ times from the board $n - 1$ to the board $n$.
For a fixed $h$ the growth factor is close to $n$, and in the measured range its lag behind $n$ on
the whole decreases as the board grows (one diagonal, $h = 1$: $0.22$, $0.19$, $0.18$, $0.16$ for
$n = 10, \dots, 13$; two diagonals, $h = 4$: $3.68$, $3.71$, $3.39$, $3.10$). At full range the
factor is noticeably smaller than $n$ and falls further behind. A diagonal of fixed range shortens
the search but leaves the character of its growth the same; it changes only when the range grows with
the board. This is a measurement of one algorithm on the empty board, not a statement about the
complexity of the problems of Section 3.

## D.3. The program that counts A099152

The states of the method of Section 5.2 are kept in "buckets" (layer $d$, number of pieces $j$,
displacement sum $s$). The bucket $(d, j, s)$ is built from the buckets $(d + 1, j, s)$ and
$(d + 1, j - 1, s - d)$, so the computation goes in increasing $s$, only a narrow band of buckets
lies on disk, and memory holds one bucket or a part of it per thread. The reflection
$(r, c) \to (n - 1 - c, n - 1 - r)$ preserves every diagonal; one representative of each pair of
states is stored. The cut by the displacement sum is almost exact: at $n = 18$ it leaves $7.52$
million states in the last layer, of which $7.27$ million are actually needed (experiment
`count/experiments/dp2.c`). The program is `count/sqcount.c`.

The number of states grows about 9 times per two steps of $n$ (4 times when passing to odd $n$ and
$2.3$ times when passing to even $n$), and so do the time and the disk space. The counters are 64-bit
with an overflow check; there was no overflow at $n = 23$ and $n = 24$. For $n = 23$ the buckets were
split into 8 parts, for $n = 24$ into 16. The time for $n = 23$ was measured while other computations
were running on the same machine. The partial sums for $n = 22$ and 23 and the log of rounds for
$n = 24$ are in `count/results/`.

For comparison we also made a direct transfer of ColorSplit to one diagonal: colouring by the parity
of $c - r$, enumeration of the sets of one colour one by one, the parity law, no symmetries
(`count/experiments/semi_cs.c`). Table 14 compares it with the working program.

| $n$ | direct transfer: search steps | time, s | `sqcount`: states | time, s |
|:----|:------------|:--------|:------------|:--------|
| 14 | $1.99 \cdot 10^{8}$ | 2.5 | $1.03 \cdot 10^{5}$ | 0.1 |
| 15 | $1.22 \cdot 10^{9}$ | 15 | $4.03 \cdot 10^{5}$ | 0.2 |
| 16 | $8.15 \cdot 10^{9}$ | 102 | $9.20 \cdot 10^{5}$ | 0.3 |

: **Table 14.** The direct transfer of ColorSplit and the working counting program.

The number of steps of the direct transfer grows 6–7 times per unit of $n$, the number of states
about three times on average. A direct transfer on a GPU would be an independent check of the new
terms: it is a different algorithm and different code. By the measurements of the prototype it is
much more expensive than counting queens: at $n = 14$ it makes 15 times more search steps than the
same prototype for queens (8 times at $n = 12$), and the ratio grows with $n$.

## D.4. Checks of the new terms: the full list

1. All known terms $a(1), \dots, a(22)$ are reproduced.
2. The partial sums over the triples "number of pieces above the main diagonal, sum of their
   displacements, whether there is a piece on the main diagonal" for $n \le 12$ coincide with an
   independent enumeration of all placements (`count/brute_sums.c`).
3. The first version of the program (without splitting buckets), the working version, and the working
   version with buckets split into 8 parts and a threshold of 2000 records give identical partial
   sums for $n \le 17$.
4. A check modulo 4. The symmetries of the problem are the transposition $T$, the rotation by 180°
   and their product (which preserves every diagonal, so only the anti-diagonal is fixed by it).
   Hence $a(n) \equiv \mathrm{fix}_T + \mathrm{fix}_R - 1 \pmod 4$, where $\mathrm{fix}_T$ and
   $\mathrm{fix}_R$ are the numbers of placements symmetric under $T$ and under the rotation. They
   are counted by a separate program (`count/sym_mod4.c`). The formula agrees with all known terms
   ($n$ from 1 to 22). For $n = 23$: $\mathrm{fix}_T = 4{,}815{,}002{,}197$,
   $\mathrm{fix}_R = 861{,}237{,}693$, hence $a(23) \equiv 1 \pmod 4$, as obtained; the symmetric
   placements were counted while the value of $a(23)$ was not yet known. For $n = 24$ (the author's
   server): $\mathrm{fix}_T = 2{,}430{,}145{,}085$, $\mathrm{fix}_R = 9{,}106{,}121{,}793$, hence
   $a(24) \equiv 1 \pmod 4$, as obtained.
5. A recount of $a(23)$ with the build that does not use the symmetry (all states are stored, twice
   as many; the `-DNOSYM` switch) gave the same value and the same 290 partial sums.
6. A recount of $a(23)$ with the same program on the author's server (8 threads, 16 bucket parts)
   gave the same value, the same number of states ($3{,}111{,}473{,}537$), the same largest bucket
   and the same 290 partial sums: the result files agree line by line. This checks reproducibility on
   another machine; it is not an independent recount.
7. *A separately written program.* At the author's request, an agent of Meta AI wrote its own program
   of the same method (`count/recount_meta_ai/sqcount_indep.c`) and ran it on its own virtual machine
   for $n = 21$, 22 and 23; the logs are in the same folder. The program is built differently: the
   states are kept in sorted arrays and merged rather than kept in hash tables; the symmetry is not
   used, so there are about twice as many states; the cut by the displacement sum and the checkpoints
   are its own. The values $a(21)$, $a(22)$ and $a(23)$ agree with the known ones, and all 252 partial
   sums for $n = 22$ and all 290 for $n = 23$ agree with ours. The logs were produced by this program:
   for $n \le 17$ it gives the known terms, our run for $n = 22$ reproduced its log in every number,
   and for $n = 23$ we reproduced the first 20 of the 22 layers (up to $935{,}587{,}281$ states). We
   did not repeat the last two layers and the final join for $n = 23$: they need about 75 GB of disk.
   The comparison is `count/recount_meta_ai/compare.py`.
8. For $n = 24$ the first rounds ($s$ from 78 to 81) of the computation on the author's server and of
   the cloud run gave the same numbers of states and the same largest bucket.
9. The forecast committed before the run (`count/PREDICTIONS.md`): the ratio
   $a(23)/a(22) = 15.08 \pm 0.02$ (the ratios of consecutive terms grow almost linearly, in steps of
   about $0.655$). Obtained: $15.0824$. The step $0.655$ coincides with the rate $\rho$ of the
   preprint of Oakwood (2026), which we did not know of when the forecast was written.
10. The forecasts for $a(24)$ committed before the result was obtained: the ratio
   $a(24)/a(23) = 15.74 \pm 0.04$ (18 December 2026) and, from the rate $\rho$, between $15.7369$
   and $15.7383$ (19 December 2026). Obtained: $15.73770$; both forecasts held.

The value of $a(23)$ is supported by checks 1–7 and 9, and the value of $a(24)$ by checks 1–4, 8 and
10; there was no recount of $a(24)$ without the symmetry or by a second program. There is no recount by
another method yet.

# Appendix E. Details of the measurements

**Method.** For each piece and kind of input, random instances were generated near the threshold
(about half have a solution). For each instance: the answer (CaDiCaL 1.5.3; if its limit was
exhausted, backtracking, then CP-SAT), the local check (a line with no allowed square or with one),
counting (a linear program), the check modulo 2, and the number of steps of backtracking without
memory. Predictions were committed before the runs; those that failed are listed in
`queens/LADDER.md`. There were 40–100 instances per point. Unlike the generators of Gent and
co-authors (2017, Section 5), which keep at least four free squares in every row and column, ours do
not reject empty or nearly empty lines: these are caught by the local check. CaDiCaL conflict counts
depend on the encoding of the at-most-one constraints; we use the pairwise encoding (for every line,
one clause for every pair of its squares).

For rooks the counting check is exact: this is a classical fact — all vertices of the bipartite
perfect matching polytope are integral (the constraint matrix is totally unimodular). The
implementation was checked against this fact on 3300 instances, with no discrepancy.

**On Table 6.** The position of the threshold for queens is known: in Gent and co-authors (2017,
Section 5.2) the transition lies at $\kappa \approx 0.97$, that is, at about $6.5 \cdot n^{0.03}$
free squares per row ($n$ up to 60). With excluded diagonals and one diagonal, CaDiCaL needs up to
775 thousand conflicts on some instances, while counting refutes most unsolvable instances at once
(185 of 218 at $n = 12$, 127 of 170 at $n = 16$). This is the known gap between resolution and
counting arguments: the pigeonhole principle needs exponential resolution refutations, while cutting
planes refute it in polynomial time (Buss, Nordström, 2021). The criterion derived from the
conjecture on binary X-rays was checked on 2400 instances at $n = 12$, 16 and 20.

**On Table 7.** The share of allowed squares $p$ varied from $0.10$ to $0.60$ in steps of $0.025$;
100 instances per point, 142,800 in total (`queens/ladder3.py`; the predictions committed before the
run are in `queens/PREDICTIONS3.md`, the full table in `queens/range_table.md`). All answers were
obtained by CaDiCaL within its limit. The threshold is the share of allowed squares at which half of
the instances are solvable; invisible instances are counted at the grid point nearest to the
threshold. A median number of backtracking steps equal to $n$ means that a solution was found without
backtracking; a value below $n$ means that at this grid point more than half of the instances are
unsolvable and the search detects this at once. At $h = 1$ the threshold moves by at most $0.02$ (by
$0.021$ at $n = 12$). The share of invisible instances for all sizes is given in Table 15.

| $h$ | $n = 12$ | $n = 16$ | $n = 20$ | $n = 24$ |
|:----------------|:----------------|:----------------|:----------------|:----------------|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 2 | 0 | 0 | 0 |
| 2 | 7 | 6 | 4 | 0 |
| 3 | 12 | 11 | 3 | 2 |
| 4 | 31 | 19 | 7 | 3 |
| 5 | 54 | 37 | 20 | 11 |
| 6 | 56 | 31 | 36 | 17 |
| 8 | 64 | 53 | 36 | 56 |
| $n - 1$ | 91 | 92 | 96 | 89 |

: **Table 15.** Two diagonals: the share of invisible instances among unsolvable ones at the threshold, %.

**Predictions.** The predictions about monotonicity of the threshold, the small rise with one
diagonal, the growth of backtracking and the exactness of counting for rooks held. Specific ones
failed: at $n = 24$ the threshold for two diagonals rose by $0.103$ (at least $0.12$ was expected),
and at $n = 20$ the midpoint of the rise fell at $h = 8$ (3–6 was expected); at $n = 12$ the shift of
the threshold at the first step is $0.021$ (at most $0.02$ was expected); with one diagonal of full
range at $n = 20$, 13% of the instances are invisible (at most 8% was expected). The comparison is in
`queens/range_eval.txt`.

# Appendix F. Literature review

The level at which each source was checked (full text, abstract, secondary source) is given in the
folder `literature/`: in the reviews `RESEARCH_1.md` and `RESEARCH_2.md` and in the reports
`literature_check.md` and `range_search.md` (all in Russian). In the reference
list, sources not read in the original are marked "according to the abstract" or "from secondary
sources".

## F.1. What is known about problems on the board

Table 16 collects the known results on the complexity of placement problems.

| setting | complexity | source |
|:-----------------------------------|:------------------------|:------------------------------------|
| Is there a placement of $n$ queens on the empty board | P: "yes" for all $n$ except 2 and 3; a placement is given by a formula | Pauls (1874), first proof, see Bell, Stevens (2009), Theorem 3; explicit constructions: Hoffman, Loessi, Moore (1969); Bernhardsson (1991) |
| Number of queen placements | exact values known only for small $n$; asymptotics known | Simkin (2023) |
| Queens: completion, blocked squares, excluded diagonals with prescribed sets of rows and columns | NP-complete and \#P-complete | Gent, Jefferson, Nightingale (2017): Theorem 37, Corollary 38 and the remark after the proof of Theorem 37 (Problem 4) |
| Rows, columns and one diagonal direction; all prescribed line sums are 0 or 1 | NP-complete; with two line directions — P | Brunetti, Del Lungo, Gritzmann, de Vries (2008); Gardner, Gritzmann, Prangenberg (1999) |
| One piece in every row, column and coloured region; pieces are not adjacent, even diagonally (the Parks puzzle) | NP-complete | Minevich, Cunningham, Karan, Gyllinsky (2024) |
| $m$ queens on the white squares of a rectangular board; black squares block the lines of attack | NP-complete; remains NP-complete when a queen attacks at most two squares away | Martin (2007) |
| A largest set of mutually non-attacking queens on a polyomino (pieces do not attack across holes) | NP-complete, counting is \#P-complete; for rooks the search is polynomial | Langlois-Rémillard, Müßig (2026); Alpert, Roldán (2021) |
| Rooks with blocked squares | P (perfect matching); counting is \#P-complete | classical; Valiant (1979) |

: **Table 16.** Known results on the complexity of placement problems.

## F.2. Theorems 2 and 3

The statement of Theorem 3 about Problem E is known in other terms (Brunetti et al., 2008,
Theorem 1; Hulett, Will, Woeginger, 2008). We did not find Theorem 2 and the statement of Theorem 3
about Problem C in the literature (check of 18 December 2026: 73 queries and 66 papers citing Gent
and co-authors); this does not prove that no such results exist. Gent and co-authors consider queens
only, and their constructions use both diagonal directions: sum-diagonals link the gadgets,
difference-diagonals are excluded inside the clause gadget. The reduction there goes from restricted
1-in-3-SAT through a problem with excluded diagonals of both directions and prescribed sets of rows
and columns (their Problem 4); the four steps of the chain (Theorems 36, 23, 19, 13) preserve the
number of solutions.

## F.3. Theorem 4 and Proposition 2

A separate search was made on 19 December 2026; the queries and the sources are listed in the report
`range_search.md`. We did not find Theorem 4. The closest results we found:

- *The Parks puzzle* (also known as Star Battle; a special case is the LinkedIn game Queens): one
  piece in every row, column and coloured region, pieces not adjacent even diagonally. It is
  NP-complete (Minevich, Cunningham, Karan, Gyllinsky, 2024). This is the two-sided case $h = 1$ with
  an additional condition on regions, and the proof there is built entirely on the regions; the paper
  does not address the variant without regions and with blocked squares (the text was read through an
  extraction tool). The generalisation of the sequence A002464 in that paper goes by the number of
  pieces per row and column, not by range (according to the abstract).
- *Queens of bounded range with walls.* Martin (2007): on a rectangular board of white and black
  squares, place $m$ queens on white squares; black squares block the lines of attack. The problem is
  NP-complete (by a reduction from planar 3-SAT) and remains NP-complete when a queen attacks at most
  two squares away in any direction. The differences from Theorem 4: the number of pieces is given by
  the number $m$, not by the condition "one in every row and column"; walls interrupt the attack; the
  range is bounded in all directions, whereas ours is full along the row and the column.
- *Boards with holes.* Finding a largest set of mutually non-attacking queens on a polyomino is
  NP-complete, and counting such sets is \#P-complete (Langlois-Rémillard, Müßig, 2026); for rooks
  the search is polynomial (Alpert, Roldán, 2021). There the pieces do not attack across holes, and
  the hardness comes from the shape of the board.
- *Tomography with a non-adjacency condition.* Reconstructing a zero-one matrix from its row and
  column sums under the condition that the ones are not adjacent, for several kinds of adjacency
  (Costa, Jarray, Picouleau, 2005; Brunetti, Costa, Frosini, Jarray, Picouleau, 2007 — according to
  the abstracts); with the condition "every one has exactly one neighbour" the problem is NP-complete
  (Frosini, Picouleau, Rinaldi, 2008); with window constraints the complexity depends on the kind of
  window (Alpers, Gritzmann, 2017). In these papers the row and column sums are arbitrary and there
  are no blocked squares; the case "all sums equal 1, some squares blocked", to which Problem
  $\mathrm{B}_h$ corresponds, is not singled out in them. We did not read the full texts of the first
  two papers.
- *Matchings with a proximity constraint.* Manurangsi, Segal-Halevi, Suksompong (2023): the vertices
  of one part of a bipartite graph lie on a line, and the matched vertices of this part must be more
  than $s$ apart. For every fixed $s \ge 1$ it is NP-hard to decide whether there is such a matching
  that covers the other part. The constraint there concerns one part; ours concerns the row and the
  column at once.

Theorem 4, like Theorems 2 and 3, is obtained from matching with conflicting pairs of edges; the
reductions in the papers listed above are different.

The qualitative part of Proposition 2 follows from the theorem of Coulson and Perarnau (2017), see
Appendix B.2; it is also a standard application of the local lemma for permutations. We regard only
the explicit constants and the data of the exhaustive search as new. For queens of full range the
completion problem has been studied separately (Glock, Munhá Correia, Sudakov, 2022).

## F.4. The numbers $T(n, h)$

Numbers of placements on the empty board for a rook with an added short move are collected by
Kotesovec (2013) and in the OEIS. The piece of range 2 with two diagonals appeared in the OEIS in
September 2026 as a counting problem (A396796); the entry has no formula, no asymptotics and nothing
about complexity. The generalisation of Hertzsprung's problem by Claesson (2022) concerns adjacent
positions and does not extend to distances greater than one (according to the abstract). We did not
find the observation about the range at which 90% of the effect of the diagonal is reached in the
literature; its explanation by counting pairs (Section 4.3) is elementary.

## F.5. The growth rate of A099152

The numerical estimate $1.59 \cdot n! \cdot 0.6555^n$ on the site Piece of DIY (October 2026) was
obtained as follows: the rate comes from a limit-shape calculation, and the multiplier from a Monte
Carlo count on boards up to $512 \times 512$.

On the preprint of Oakwood (certXiv:2612.00063, 12 December 2026). It claims the theorem
$$a(n) = n! \cdot \exp\bigl(nV + o(n)\bigr),$$
where $V$ is the value of a variational problem and $\rho = e^V = 0.6554531858683474\ldots$ By the
preprint's own account, the arguments, the programs
and the formalisation were produced with the help of AI, and there was no human refereeing. In
Lean 4 the existence of the limit and the bounds $-1/2 \le V \le -0.4085$ are formalised; the decimal
digits of $\rho$ come from a separate program in rational arithmetic. The preprint's page shows the
verification tier TCB-3 instead of the tier TCB-0 declared by the author: the automatic replay of the
formalisation ended with an error. The subexponential factor and the convergence of the ratios of
consecutive terms are left open in the preprint. Of the known terms of the sequence the preprint uses
only $a(4)$. We did not verify the theorem; Section 5.4 shows only that the known terms and the new
terms agree with it.

A literature search does not prove that no such results exist.

# Appendix G. Armies of rooks and bishops

## G.1. Proof of Theorem 5

Let a formula with variables $x_1, \dots, x_v$ and clauses $C_1, \dots, C_m$ be given; every clause
has from one to three literals of different variables. Put $B = 4v$ and $H = G = B(m + 2)$.

**The board.** The side of the board is $N = 3B(m + 2) + 1$. Squares of three kinds are allowed.

- *Variable squares*: $T_i = (2i - 2,\ i - 1)$ and $F_i = (2i - 1,\ i - 1)$, $i = 1, \dots, v$.
- *Clause squares*. Call row $2i - 2$ the row of the literal $\neg x_i$ (it contains $T_i$) and row
  $2i - 1$ the row of the literal $x_i$ (it contains $F_i$). For a clause $C_j$ and each of its
  literals $\ell$ with row $\rho$, the square $Q_{j,\ell} = (\rho,\ \rho + Bj)$ is allowed. All squares
  of the clause $C_j$ lie on the diagonal $c - r = Bj$.
- *Ballast*: for every clause square with column $\kappa$, the three squares $(H + wG,\ \kappa)$,
  $w = 0, 1, 2$.

Let $K$ be the number of clause squares, that is, the number of occurrences of literals. An army of
$v$ rooks and $m + 3K$ bishops is required.

::: {.thm title="Lemma 9" note="properties of the board"}
(a) In column $i - 1$ only the squares $T_i$ and $F_i$ are allowed. The other allowed squares lie in
columns with numbers at least $B$; every such column contains either no allowed squares or four of
them: one clause square and three ballast squares. (b) Clause squares lie in rows with numbers less
than $2v$, the square $Q_{j,\ell}$ in the row of the literal $\ell$; ballast squares lie in rows with
numbers at least $H$. (c) A clause square or a ballast square does not share a diagonal with a
variable square. Two clause or ballast squares share a diagonal only if they are squares of one
clause. Both statements refer to the diagonals of both directions.
:::

::: {.proof}
(a), (b). The column of the square $Q_{j,\ell}$ is $\rho + Bj$, where $0 \le \rho \le 2v - 1$. For
different $j$ these numbers lie in the disjoint intervals $[Bj,\ Bj + 2v - 1]$, and for the same $j$
and different literals they are different because the rows of the literals are different. So every
clause square has a column of its own, with number at least $B > v - 1$. The rest is clear from the
definitions.

(c) A diagonal of one direction is given by the number $c - r$, of the other by the number $r + c$.
For variable squares $c - r$ lies in the interval $[-v, 0]$ and $r + c$ in $[0, 3v - 2]$. For a clause
square $(\rho, \rho + Bj)$ we have $c - r = Bj \ge 4v$ and $r + c = 2\rho + Bj \ge 4v$. For a ballast
square $(H + wG, \kappa)$, where $B \le \kappa \le Bm + 2v - 1$, we have
$c - r \le Bm + 2v - 1 - H < -v$ and $r + c \ge H + B$, which is greater than $Bm + 4v - 2$, the
largest value of $r + c$ over the clause squares. So squares of different kinds share no diagonals.
For two clause squares the equality $2\rho + Bj = 2\rho' + Bj'$ gives $B(j - j') = 2(\rho' - \rho)$; the
right-hand side is at most $4v - 2 < B$ in absolute value, so $j = j'$ and $\rho = \rho'$, while the
equality of the numbers $c - r$ means $j = j'$. For two ballast squares the equality of the numbers
$c - r$ or of the numbers $r + c$ gives $\kappa - \kappa' = \pm(w - w')G$; the left-hand side is less
than $Bm < G$ in absolute value, so $w = w'$ and $\kappa = \kappa'$.
:::

::: {.thm title="Lemma 10" note="counting"}
In every army of $v$ rooks and $m + 3K$ bishops on the allowed squares, all rooks stand on variable
squares, one in each of the columns $0, \dots, v - 1$; the bishops stand on all ballast squares and
one on the squares of every clause.
:::

::: {.proof}
Let $k$ rooks stand not on variable squares. Each of them stands in a column with number at least $B$,
and their columns are different. A column that contains a rook contains no bishops, so the bishops
occupy at most $3K - 3k$ ballast squares (Lemma 9 (a)). At most one bishop stands on the squares of
one clause: they lie on one diagonal. The other $v - k$ rooks stand on variable squares in $v - k$
different columns. A bishop on a variable square can stand only in a column without a rook; there are
$k$ such columns, with $2k$ squares in them. In total there are at most
$(3K - 3k) + m + 2k = m + 3K - k$ bishops. Hence $k = 0$. Then a rook stands in every variable
column, there are no bishops on variable squares, and both remaining bounds hold with equality.
:::

::: {.proof title="Proof of Theorem 5"}
Membership in NP is clear. Suppose there is an army. By Lemma 10, column $i - 1$ contains exactly one
rook, on $T_i$ or on $F_i$; let $x_i$ be true if it stands on $T_i$. The clause $C_j$ has a bishop on
some square $Q_{j,\ell}$, and there is no rook in its row. If $\ell = x_i$, this is the row of the
square $F_i$: the rook stands on $T_i$, and $x_i$ is true. If $\ell = \neg x_i$, this is the row of the
square $T_i$: the rook stands on $F_i$, and $x_i$ is false. In both cases the literal $\ell$ is true,
so the formula is satisfied.

Conversely, let an assignment satisfy the formula. Put a rook on $T_i$ if $x_i$ is true and on $F_i$
otherwise; put bishops on all ballast squares and, for every clause, on the square of one of its true
literals. The rooks stand in different rows and different columns. The bishops share no diagonals
with each other or with the rooks (Lemma 9 (c)). A rook stands in a column with number less than
$v$, where there are no bishops, and in the row of a false literal, while the bishops stand in the
rows of true literals and in the ballast rows. So this is an army of $v$ rooks and $m + 3K$ bishops.

The side of the board $N = 12v(m + 2) + 1$ is polynomial. If the bishop attacks only along the
diagonals $c - r$, the argument does not change: the squares of one clause lie on a common diagonal
of this direction, and Lemma 9 (c) is needed only as a ban on common diagonals.
:::

Three ballast squares per column are enough for the simplest count. The check by a program (Table 17)
shows that with no ballast and with one square the construction is wrong, while with two squares no
false solutions were found.

## G.2. Proof of Proposition 4

::: {.proof}
Let $b \le k$. Enumerate the sets of $b$ allowed squares on which the bishops do not attack each
other; there are at most $n^{2k}$ of them. For each set, remove from $A$ the squares that share a row,
a column or a diagonal with a chosen bishop. Rooks are tied to each other only by rows and columns,
so $r$ rooks fit on the remaining squares if and only if the bipartite graph "rows — columns" of these
squares has a matching of size $r$. If $r \le k$, the sets of rooks are enumerated and the squares
that share lines with them are removed; bishops on the remaining squares form a matching in the graph
"diagonals of one direction — diagonals of the other" (Wahid, 2001), and for semi-bishops it suffices
that the squares lie on $b$ different diagonals. For completion, the squares that share lines with
the pieces already placed are removed first by the same rules; the sets of squares available to rooks
and to bishops then differ, but the argument is the same.
:::

The algorithm is implemented (`lib/army.py`) and compared with the exact solver on 1500 random boards
with at most two pieces of one kind (Table 17).

## G.3. Proof of Proposition 5

::: {.proof}
In an army of $n - 1$ rooks and one bishop the rooks occupy all rows and columns except one row $i$
and one column $j$, and the bishop stands in the square $(i, j)$. Call the other squares of its two
diagonals the *cross*. The armies with the bishop in the square $(i, j)$ are the bijections of the
other rows onto the other columns that avoid the squares of the cross. By inclusion–exclusion their
number is $\sum_k (-1)^k r_k (n - 1 - k)!$, where $r_k$ is the number of ways to choose $k$ squares of
the cross in different rows and different columns. Two squares of the cross on one diagonal stand in
different rows and columns. So do squares of different diagonals at different distances $t \ne t'$
from the bishop: their rows $i \pm t$ and $i \pm t'$ are different, and so are the columns. But two
squares of different diagonals at the same distance from the bishop share a row or a column. Hence
the choice at each distance $t$ is independent: nothing, or one of the $a_t + c_t$ squares, or both
squares of one diagonal. This gives the product of polynomials.

The limit. The share $M(n, 1)/(n \cdot n!)$ is the average over the squares $(i, j)$ of the probability
$P(i, j)$ that a random bijection avoids the cross. Let the cross have $q$ squares; at most $4n$ pairs
of squares of the cross share a row or a column, so
$\binom{q}{k} - 4n\binom{q}{k - 2} \le r_k \le \binom{q}{k}$. Hence for a fixed $k$ the term
$r_k (n - 1 - k)!/(n - 1)!$ differs from $(q/n)^k/k!$ by $O(1/n)$ uniformly over the squares. By the
Bonferroni inequalities the partial sums of the series bound $P(i, j)$ alternately from above and
from below. For a square $(i, j)$ close to $(xn, yn)$ the ratio $q/n$ tends to
$\lambda(x, y) = (1 - |x - y|) + (1 - |x + y - 1|)$, so $P(i, j)$ tends to $e^{-\lambda(x, y)}$, and the
average tends to the integral
$$\int_0^1\!\!\int_0^1 e^{-\lambda(x, y)}\,dx\,dy = 2e^{-2}\int_0^1 s\,e^{s}\,ds = \frac{2}{e^2}$$
(the substitution $u = x - y$, $w = x + y - 1$ maps the square onto the rhombus $|u| + |w| \le 1$).
:::

The formula agrees with the numbers of Table 18 for all $n \le 11$ (`armies/count/one_bishop.py`). The
next values are $M(12, 1) = 1{,}573{,}256{,}664$ and $M(13, 1) = 22{,}139{,}347{,}684$. The share
$M(n, 1)/(n \cdot n!)$ equals $0.27377$ for $n = 11$, $0.27275$ for $n = 20$, $0.27114$ for $n = 100$,
$0.27072$ for $n = 1000$ and $0.270695$ for $n = 2000$; $2/e^2 = 0.270671\ldots$

## G.4. Checks by programs

The construction of Theorem 5 is implemented in `code/army_reduction.py`, the log is
`code/army_verify.log` (Table 17). The exact answer is given by the SAT solver CaDiCaL: variables
"a rook in the square" and "a bishop in the square", bans on attacks, the conditions "at least $r$
rooks" and "at least $b$ bishops". The properties of Lemma 9 were checked on every constructed board
by direct enumeration of pairs of squares.

| what was compared | instances | mismatches |
|:------------------------------------------------------|:----------------------------|:----------------|
| the solver and an independent square-by-square search on random boards from $3 \times 3$ to $5 \times 5$ | 3000 | 0 |
| satisfiability of the formula and existence of an army; the properties of Lemma 9; the army from a satisfying assignment and the assignment from an army | 1500 formulas (810 satisfiable), side of the board up to 529 | 0 |
| the same for bishops of one direction | 1500 formulas (836 satisfiable) | 0 |
| the algorithm of Proposition 4 and the solver, at most two pieces of one kind | 1500 boards | 0 |
| the construction without ballast | 692 unsatisfiable formulas | 495 have an army |
| the construction with one ballast square per column | 697 unsatisfiable formulas | 279 have an army |
| the construction with two ballast squares per column | 656 unsatisfiable formulas | 0 |

: **Table 17.** Checks of the construction of Theorem 5 and of the algorithm of Proposition 4. The formulas are random: up to 4 variables and up to 9 clauses.

## G.5. The numbers of armies on the empty board

**Method and checks.** The program `armies/count/armies.c` enumerates the placements of the rooks and
for each of them counts the bishops on the free squares separately by colour: bishops of different
colours do not attack each other, so their numbers are multiplied. The number of bishops of one
colour is counted by dynamic programming over the diagonals of one direction with a mask of the
occupied diagonals of the other. The armies of all compositions $(r, b)$, split by colour, were
counted for $n \le 11$. Checks: an independent square-by-square search (`brute.c`) gave the same
tables in full for $n \le 8$ (319 numbers for $n = 8$); rooks only give $\binom{n}{r}^2 r!$; bishops
only give OEIS A002465 ($n$ bishops, $n \le 11$), and bishops on white squares only give OEIS A274106;
for even $n$ the splits by colour are symmetric. The numbers of armies of $n$ pieces are given in
Table 18.

| $n$ | number of armies for $b = 0, 1, \dots, n$ |
|:---|:------------------------------------------------------------------------------------------|
| 2 | 2, 0, 4 |
| 3 | 6, 4, 4, 26 |
| 4 | 24, 24, 36, 120, 260 |
| 5 | 120, 168, 340, 872, 2016, 3368 |
| 6 | 720, 1184, 2860, 7672, 19004, 39176, 53744 |
| 7 | 5040, 9668, 27860, 85288, 224280, 491204, 871288, 1022320 |
| 8 | 40320, 88488, 294296, 1001736, 2938536, 7107240, 14086608, 22084888, 22522960 |
| 9 | 362880, 894964, 3362084, 12878872, 41738064, 111545960, 245689728, 443856576, 627386436, 565532992 |
| 10 | 3628800, 9944400, 41552364, 175941088, 629714352, 1860504136, 4548450932, 9218596704, 15307054956, 19700766368, 15915225216 |
| 11 | 39916800, 120208564, 552565644, 2579120124, 10140877080, 32942543572, 88767086712, 199557385344, 374085842044, 574612107460, 679435499072, 496911749920 |

: **Table 18.** The number of armies of $n - b$ rooks and $b$ bishops on the empty $n \times n$ board.

The largest number of bishops with $r$ rooks on the $8 \times 8$ board is 14, 13, 11, 10, 9, 7, 4, 1
and 0 for $r = 0, 1, \dots, 8$; on the $11 \times 11$ board it is 20, 19, 18, 17, 16, 15, 14, 12, 9, 4,
1 and 0. Hence the largest product $r \cdot b$ on the $8 \times 8$ board is $4 \cdot 9 = 36$. An example
of an army of four rooks and nine bishops: rooks in the squares $(0, 1)$, $(1, 4)$, $(2, 3)$, $(5, 6)$,
bishops in the squares $(3, 0)$, $(3, 5)$, $(3, 7)$, $(4, 0)$, $(6, 0)$, $(7, 0)$, $(7, 2)$, $(7, 5)$,
$(7, 7)$.

The running time on two cores is $0.15$ s, 2 s, 30 s and 524 s for $n = 8$, 9, 10 and 11 — a growth by
a factor of 13–18 per square of the side. For $n = 11$ the program makes $2 \cdot 10^5$ steps for
bishops only, $8 \cdot 10^{10}$ steps for the compositions with six rooks and $2 \cdot 10^8$ steps for
the compositions with ten rooks.

**Semi-bishops.** Semi-bishops are tied only by the diagonals of one direction, so for given rooks the
number of their placements is a product over the diagonals (`armies/count/semi.c`). Checks: a
square-by-square search for $n \le 6$; at the edge $b = n$, OEIS A187235 for $n \le 10$. The numbers
are given in Table 19.

| $n$ | number of armies for $b = 0, 1, \dots, n$ |
|:---|:------------------------------------------------------------------------------------------|
| 2 | 2, 2, 5 |
| 3 | 6, 11, 25, 51 |
| 4 | 24, 54, 166, 468, 769 |
| 5 | 120, 337, 1304, 4548, 11289, 15345 |
| 6 | 720, 2398, 11208, 48002, 153152, 329846, 381065 |
| 7 | 5040, 19455, 106443, 543654, 2116604, 5973203, 11290745, 11323991 |
| 8 | 40320, 176942, 1109298, 6578274, 30342089, 104953084, 263285994, 442521264, 391861841 |
| 9 | 362880, 1784261, 12611326, 85213809, 454376197, 1858458235, 5737588010, 12921821764, 19531642737, 15476988033 |
| 10 | 3628800, 19760358, 155427522, 1178704570, 7135742492, 33673398684, 122945143370, 341969617752, 698148967718, 958378059418, 687029386845 |

: **Table 19.** The number of armies of $n - b$ rooks and $b$ semi-bishops on the empty $n \times n$ board.

**Bishops of bounded range.** The numbers of Table 20 were obtained by a square-by-square search
(`armies/count/brute_range.c`); at full range they agree with Tables 18 and 19, and they do not
increase as the range grows.

| | $h$ | number of armies for $b = 0, 1, \dots, 8$ |
|:----------------|:---|:----------------------------------------------------------------------------|
| bishops | 1 | 40320, 190080, 1347408, 9261336, 50121686, 202545176, 581848986, 1081459256, 1015335608 |
| bishops | 2 | 40320, 140832, 754782, 4098432, 18375662, 64820228, 173187798, 322354724, 324093741 |
| bishops | 3 | 40320, 115984, 506870, 2340688, 9181556, 29360000, 73926576, 135329248, 139723080 |
| bishops | 4 | 40320, 101864, 392274, 1566348, 5443380, 15882604, 37902272, 68612520, 73144884 |
| bishops | 5 | 40320, 93504, 328650, 1191376, 3757176, 9958892, 21965412, 38112552, 40651364 |
| bishops | 6 | 40320, 89548, 301938, 1042776, 3108900, 7679256, 15645192, 25344040, 26492280 |
| bishops | 7 | 40320, 88488, 294296, 1001736, 2938536, 7107240, 14086608, 22084888, 22522960 |
| semi-bishops | 1 | 40320, 256320, 2239320, 18086216, 109821899, 476265030, 1399012718, 2510829280, 2096106904 |
| semi-bishops | 2 | 40320, 219168, 1668990, 11978764, 66144174, 267713356, 755576673, 1345567832, 1154529454 |
| semi-bishops | 3 | 40320, 197828, 1372700, 9029910, 46151387, 175735578, 477090760, 840250372, 736713771 |
| semi-bishops | 4 | 40320, 185860, 1218746, 7570224, 36616513, 132755528, 347489282, 602199328, 534866599 |
| semi-bishops | 5 | 40320, 179856, 1144971, 6898032, 32336096, 113711628, 289851387, 493733704, 439134609 |
| semi-bishops | 6 | 40320, 177472, 1115919, 6637140, 30704477, 106531426, 268065107, 451887164, 400824205 |
| semi-bishops | 7 | 40320, 176942, 1109298, 6578274, 30342089, 104953084, 263285994, 442521264, 391861841 |

: **Table 20.** The $8 \times 8$ board: the number of armies of $8 - b$ rooks and $b$ bishops of range $h$ (bishops attack along both diagonal directions, semi-bishops along one).

## G.6. Random boards

**Method.** A square is open independently with probability $p$; the boards for the same $n$, $p$ and
index are the same for all compositions. For every pair $(n, b)$: a coarse pass over $p$ with step
$0.02$ (30 boards per point), then a fine pass — at least nine values of $p$ with step $0.005$ around
the place where half of the boards are solvable (100 boards per point). The threshold $p^*$ is the
point where the share of solvable boards passes 50%. The shares of invisible boards and the numbers of
conflicts are computed over the points of the fine grid within $0.01$ of the threshold (400–500
boards). The counting check is a linear program with the conditions: for every row, every column and
every square on them, the sum of the rooks on the line plus the bishop in the square is at most 1; for
every diagonal and every square on it, the sum of the bishops on the diagonal plus the rook in the
square is at most 1. It is at least as strong as the separate check. The program is
`armies/random/run.py`; the predictions committed before the runs are in `armies/PREDICTIONS2.md`.

After the first runs the order of the computation was changed. On boards where the rooks lack a
matching, CaDiCaL spent millions of conflicts (the known difficulty of resolution on matching
problems), so the solver is called only if both checks pass the board; the answers do not depend on
this. Six boards exhausted the limit of a million conflicts, and CP-SAT gave the answer for them. The
results for all sizes are in Table 21, the comparison of bishops and semi-bishops for $n = 24$ in
Table 22.

| bishops $b$ | $n = 12$: $p^*$ | inv., % | $n = 16$: $p^*$ | inv., % | $n = 20$: $p^*$ | inv., % | $n = 24$: $p^*$ | inv., % |
|:------|------:|------:|------:|------:|------:|------:|------:|------:|
| $0$ | 0.270 | 0.0 | 0.222 | 0.0 | 0.185 | 0.0 | 0.165 | 0.0 |
| $1$ | 0.270 | 0.0 | 0.222 | 0.0 | 0.185 | 0.0 | 0.165 | 0.0 |
| $2$ | 0.222 | 26.1 | 0.178 | 22.6 | 0.154 | 23.4 | 0.138 | 21.8 |
| $n/4$ | 0.195 | 25.2 | 0.153 | 19.8 | 0.122 | 31.6 | 0.102 | 31.9 |
| $n/2$ | 0.160 | 23.1 | 0.118 | 23.6 | 0.098 | 28.6 | 0.080 | 20.2 |
| $3n/4$ | 0.140 | 5.4 | 0.113 | 5.9 | 0.091 | 11.2 | 0.076 | 9.2 |
| $n - 2$ | 0.140 | 2.2 | 0.114 | 1.8 | 0.095 | 0.8 | 0.082 | 0.0 |
| $n - 1$ | 0.153 | 0.5 | 0.121 | 0.5 | 0.103 | 0.0 | 0.084 | 0.0 |
| $n$ | 0.152 | 0.0 | 0.121 | 0.0 | 0.103 | 0.0 | 0.084 | 0.0 |

: **Table 21.** Armies of $n - b$ rooks and $b$ bishops on random boards: the threshold $p^*$ and the share of invisible boards among the unsolvable ones near the threshold ("inv.").

| bishops $b$ | bishops: threshold | invisible, % | median conflicts | semi-bishops: threshold | invisible, % | median conflicts |
|:-------|------------:|-----------:|------------:|------------:|-----------:|------------:|
| 0 | 0.165 | 0.0 | 320 | 0.165 | 0.0 | 320 |
| 1 | 0.165 | 0.0 | 399.5 | 0.165 | 0.0 | 380.5 |
| 2 | 0.138 | 21.8 | 717.5 | 0.137 | 19.0 | 514 |
| 6 | 0.102 | 31.9 | 3198 | 0.096 | 13.6 | 975 |
| 12 | 0.080 | 20.2 | 6574 | 0.071 | 2.5 | 617 |
| 18 | 0.076 | 9.2 | 1438 | 0.060 | 0.4 | 169 |
| 22 | 0.082 | 0.0 | 137 | 0.060 | 0.6 | 44 |
| 23 | 0.084 | 0.0 | 97.5 | 0.063 | 0.0 | 0 |
| 24 | 0.084 | 0.0 | 65 | 0.063 | 0.0 | 0 |

: **Table 22.** Random $24 \times 24$ boards, bishops and semi-bishops: the threshold, the share of invisible boards among the unsolvable ones and the median number of conflicts of CaDiCaL on the boards that passed both checks.

**Another solver.** After the main experiment the same boards near the threshold (the half-and-half
composition, those that passed both checks) were solved by CP-SAT with a linear relaxation. The
answers agree on all 1025 boards. The median number of conflicts of CP-SAT is 10, 17.5, 29 and 44 for
$n = 12$, 16, 20 and 24 (for CaDiCaL: 233, 743, 2651 and 6574), and on invisible boards 13, 22, 41 and
58 (for CaDiCaL: from 869 to $42{,}335$); the longest time per board is less than a second
(`armies/random/cpsat_compare.txt`). This measurement was made without a prediction.

**Larger boards.** For the edges and the half-and-half composition the sizes $n = 28$ and 32 were
computed in addition, with 40 boards per point of the fine grid (`armies/random/summary_big.csv`). For
the half-and-half composition the threshold is $0.069$ and $0.062$, the share of invisible boards 20%
and 25% (17 of 84 and 19 of 77 unsolvable boards), the median number of conflicts of CaDiCaL
$25{,}687$ and $36{,}393$, and of CP-SAT 65 and 79; the answers of the two solvers agreed on all 195
boards. Six more boards (one for $n = 28$ and five for $n = 32$) exhausted the conflict limit of
CaDiCaL, and CP-SAT gave the answer for them. The plan named the sizes 32 and 40; the size 40 was
not computed.

**Predictions.** Confirmed: the position of the threshold for rooks ($0.165$ for $n = 24$; expected
between $0.16$ and $0.18$); one bishop does not make the problem easier; the threshold for bishops
only is at most $0.6$ of the threshold for rooks (the ratio is between $0.51$ and $0.56$); the share
of invisible boards for the half-and-half composition is positive; the largest median number of
conflicts for $n = 24$ belongs to an inner composition; all three predictions about semi-bishops
(lower thresholds, fewer invisible boards, fewer conflicts than for bishops); the ratio of the numbers
of placements of eight semi-bishops and eight bishops on the $8 \times 8$ board ($17.4$; expected
between 5 and 50); the limit of the share for one bishop. Failed: with one bishop and $n = 24$ at
least 50% of invisible boards were expected, and there are none — counting rejects all unsolvable
boards; the median number of conflicts was expected to be below 1000 for all compositions, and for
the half-and-half composition it is 2651 for $n = 20$ and 6574 for $n = 24$. The predictions about the
counts on the empty board and their outcome are in `armies/PREDICTIONS1.md` and `armies/RESULTS.md`.

## G.7. Literature on armies

The search was made on 19 December 2026 (the OEIS by keywords, arXiv, journals of recreational
mathematics).

- Jelliss (2005): place pieces of two or more kinds so that none guards another and make the product
  of the numbers of pieces of each kind as large as possible. For rooks and bishops on the
  $8 \times 8$ board the result $5 \times 7 = 35$ (S. Ylikarjula) is given; the results are called the
  best ones obtained, not proved maxima. Checked against the page of the journal.
- The problem of Nagy (IBM Ponder This, August 2003): the pieces have values (queen and rook 1/8,
  bishop 1/14, knight 1/32, king 1/16), and the largest total is required. From the page of the
  problem.
- Chatham (2024): armies of pieces of different kinds that occupy more than half of the squares of an
  $m \times n$ board. From the abstract.
- "Peaceable armies" of queens (OEIS A250000): two colours, pieces of one colour may attack each
  other. From the OEIS entry.
- Counts for pieces of one kind: the number of placements of $k$ bishops (OEIS A378590; on white
  squares A274106; $n$ bishops A002465), of $n$ semi-bishops (A187235). Santos (2025) splits the board
  into white and black squares and reduces the bishops of each colour to rooks on a separate board —
  the same split by colour as ours. The book of Kotesovec (2013), by the author's description, is
  devoted to placements of pieces of one kind; we could not open the book itself. In the theory of
  Chaiken, Hanusa and Zaslavsky (2014), the number of placements of $q$ identical pieces for a fixed
  $q$ is a quasipolynomial in $n$; pieces with different moves are named as a direction for the
  future (Section 7.4 of the preprint).

In the literature we found, mixed armies occur only as problems about the largest number of pieces.
The search of the OEIS by the terms of the sequences $M(n, 1)$, $M(n, 2)$ and of the number of all
armies has not been made: automated search by terms is closed on the site. A search does not prove
that no such results exist.
