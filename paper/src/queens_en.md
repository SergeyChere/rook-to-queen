---
title: "Queens between P and NP-completeness: where the hardness appears"
subtitle: "New terms of the sequence A099152"
author: "Sergii Cherepanov"
affiliation: "Independent Researcher, Canada"
email: "che.sergii@gmail.com"
version: "Preprint, version 3.3 · 20 December 2026"
shorttitle: "Queens between P and NP-completeness"
lang: en
abstract-title: "Abstract"
keywords-title: "Keywords"
toc-title: "Contents"
keywords: "n-queens problem, NP-completeness, #P-completeness, semi-queens, rooks with a diagonal of bounded range, permutations with distinct differences, rooks and bishops on one board, exact enumeration, OEIS A099152, OEIS A396796"
abstract: |
  A queen is a rook that also attacks along the diagonals of two directions. For rooks, the problems
  with additional input — blocked squares, or completion of a partial placement — are solvable in
  polynomial time, whereas for queens they are NP-complete (Gent, Jefferson, Nightingale, 2017). We ask
  where between the rook and the queen the hardness appears. The main conclusion: the worst case and
  typical boards diverge. In the worst case NP-completeness appears at the first step away from the
  rook: the blocked-squares problem is NP-complete already for a rook that attacks one neighbouring
  square along a diagonal of one direction, while completion is NP-complete for the whole diagonal of one
  direction and polynomial for every fixed range. On random boards, by contrast, one diagonal stays easy
  for solvers at every range, and hardness becomes noticeable only near the queen. Joining the rook and
  the bishop in one piece is not needed for hardness: if rooks and bishops are put on one board as
  separate pieces, the blocked-squares problem is NP-complete too, although for rooks alone and for
  bishops alone it is solved by a matching. Along the way we find two new terms of the OEIS sequence
  A099152, $a(23)$ and $a(24)$, and exact numbers of placements for pieces of bounded range and for
  armies of rooks and bishops. The proofs were checked by programs on small instances but have not been
  independently refereed; the checks and the details are moved to the Supplement. Nothing is claimed
  about P versus NP.
---

# 1. Introduction

## 1.1. The question

A rook attacks along its row and column; a queen also attacks along the diagonals of two directions.
In between are rooks that also attack $h$ squares along a diagonal, in one direction or in two
(Fig. 1). A *semi-queen* is a rook that attacks along the whole diagonal of one direction.

![**Fig. 1.** From the rook to the queen. In the top row the piece attacks along the diagonal of one direction, in the bottom row along both; $h$ is the range along the diagonal. On the left the rook ($h = 0$), on the right the whole diagonal: the semi-queen and the queen.](figures/fig1-pieces-en.pdf){width=100%}

Placing $n$ mutually non-attacking pieces on the empty $n \times n$ board is easy: for rooks any
permutation will do, and for queens with $n \ge 4$ there are explicit constructions (Pauls, 1874;
Hoffman, Loessi, Moore, 1969; Bernhardsson, 1991). The problem can become hard only when it has
additional input. We consider two kinds of input: *blocked squares* (pieces may stand only on allowed
squares) and *completion* (some pieces are already placed, and the rest must be added). For rooks both
problems reduce to finding a matching and are solvable in polynomial time; for queens both are
NP-complete (Gent, Jefferson, Nightingale, 2017). Hence the question of this work: **where between the
rook and the queen does NP-completeness appear?**

One can go from the rook to the queen in two ways: by adding diagonal directions (rook, semi-queen,
queen) and by lengthening the diagonal ($h = 0, 1, \dots, n - 1$). There is also a third way: to keep
the rook and the bishop as separate pieces on one board (Section 7).

## 1.2. The answer

| piece | blocked squares | completion |
|:-------------------------------------------------|:--------------------------|:--------------------------|
| rook ($h = 0$) | P | P |
| rook with a diagonal of range $h$; $h \ge 1$ fixed, one or two directions | **NP-complete (Theorem 4)** | **P (Proposition 2)** |
| semi-queen: the whole diagonal of one direction | **NP-complete (Theorem 2)** | **NP-complete (Theorem 3)** |
| queen | NP-complete (Gent et al., 2017) | NP-complete (Gent et al., 2017) |
| rooks and bishops on one board (an army, Section 7) | **NP-complete (Theorem 5)** | open |

: **Table 1.** Complexity of the two problems for pieces from the rook to the queen. The results of this work are in bold.

**Main conclusion: the worst case and typical boards diverge.** In the worst case NP-completeness
appears at the first step away from the rook. For the blocked-squares problem it suffices that the
piece attacks one neighbouring square along a diagonal of one direction (Theorem 4): neither the second
direction nor a long diagonal is needed. Completion is hard for the whole diagonal of one direction
(Theorem 3) but solvable in polynomial time for every fixed range (Proposition 2), so for completion
the hardness appears somewhere between these ranges. On random boards it is the other way round: one
diagonal stays easy for solvers at every range, and hardness builds up only with the second diagonal,
when the range becomes comparable with the side of the board (Section 4). Joining the rook and the
bishop in one piece is not needed for hardness: an army of rooks and bishops on a board with blocked
squares is also an NP-complete problem (Theorem 5), although rooks alone and bishops alone are placed
by a matching.

Along the way we obtain exact numbers:

- two new terms of OEIS A099152, the number of placements of $n$ semi-queens (Section 6):
  $$a(23) = 2{,}452{,}698{,}322{,}587{,}379{,}741, \qquad a(24) = 38{,}599{,}821{,}607{,}389{,}728{,}249;$$
- the numbers of placements $T(n, h)$ of pieces of range $h$ (Section 5). For a fixed $h$ their share
  among the placements of rooks tends to $e^{-h}$ for one diagonal and to $e^{-2h}$ for two (a special
  case of a general rule of Kotesovec, 2013), and 90% of the effect of the whole diagonal is reached at
  a range between $0.54$ and $0.70$ of the side of the board;
- the numbers of armies of rooks and bishops of all compositions for $n \le 11$ (Section 7).

## 1.3. What is new and how reliable it is

We distinguish four kinds of statements. *Proved*: the proof is given in Appendices A–D, and every
step of the constructions was checked by a program on small instances. *From the literature*: the
source is given; sources read only as abstracts or through secondary sources are marked in the
reference list. *Computed*: exact numbers with the list of checks. *Measured*: experiments on random
boards.

**Our contribution:** Theorems 2–5, the explicit constants in Proposition 2, the new terms of
A099152, the numbers $T(n, h)$ (except the rows known from the OEIS and from Kotesovec, 2013), the
numbers of armies, the measurements on random boards and the 90% observation.

**What was known.** For the semi-queen on a *sub-board* NP-completeness is known from discrete
tomography (Brunetti, Del Lungo, Gritzmann, de Vries, 2008); Theorems 2 and 3 are the whole-board
statements, which we did not find in the literature. The qualitative part of Proposition 2 follows
from a theorem of Coulson and Perarnau (2017), and Propositions 3 and 5 are obtained by standard
arguments, where Proposition 3 is a special case of a general rule of Kotesovec (2013); we do not
claim their novelty.

**Caveats.** The values of $a(23)$ and $a(24)$ were confirmed by a second, separately written program
of the same method, but not by a different method. Section 7 was added last: its
numbers have not yet been recomputed by another AI system or by the author. A literature search does
not prove that no results exist, and the proofs have not been independently refereed.

## 1.4. How the paper is organised

Section 2 introduces the pieces and the problems. Section 3 answers the question of the paper for the
worst case, and Section 4 for random boards. Sections 5 and 6 give exact numbers of placements on the
empty board: for pieces of bounded range and for semi-queens. Section 7 is devoted to the third way,
rooks and bishops on one board. The conclusion is in Section 8 and the open questions are in Section 9;
Section 10 describes the code, the data and the author's contribution. The proofs are collected in
Appendices A–D.

The checks by programs, the details of the counting and of the measurements, the full tables and the
literature review are moved to the *Supplement*, a separate file in the archive of the paper (cited
as "Supplement, S3"). The programs and the data are in the same archive (Section 10.2).

# 2. Problems and notation

The $n \times n$ board consists of the squares $(r, c)$ with $0 \le r, c < n$. The *diagonal* of a
square is the number $c - r$; the diagonals of the second direction are given by the number $r + c$.

**Pieces.** Let $h \ge 0$. A *rook with a diagonal of range $h$* attacks along its row and its column,
and along the diagonal $c - r$ the squares $(r \pm t, c \pm t)$ with $1 \le t \le h$. A *two-sided*
piece also attacks the squares $(r \pm t, c \mp t)$. For $h = 0$ it is a rook. For $h \ge n - 1$ the
one-sided piece is a semi-queen and the two-sided piece is a queen.

A set of pieces is *admissible* if no two of them attack each other. A *placement* is an admissible
set of $n$ pieces; it is a permutation $\sigma$, with the pieces on the squares $(i, \sigma(i))$.
Placements of semi-queens are the permutations with pairwise distinct $\sigma(i) - i$. They are also
known under other names: permutation matrices with a binary diagonal X-ray (Bebeacua, Mansour,
Postnikov, Severini, 2005), transversals of the matrix $i + j$ (Cavenagh, Wanless, 2010), semi-queens
(Eberhard, Manners, Mrazović, 2019; Bowtell, Keevash, 2021).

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
is fixed and is not part of the input. Problem E is an intermediate step and the analogue of Problem 4
of Gent and co-authors with one diagonal direction. We take the input size to be at least $n$, as Gent
and co-authors do (2017, p. 820); then all the problems are in NP. The problem on the empty board
cannot be NP-hard unless $\mathrm{P} = \mathrm{NP}$: its input is one number, and the answer is known
in advance.

# 3. The worst case: where NP-completeness appears

## 3.1. Rooks and bishops

::: {.thm title="Theorem 1" note="classical"}
For rooks, Problems B, C and E are solvable in polynomial time.
:::

The rows form one part of a bipartite graph, the columns the other, and an allowed square is an edge.
A placement of rooks is a perfect matching; the Hopcroft–Karp algorithm finds it (Hopcroft, Karp,
1973). Counting the placements is computing the permanent of a zero-one matrix, which is \#P-complete
(Valiant, 1979). On its own a bishop is as simple: mutually non-attacking bishops form a matching in a
bipartite graph whose parts are the diagonals of the two directions (Wahid, 2001), so both blocked
squares and completion for bishops are decided by the same algorithm. A rook has two directions of
lines, and so does a bishop; a semi-queen has three, and the problems for it are NP-complete
(Theorems 2 and 3). The same boundary, "two line directions — P, three — NP-complete", is known in
discrete tomography (Section 3.2).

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

Theorem 2 follows from Theorem 3 (completion is a special case of the blocked-squares problem), but it
has a shorter proof.

**Idea of the proof.** The source problem is *matching with conflict pairs* (Problem CPM): given a
bipartite graph and a set of pairs of its edges, is there a perfect matching that contains at most one
edge of each pair? It is NP-complete (Itai, Rodeh, 1977; Itai, Rodeh, Tanimoto, 1978). The vertices of
one part become rows, those of the other part columns, and the edges allowed squares. The rows and
columns are numbered so that exactly the squares of conflict pairs fall on one diagonal; for this the
row numbers are taken from a *Sidon set*, all of whose pairwise differences are distinct. The rest of
the board is filled with squares that occupy their rows and columns and do not interfere with anything;
in the completion problem pieces are placed there in advance. The full proof is in Appendix A. The
reduction is polynomial but not economical: for the formula $(x) \wedge (\neg x)$ the board of
Theorem 2 has side 2588.

**What is known.** Problem E with the number of allowed diagonals equal to $|R|$ is the consistency
of binary tomographic data for three directions, NP-complete by Brunetti, Del Lungo, Gritzmann and
de Vries (2008, Theorem 1); it is also numerical three-dimensional matching with pairwise distinct
numbers (Hulett, Will, Woeginger, 2008). The boundary "two directions — P, three — NP-complete" has
been known since 1999 (Gardner, Gritzmann, Prangenberg, 1999). For the whole board one needs in
addition the filling of the rest of the board and pieces that exclude what is not needed; for queens
the same device is used by Gent and co-authors (2017). The published proofs go from three-dimensional
binary tables and problems of the 3-PARTITION type, ours through Problem CPM and a Sidon set. The
hardness of counting for Problem E also follows from the reductions of the MIT Hardness Group (2024,
Theorem 3.3); \#P-completeness in Corollary 1 is understood with respect to Turing reductions, as in
Valiant (1979).

## 3.3. A diagonal of bounded range

::: {.thm title="Theorem 4"}
For every fixed $h \ge 1$, Problem $\mathrm{B}_h$ is NP-complete — for one diagonal direction and for
two. Counting the solutions is \#P-complete for every $h \ge 0$.
:::

::: {.thm title="Proposition 2"}
Let $h \ge 1$ and let an admissible set $P$ leave $m$ rows free. If $m \ge 64h + 1$ (for two
directions, $m \ge 128h + 1$), then $P$ can be completed to a placement. Hence for fixed $h$
Problem $\mathrm{C}_h$ is solvable in polynomial time.
:::

**Idea of the proof of Theorem 4**: the same reduction from Problem CPM, arranged more simply. The two
edges of a conflict pair are put on neighbouring squares of one diagonal, and the other rows and columns
of the graph are spread apart by more than $h$; the rest of the board is filled with "forced" squares.
For the formula $(x) \wedge (\neg x)$ with $h = 1$ this gives a $28 \times 28$ board with 32 allowed
squares.

**Idea of the proof of Proposition 2.** A piece of range $h$ covers at most $2h$ squares of another
row along the diagonal ($4h$ for two directions), so pieces placed in advance cannot block almost the
whole row, as in the proof of Theorem 3. If many rows are free, a random completion contains no attack
with positive probability — this is shown by the Lovász local lemma for random permutations (Erdős,
Spencer, 1991). If few are free, the completion can be found by exhaustive search. Qualitatively the
same follows from the theorem on conflict-free matchings (Coulson, Perarnau, 2017); our contribution is
the explicit bounds $64h + 1$ and $128h + 1$. They are not optimal: for $h = 1$ and one direction, on
boards up to $11 \times 11$ every admissible partial placement with four or more free rows can be
completed (Supplement, S2). The proofs are in Appendix B.

## 3.4. Neighbouring results and what the theorems do not give

For queens both problems are NP-complete and \#P-complete (Gent, Jefferson, Nightingale, 2017,
Theorem 37 and Corollary 38). Their reduction uses both diagonal directions; whether the second
is needed is not asked. The results closest to Theorem 4 are the puzzle "Parks", also
known as Star Battle (Minevich, Cunningham, Karan, Gyllinsky, 2024), range-limited queens on a board
with walls (Martin, 2007) and queens on polyominoes (Langlois-Rémillard, Müßig, 2026). There the
hardness comes from coloured regions, walls or the shape of the board; the case "one piece in each row
and column, some squares blocked, a short diagonal" is not singled out (Supplement, S7).

If Problem E is taken on the whole board with exactly $n$ allowed diagonals, one gets the known open
problem of binary X-rays of permutations (Brunetti et al., 2008; Nordh, 2017). By the conjecture of
Bebeacua, Mansour, Postnikov and Severini (2005), checked by computer for $n \le 20$ as a special
case of a conjecture on perfect Skolem sets (Nordh, 2008) and not yet proved (Li, Liu, Yao, 2026), it is solvable by dynamic programming, so
NP-completeness should not be expected there. On the toroidal board with one obligatory diagonal there
is no placement at all for even $n$, and the cheap checks of Section 4.1 do not always see this
(Proposition 1, Appendix C); we found no complexity results for the problem on the torus. Finally, the theorems are
about the worst case; random instances may be easy (Section 4).

# 4. Random boards: where hardness appears in practice

## 4.1. How we measured

The theorems of Section 3 are about the worst case. To see the hardness in practice, we took random
instances at the *threshold*, the share of allowed squares at which about half of the instances have a
solution. For each instance the exact answer was found (the SAT solver CaDiCaL; if its limit was
exhausted, exhaustive search and then CP-SAT), and three cheap checks that can prove that there is no
solution were run: the *local* check (a line with no allowed square or with one), *counting* (a linear
program in which pieces may be placed "in fractions") and the *check modulo 2*. An instance is
*invisible* if it has no solution and all three checks let it pass. The share of invisible instances
among the unsolvable ones and the number of steps of backtracking show how hard the instances are in
practice. Predictions were recorded before the runs; the method, the failed predictions and all data
are in the Supplement (S5).

## 4.2. From the rook to the queen: directions

First we vary the number of diagonal directions: rooks, one diagonal, both (queens), and pieces in
between that respect only a share $q$ of the diagonals of the second direction. Besides blocked
squares, we tested excluded diagonals on the whole board and the toroidal board (Table 2).

| piece | input | worst case | invisible among unsolvable | median backtracking steps |
|:----------------|:----------------|:--------------------------|:----------------------|:----------------------|
| rooks | blocked squares | P | 0% | at most 35 |
| one diagonal | blocked squares | NP-complete (Theorem 2) | 3–10% | does not grow up to $n = 40$ |
| part of the second diagonal (share $q$) | blocked squares | NP-complete | for $n = 20$: from 3% ($q = 0$) to 87% ($q = 1$) | grows with $q$ |
| queens | blocked squares | NP-complete (Gent et al.) | 90–93% for $n$ from 40 to 56 | $49{,}501$ for $n = 40$; $1{,}077{,}866$ for $n = 56$ |
| one diagonal | excluded diagonals, whole board | open (Section 3.4) | 26–31% | $43{,}607$ for $n = 16$ |
| queens | excluded diagonals, whole board | not known for the whole board | 61–78% | 6010 for $n = 16$; $193{,}943$ for $n = 20$ |
| torus, one diagonal | blocked squares | open | 6–34% | from 11 to 85 |
| torus, queens | blocked squares | open (Brunner et al., 2025) | 65–100% | up to $13{,}749$ |

: **Table 2.** Random instances at the threshold: from the rook to the queen by diagonal directions.

1. **The worst case and random instances diverge.** With one diagonal the problem is NP-complete, but
   almost all unsolvable random instances are caught by the cheap checks, and backtracking does not
   grow up to $n = 40$. The share of invisible instances grows with the share $q$ of the diagonals of
   the second direction that are taken into account: for $n = 20$ it is 3, 13, 43, 46 and 87% for
   $q = 0$, $0.25$, $0.5$, $0.75$ and 1.
2. **With excluded diagonals one diagonal is hard for backtracking.** For $n = 16$ the median is
   $43{,}607$ steps, more than for queens. This does not show that the problem itself is hard: the
   criterion from the conjecture on binary X-rays (Section 3.4) answered all 2400 instances correctly.
3. **Queens at the threshold are almost invisible to the cheap checks.** Backtracking grows on average
   by a factor of $2.3$ per four squares of the side ($n$ from 24 to 56), roughly as $1.23^n$; this
   agrees with the bounds $2^{\Omega(n)}$ under ETH and $O^*(8^n)$ (Brunner et al., 2025).

## 4.3. From the rook to the queen: range

Now the range is varied: the piece attacks $h$ squares along the diagonal, one diagonal or two;
$n = 12$, 16, 20 and 24, $142{,}800$ instances in total. The data for $n = 24$ are in Table 3.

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
| 23 (whole) | 0.195 | 7 | 0.271 | 89 | 961 |

: **Table 3.** Random $24 \times 24$ boards: the threshold, the share of invisible instances among the unsolvable ones and the work of backtracking depending on the range $h$. A median below $n$ means that more than half of the instances are unsolvable and backtracking sees it at once.

1. **One square of the diagonal is invisible on random boards.** For $h = 1$ the threshold moves by at
   most $0.02$, and of 4466 unsolvable instances the three checks together let six pass, although in
   the worst case the problem is already NP-complete (Theorem 4).
2. **One diagonal stays easy at every range:** at most 14% of the instances are invisible, and
   backtracking does not grow.
3. **With two diagonals hardness builds up gradually.** The share of invisible instances passes 10% at
   $h = 3$ on $12 \times 12$ and $16 \times 16$ boards and at $h = 5$ on $20 \times 20$ and
   $24 \times 24$ boards, while backtracking grows only at full range: 961 steps against 24 for rooks
   for $n = 24$. What matters is the range relative to the side of the board, not the number of
   squares; the same scale is seen in the number of placements on the empty board (Section 5).

# 5. The number of placements on the empty board

How many placements remain on the empty board as the diagonal gets longer? There is no additional
input here, but the scale is the same as in the measurements of Section 4.3: what matters is the range
relative to the side of the board (an observation, not a proved connection).

Let $T(n, h)$ be the number of placements of $n$ pieces of range $h$ on the empty $n \times n$ board;
for one and for two diagonals these are different numbers. For $h = 0$ it is $n!$, for $h \ge n - 1$
the number of placements of semi-queens (OEIS A099152) or of queens (A000170). The values for $n = 14$
are given in Table 4; the numbers for all $n \le 14$, and for $h = 2$, 3 and 4 up to $n = 23$, 19 and
17, are in the Supplement (S3).

**What is known.** The rows $T(n, h)$ for $h = 1$ and for full range are in the OEIS, and the row $h = 2$ for two
diagonals is A396796; our numbers agreed with it for all $n \le 23$. Kotesovec (2013, p.\ 647) gives
the row $h = 2$ for one diagonal up to $n = 16$; all 16 numbers agree with ours, so only its terms for
$n$ from 17 to 23 are new. The rows $h = 3$ and 4 were found neither in the OEIS (search of
18 December 2026) nor in the book of Kotesovec (Supplement, S3).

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

: **Table 4.** The number of placements $T(14, h)$ on the empty $14 \times 14$ board.

![**Fig. 2.** Share of the effect of the diagonal reached by range $h$: the quantity $\ln(n!/T(n, h))$ as a percentage of its value at full range. The horizontal dashed line is 90%. The black dashed curve is the share of pairs of squares of the diagonal at distance at most $h$ for $n = 14$.](figures/fig2-share-en.pdf){width=100%}

The first square of the diagonal takes away the most: for $n = 14$ it reduces the number of
placements by a factor of $2.54$ for one diagonal and $7.48$ for two. The whole diagonal reduces it by
a factor of $237$ for one diagonal and of $238$ thousand for two.

::: {.thm title="Proposition 3"}
For a fixed $h \ge 0$ and $n \to \infty$ the ratio $T(n, h)/n!$ tends to $e^{-h}$ for one direction
of the diagonal and to $e^{-2h}$ for two.
:::

In a random placement of rooks the number of pairs of pieces attacking each other along a diagonal at
distance at most $h$ is in the limit Poisson with mean $h$ ($2h$ for two directions); the proof is
standard (Appendix C). Proposition 3 is a special case of a general rule given by Kotesovec (2013,
Section 12.1): if leapers that together attack $m$ squares are added to the rook, the share of
placements among the $n!$ tends to $e^{-m/2}$. The book derives the rule from the Poisson
approximation and checks it by the Monte Carlo method; here $m = 2h$ for one diagonal and $m = 4h$ for
two.

For $h = 1$ the statement is classical: for one diagonal $T(n, 1) = D(n) + D(n - 1)$, where $D(n)$
is the number of derangements, and for two it is
Hertzsprung's problem (OEIS A002464; Kaplansky, 1944). The convergence is slow: for $h = 4$ and
$n = 17$ the ratio $T(n, h)/n!$ exceeds the limit by a factor of $1.81$ for one diagonal and $2.72$
for two.

**Half of the diagonal is almost the whole.** Call the quantity $\ln(n!/T(n, h))$ the *effect of the
diagonal*. For $n$ from 9 to 14, ninety per cent of the effect of the full diagonal is reached at a
range between $0.54n$ and $0.70n$ (Fig. 2); the boundary grows with the board. Counting pairs of
squares explains this. There are exactly $(n - t)^2$ pairs of squares of one diagonal at distance $t$,
and in a random placement of rooks each is occupied with probability $1/(n(n - 1))$. Hence the mean
number of attacking pairs at distance at most $h$ is
$$\lambda(n, h) = \sum_{t=1}^{h} \frac{(n - t)^2}{n(n - 1)}$$
for one direction. The share $\lambda(n, h)/\lambda(n, n - 1)$ is close to $1 - (1 - h/n)^3$ and
reaches 90% at $h \approx 0.54n$: the far half of the diagonal carries a small part of the possible
attacks. For one diagonal the range that gives 90% of the effect agreed with this estimate for all $n$
from 9 to 14; for two it was the same for $n = 9$ and one square larger for $n$ from 10 to 14. This is
a heuristic, not a proof.

# 6. New terms of A099152

## 6.1. What was known, and the method

For full range and one diagonal, $T(n, h)$ is A099152($n$), the number of placements of $n$
semi-queens on the empty board; for this row we have a separate counting method. On 20 December 2026
the OEIS has 23 terms, from $n = 0$ to $n = 22$; the last one,
$a(22) = 162{,}620{,}408{,}199{,}641{,}115$, was added by V. Jovovic on 5 December 2026. A counting
method has been published only for $n \le 18$ (Cavenagh, Wanless, 2010).

Our method is ColorSplit (Cherepanov, 2026) carried over from queens to one diagonal. The idea of
ColorSplit: the squares are divided into two classes whose pieces do not attack each other along a
diagonal and are tied only by rows and columns; then the number of placements is a sum of products of
the numbers of sets of the two classes on complementary sets of rows and columns. Semi-queens have one
diagonal direction, and the diagonals themselves can be divided: into the upper ones ($c - r \ge 1$),
the main one and the lower ones. Let $F(R, C)$ be the number of admissible sets on the upper diagonals
that occupy exactly the rows $R$ and the columns $C$. After transposing the board the lower part is the
same function, so
$$a(n) = \sum_{R,\,C} F(R, C)\,\Bigl[F(\bar C, \bar R) + \sum_{r} F(\bar C \setminus \{r\}, \bar R \setminus \{r\})\Bigr],$$
where the bar denotes the complement and the inner sum is over $r$ outside $R$ and $C$ (the piece
$(r, r)$ on the main diagonal). The function $F$ is computed diagonal by diagonal from the farthest to
the nearest, sets with the same $(R, C)$ are merged, and states from which the required sum of shifts
cannot be reached are discarded. The program is `a099152/sqcount.c` (Supplement, S4).

## 6.2. Results and checks

$$a(23) = 2{,}452{,}698{,}322{,}587{,}379{,}741, \qquad a(24) = 38{,}599{,}821{,}607{,}389{,}728{,}249.$$

Computing $a(23)$ took 33 minutes on two cores ($3.11 \cdot 10^9$ states), $a(24)$ 93 minutes on the
author's server ($7.20 \cdot 10^9$ states). The main checks:

1. the program reproduces all known terms, and the partial sums for $n \le 12$ agreed with an
   independent exhaustive search;
2. the residue modulo 4, which follows from the symmetries of the problem and is computed by a
   separate program, agreed for both new terms;
3. a recount of $a(23)$ without the symmetry and a rerun on the author's server gave the same 290
   partial sums; a rerun of $a(24)$ on another machine gave the same value and state count;
4. at the author's request the Meta AI agent wrote its own program of the same method, organised
   differently, and computed $a(21)$–$a(24)$ with it: all 290 partial sums for $n = 23$ and all 328
   for $n = 24$ agreed with ours;
5. the forecasts recorded before the computation held: for $a(23)/a(22)$ the forecast was
   $15.08 \pm 0.02$, the result $15.0824$; for $a(24)/a(23)$ between $15.7369$ and $15.7383$, the
   result $15.73770$.

The full list of checks is in the Supplement (S4).

**Caveat.** Both programs implement one method, so their agreement checks the implementation, not the
method: neither new term has been recomputed by a different method.

## 6.3. Growth of the sequence

The preprint of Oakwood (certXiv:2612.00063, 12 December 2026) claims the theorem
$a(n) = n! \cdot \exp(nV + o(n))$ with $\rho = e^V = 0.6554531858683474\ldots$ According to the
preprint itself, the arguments and the formalisation were created with the help of AI and were not
refereed; we have not checked the theorem. The known and the new terms agree with this rate: the
quantity $k(n) = n^2\bigl(a(n)/(n\rho\,a(n - 1)) - 1\bigr)$ lies between $0.22$ and $0.26$ for $n$
from 17 to 24, and the factor $a(n)/(n!\,\rho^n)$ grows slowly towards about $1.59$ (Supplement, S4).
The same approach gives a forecast: $a(25)/a(24)$ lies between $16.3921$ and $16.3934$, that is,
$a(25) \approx 6.3276 \cdot 10^{20}$.

# 7. The rook and the bishop as separate pieces: armies

## 7.1. Setting

In Sections 3–6 the rook and the bishop were joined in one piece. The third way is to keep them as
separate pieces on one board.

An *army* is a set of $r$ rooks and $b$ bishops on the $n \times n$ board in which no piece attacks
another. A piece cannot shield an attack (the piece nearest to a rook on its row is already attacked),
so the condition is equivalent to three: two rooks stand in different rows and columns; two bishops
stand on different diagonals of both directions; a rook and a bishop share no row, column or diagonal.

::: {.defn title="Problem A" note="an army on a board with blocked squares"}
Given $n$, a set $A$ of allowed squares and numbers $r$ and $b$. Is there an army of $r$ rooks and $b$
bishops all of whose pieces stand in $A$?
:::

For $b = 0$ this is the problem for rooks, for $r = 0$ for bishops; both are in P (Section 3.1).

## 7.2. The worst case

::: {.thm title="Theorem 5"}
Problem A is NP-complete. It remains NP-complete if the bishop attacks along the diagonals of one
direction only.
:::

::: {.thm title="Proposition 4"}
Let the number $k$ be fixed. If $r \le k$ or $b \le k$, Problem A is solvable in polynomial time:
$O(n^{2k})$ searches for a maximum matching suffice. The same holds for the completion of an army if
at most $k$ pieces of one of the kinds remain to be added.
:::

The result is a hill: at the edges, where the pieces of one kind are few, the problem is in P, and when
both numbers grow it is NP-complete.

**Idea of the proof of Theorem 5** (Fig. 3 in Appendix D): a reduction from 3-SAT (Garey, Johnson,
1979). A rook in the column of a variable chooses its value and attacks the row
of the literal that became false. The squares of one clause stand one in each row of its literals and
lie on a common diagonal, so only one bishop fits on them, and only in the row of a true literal. To keep the rooks off the squares of the bishops, three *ballast* squares, which also
require bishops, are added under every clause square. The full proof is in Appendix D. The construction
was checked by a program on 3000 random formulas; without the ballast it gives false solutions
(Supplement, S1).

## 7.3. The number of armies

Let $M(n, b)$ be the number of armies of $n - b$ rooks and $b$ bishops on the empty $n \times n$ board.
We counted the armies of all compositions for $n \le 11$, split by the colours of the bishops; for
$n \le 8$ the tables of two different programs agreed in full. For the $8 \times 8$ board and
$b = 0, 1, \dots, 8$:
$$\begin{gathered} M(8, b) = 40{,}320,\ \ 88{,}488,\ \ 294{,}296,\ \ 1{,}001{,}736,\ \ 2{,}938{,}536, \\ 7{,}107{,}240,\ \ 14{,}086{,}608,\ \ 22{,}084{,}888,\ \ 22{,}522{,}960. \end{gathered}$$

1. **Every bishop in place of a rook adds placements,** almost to the end. The most placements belong
   to bishops alone for $n \le 8$ and to one rook with $n - 1$ bishops for $n = 9$, 10 and 11.
2. **An army never has more than $2n - 2$ pieces** for $2 \le n \le 11$. Four rooks and nine bishops
   fit on the $8 \times 8$ board (56 armies), and the product $r \cdot b$ never exceeds 36. In the
   problem of Jelliss (2005) on the largest product of the numbers of pieces of two kinds, the result
   given for rooks and bishops is $5 \times 7 = 35$, as the best one found; we do not claim 36 as new.
3. **One bishop.** An army of $n - 1$ rooks and one bishop is a placement of rooks in which one rook,
   free along its diagonals, has been replaced by a bishop.

::: {.thm title="Proposition 5"}
The number of armies of $n - 1$ rooks and one bishop equals
$$M(n, 1) = \sum_{(i,\,j)} \sum_{k \ge 0} (-1)^k\, r_k(i, j)\, (n - 1 - k)!,$$
where the sum is over the squares of the board and $r_k(i, j)$ is the coefficient of $x^k$ in the
product over $t = 1, 2, \dots$ of the polynomials
$1 + (a_t + c_t)x + \bigl([a_t = 2] + [c_t = 2]\bigr)x^2$; here $a_t$ and $c_t$ are the numbers of
squares of the board at distance $t$ from the square $(i, j)$ on its diagonal of one direction and of
the other. As $n \to \infty$, the share $M(n, 1)/(n \cdot n!)$ tends to $2/e^2 \approx 0.2707$.
:::

## 7.4. Random boards

The experiment is arranged as in Section 4 ($n$ from 12 to 24, nine compositions, $47{,}430$ boards;
the checks are the separate check for rooks and for bishops and counting), and the picture is the
same. One bishop changes nothing: of 6060 common boards, the answers for
$b = 0$ and $b = 1$ differed on one. Invisible boards occur only for mixed compositions — up to 32% of
the unsolvable ones, while for queens with blocked squares it is 90–93% (Table 2). The work of the
solver CaDiCaL is largest for the half-and-half composition and grows with the size of the board, but
the solver CP-SAT, which reasons with counting, solves the same boards in tens of conflicts: this is a
difficulty for resolution, not for the problem. With bishops of one direction (semi-bishops) the hill
is lower. All numbers, semi-bishops and bishops of bounded range are in the Supplement (S6).

# 8. Conclusion

The answer to the question where NP-completeness appears between the rook and the queen depends on
which case is asked about. **In the worst case it appears at once.** The boundary runs as follows.

- *Blocked squares:* between the rook and the first square of the diagonal. One neighbouring square
  of one direction suffices (Theorem 4): no second direction, no long diagonal.
- *Completion:* along the length of the diagonal. For a fixed range the problem is polynomial
  (Proposition 2), for the whole diagonal of one direction it is NP-complete (Theorem 3); where exactly
  between them the hardness appears remains open.
- *Rooks and bishops as separate pieces:* joining them in one piece is not needed. An army on a board
  with blocked squares is NP-complete, although each piece on its own is simple (Theorem 5); with a
  bounded number of pieces of one kind the problem is polynomial (Proposition 4).

**On random boards it appears only near the queen.** One diagonal stays easy at every range;
noticeable hardness needs the second direction and a range comparable with the side of the board.

The worst-case picture resembles discrete tomography, where the boundary runs between two and three
directions of lines (Gardner, Gritzmann, Prangenberg, 1999): the rook and the bishop have two directions
each, while the semi-queen and an army of rooks and semi-bishops have three. The theorems are proved and
checked by programs on small instances; the statements about random boards are measurements on boards
up to $56 \times 56$, not theorems. Along the way we obtained two new terms of A099152 and exact numbers
of placements for pieces of bounded range and for armies (Sections 5–7).

# 9. Open questions

1. **Excluded diagonals of one direction on the whole board** is the open problem of binary X-rays of
   permutations (Section 3.4). One needs to prove the conjecture of Bebeacua, Mansour, Postnikov and
   Severini or to find an algorithm that does not depend on it.
2. **Completion with growing range.** At which growth rate of $h(n)$ does hardness appear, and what is
   the exact bound on the number of free rows in Proposition 2? For $h = 1$ and one direction
   exhaustive search points to 4.
3. **Random boards.** Why do randomly blocked squares give easy instances with one diagonal, and is
   there an algorithm that is polynomial on average?
4. **The numbers $T(n, h)$.** Is there a formula or a recurrence for a fixed $h \ge 2$? For a range that
   grows with the board: does the limit $\Phi(\alpha)$ of $\ln(n!/T(n, \alpha n))/n$ exist? Only the
   values at $\alpha = 1$ are known: $0.944$ for queens (Simkin, 2023; the digits are from Nobel,
   Agrawal, Boyd, 2023) and, by the preprint of Oakwood (2026), $0.422$ for semi-queens.
5. **A099152.** An independent check of the growth rate from the preprint of Oakwood, an answer about
   the constant factor and a recount of the new terms by a different method are needed.
6. **Armies.** How hard is the completion of an army? Is Problem A hard when the bishops are few but
   not bounded in number (in Theorem 5 the rooks are few and the bishops many)? Does an army have at
   most $2n - 2$ pieces for all $n \ge 2$? Are there formulas for $M(n, b)$, $b \ge 2$?

# 10. Code, data and author contributions

## 10.1. Relation to previous work

Problem CPM, on which Theorems 2–4 rest, is classical (Itai, Rodeh, 1977); what is
new here is carrying it over to the board, where conflict pairs of edges become squares of one
diagonal. The counting method of Section 6 is ColorSplit, the author's method for the number of
placements of queens (Cherepanov, 2026): there the board is divided into white and black squares, here
into the parts above and below the main diagonal. The programs and values of that work are not used.

## 10.2. Code and data

The programs, the verification logs, the measurement data and the Supplement come with the paper as
one archive, which is also an open repository. Its folders follow the sections of the paper:
`worst_case/` (the reductions of Theorems 2–5 and the completion search for Proposition 2, with their
verification), `random_boards/` (measurements), `range_counts/` ($T(n, h)$), `a099152/` (with the Meta AI
recount in `a099152/recount_meta_ai/`) and `armies/`; `literature/` holds the reports of the literature
search, and `paper/` the source text, the figures and the build script. All numbers of Section 7 are
recomputed by `python3 armies/recompute.py all`, which compares them with the archive. All notes,
reports, logs and program messages of the repository are in English.

## 10.3. How the work was done: author contributions and use of AI

The work was done in December 2026 in four stages.

1. **Hypotheses.** The author set the goal and the direction and tested hypotheses together with
   Claude, an AI model by Anthropic. The main ideas are the author's: to go from the simple to the hard
   and find the step at which NP-completeness appears; to shorten the diagonal to 1, 2, …, $n$ squares;
   to see how the number of placements and the work of backtracking depend on the range; to carry
   ColorSplit over to one diagonal and extend A099152; to put rooks and bishops on one board as separate
   pieces, distinguishing bishops on white and on black squares. Claude did the literature search,
   built the reductions and proofs and proposed the explanation of the 90% observation by counting pairs
   of squares.
2. **Computations together with Claude.** The author decided what to compute. Claude wrote and checked
   the programs, computed $a(23)$ and $T(n, h)$ up to $n = 14$ on a cloud machine with two cores, recorded
   predictions before the runs and marked the ones that failed.
3. **A separate check by another AI.** At the author's request the Meta AI agent wrote its own program of
   the same method and recomputed $a(21)$–$a(23)$ and, on 20 December, $a(24)$; all partial sums agreed. Claude checked this program
   and its logs.
4. **The author's own check.** The author searched the OEIS for the rows $T(n, h)$ himself and himself
   found the preprint of Oakwood, which Claude's search had missed. On a rented server the author
   computed $a(24)$ and its residue modulo 4, extended the rows $T(n, h)$ up to $n = 23$, 19 and 17, and
   repeated the computation of $a(23)$, comparing all partial sums.

Section 7 on armies was added on 19 December 2026 after these stages: the idea and the setting are the
author's, the reduction, the proofs, the programs and the counts are Claude's; stages 3 and 4 were not
carried out for it. Claude prepared the text, the figures and the typesetting. The author read the paper
as the work went on, pointed out inaccuracies and decided what goes into it. Following his remarks, in
particular, the statement that Claude proposed the counting method was removed (the method is the
author's ColorSplit), as was a description of computations as finished before they had finished. The
author decided to release the work as a preprint and is responsible for its content.

On 20 December 2026, at the author's request, Claude rechecked the whole work: the programs were
rerun on a clean copy of the archive, the numbers $T(n, h)$ were recomputed by newly written
programs (Supplement, S3.4), the computation of $a(24)$ was repeated on another machine (S4.6), and
the numbers in the text were compared with the data. The
inaccuracies found are corrected in version 3.3 (one row of Table 2 now uses the same definition of
the share as the other rows); the theorems and the computed numbers did not change.

# Appendix A. Proofs of Theorems 2 and 3
## A.1. Source problem: matching with conflict pairs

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
within each kind and smaller than an even number $W = O(s^3)$, such that:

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
Take $\Pi$ empty. Then $H' = H$, and in the constructions of Theorems 2 and 3 the solutions
correspond one-to-one to perfect matchings of an arbitrary bipartite graph $H$; counting them is \#P-complete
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
found by exhaustive search over at most $m!$ bijections, a number that does not depend on $n$.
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

The constants were not optimised, and the true bound is much lower: the exhaustive search on small boards (`worst_case/complete_range.c`) is given in the Supplement, S2.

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
The argument is standard: sums over sets of events and the Bonferroni inequalities. Kotesovec (2013,
Section 12.1) derives the general rule, of which Proposition 3 is a special case, from the Poisson
approximation; here we prove our case in full. Let $\sigma$ be a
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
per direction. Numerical checks of the proposition are given in the Supplement, S3.

# Appendix D. Proofs for armies of rooks and bishops

## D.1. Proof of Theorem 5

![**Fig. 3.** The construction of Theorem 5 for the formula $(x_1 \vee x_2) \wedge (\neg x_1 \vee x_2) \wedge (x_1 \vee \neg x_2)$: the top four rows of the $121 \times 121$ board. Blue squares are variable squares, orange squares are clause squares. The rooks (R) set $x_1 = x_2 = 1$; each attacks the row of the literal that became false (lines). The squares of one clause lie on a common diagonal (dashed); the bishop (B) of a clause stands on the square of a true literal, and the squares attacked by the rooks are marked ×.](figures/fig3-army-gadget-en.pdf){width=100%}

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

Three ballast squares per column are enough for the simplest count. The
check by a program (Supplement, Table S3) shows that with no ballast and with one square the construction is wrong, while with two squares no
false solutions were found.

## D.2. Proof of Proposition 4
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
with at most two pieces of one kind (Supplement, Table S3).

## D.3. Proof of Proposition 5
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

The formula agrees with the numbers of Table S14 of the Supplement for all $n \le 11$ (`armies/count/one_bishop.py`). The
next values are $M(12, 1) = 1{,}573{,}256{,}664$ and $M(13, 1) = 22{,}139{,}347{,}684$. The share
$M(n, 1)/(n \cdot n!)$ equals $0.27377$ for $n = 11$, $0.27275$ for $n = 20$, $0.27114$ for $n = 100$,
$0.27072$ for $n = 1000$ and $0.270695$ for $n = 2000$; $2/e^2 = 0.270671\ldots$

# References

::: refs
- Bebeacua C., Mansour T., Postnikov A., Severini S. On the X-rays of permutations. Electronic Notes in Discrete Mathematics 20, 2005, 193–203. arXiv:math/0506334.
- Bernhardsson B. Explicit solutions to the N-queens problem for all N. ACM SIGART Bulletin 2(2), 1991, 7.
- Bowtell C., Keevash P. The n-queens problem. arXiv:2109.08083, 2021.
- Brunetti S., Del Lungo A., Gritzmann P., de Vries S. On the reconstruction of binary and permutation matrices under (binary) tomographic constraints. Theoretical Computer Science 406(1–2), 2008, 63–71.
- Brunner J., Demaine E. D., Gomez T., Hecher M., Zhang M. (MIT Hardness Group). ETH lower bounds for n-queens: time waits for nobody. IWOCA 2025, LNCS 15885, 287–301.
- Cameron K. Coloured matchings in bipartite graphs. Discrete Mathematics 169, 1997, 205–209.
- Cavenagh N. J., Wanless I. M. On the number of transversals in Cayley tables of cyclic groups. Discrete Applied Mathematics 158, 2010, 136–146.
- Cherepanov S. ColorSplit: counting n-queens solutions by splitting the board into colors. Zenodo, 2026. doi:10.5281/zenodo.23901119.
- Colbourn C. J. The complexity of completing partial Latin squares. Discrete Applied Mathematics 8(1), 1984, 25–30.
- Coulson M., Perarnau G. Rainbow matchings in Dirac bipartite graphs. arXiv:1711.02916, 2017.
- Darmann A., Pferschy U., Schauer J., Woeginger G. J. Paths, trees and matchings under disjunctive constraints. Discrete Applied Mathematics 159(16), 2011, 1726–1735.
- Eberhard S., Manners F., Mrazović R. Additive triples of bijections, or the toroidal semiqueens problem. Journal of the European Mathematical Society 21(2), 2019, 441–463.
- Erdős P., Spencer J. Lopsided Lovász local lemma and Latin transversals. Discrete Applied Mathematics 30(2–3), 1991, 151–154.
- Erdős P., Turán P. On a problem of Sidon in additive number theory, and on some related problems. Journal of the London Mathematical Society 16(4), 1941, 212–215.
- Euler L. Recherches sur une nouvelle espèce de quarrés magiques. Verhandelingen Zeeuwsch Genootschap der Wetenschappen te Vlissingen 9, 1782, 85–239 (cited after Wanless, 2011).
- Gardner R. J., Gritzmann P., Prangenberg D. On the computational complexity of reconstructing lattice sets from their X-rays. Discrete Mathematics 202, 1999, 45–71.
- Garey M. R., Johnson D. S. Computers and Intractability: A Guide to the Theory of NP-Completeness. 1979 (problems GT55 and LO2).
- Gent I. P., Jefferson C., Nightingale P. Complexity of n-Queens Completion. Journal of Artificial Intelligence Research 59, 2017, 815–848.
- Hall M., Paige L. J. Complete mappings of finite groups. Pacific Journal of Mathematics 5(4), 1955, 541–549.
- Hoffman E. J., Loessi J. C., Moore R. C. Constructions for the solution of the m queens problem. Mathematics Magazine 42(2), 1969, 66–72.
- Hopcroft J. E., Karp R. M. An $n^{5/2}$ algorithm for maximum matchings in bipartite graphs. SIAM Journal on Computing 2(4), 1973, 225–231.
- Hulett H., Will T. G., Woeginger G. J. Multigraph realizations of degree sequences: maximization is easy, minimization is hard. Operations Research Letters 36(5), 2008, 594–596 (after secondary sources).
- Itai A., Rodeh M. Some matching problems. In: Automata, Languages and Programming (ICALP 1977), LNCS 52, 1977, 258–268.
- Itai A., Rodeh M., Tanimoto S. L. Some matching problems for bipartite graphs. Journal of the ACM 25(4), 1978, 517–525.
- Jelliss G. P. Chess-piece arrangement problems, part 4: Multiple unguard arrangements. The Games and Puzzles Journal 39, May–June 2005 (online, mayhematics.com/j/gpj39.htm).
- Kaplansky I. Symbolic solution of certain problems in permutations. Bulletin of the American Mathematical Society 50, 1944, 906–914 (from secondary sources).
- Kotesovec V. Non-attacking chess pieces (chess and mathematics), 6th ed., 2013 (file revised in 2016), 795 pp. The author's electronic book, www.kotesovec.cz.
- Langlois-Rémillard A., Müßig M. Maximum independent queen set on polyominoes is NP-complete. arXiv:2607.24668, 2026.
- Le V. B., Pfender F. Complexity results for rainbow matchings. Theoretical Computer Science 524, 2014, 27–33.
- Li B., Liu Y., Yao Y. Binary X-rays of doubly stochastic matrices. arXiv:2608.01442, 2026.
- Lu L., Székely L. Using Lovász local lemma in the space of random injections. Electronic Journal of Combinatorics 14, 2007, #R63.
- Martin B. On the complexity of a derivative chess problem. arXiv:cs/0701049, 2007.
- Minevich I., Cunningham G., Karan K. A., Gyllinsky J. V. Parks: a doubly infinite family of NP-complete puzzles and generalizations of A002464. arXiv:2411.02251, 2024.
- MIT Hardness Group et al. Tetris with few piece types. arXiv:2404.10712, 2024.
- Moorhouse G. E. Bruck nets, codes, and characters of loops. Designs, Codes and Cryptography 1, 1991, 7–29.
- Nobel P., Agrawal A., Boyd S. Computing tighter bounds on the n-queens constant via Newton's method. Optimization Letters 17, 2023, 1229–1240. arXiv:2112.03336 (from the abstract and the introduction).
- Nordh G. Perfect Skolem sets. Discrete Mathematics 308, 2008, 1653–1664. arXiv:math/0506155.
- Nordh G. A note on X-rays of permutations and a problem of Brualdi and Fritscher. arXiv:1707.03928, 2017.
- Oakwood J. The exponential growth rate of semi-queens on an ordinary board. certXiv:2612.00063, version 1, 12 December 2026 (a preprint produced with the help of AI; not refereed).
- OEIS Foundation. The On-Line Encyclopedia of Integer Sequences, sequences A000170, A000255, A002464, A002465, A099152, A110128, A117574, A187235, A189281–A189284, A250000, A274106, A333706, A378590, A396796. oeis.org (accessed 18–20 December 2026).
- Pauls. Das Maximalproblem der Damen auf dem Schachbrete. Deutsche Schachzeitung 29, 1874, 129–134, 257–267 (cited after Bell, Stevens, 2009).
- Rusu I. Maximum weight edge-constrained matchings. Discrete Applied Mathematics 156(5), 2008, 662–672.
- Simkin M. The number of n-queens configurations. Advances in Mathematics 427, 2023, article 109127.
- Valiant L. G. The complexity of computing the permanent. Theoretical Computer Science 8(2), 1979, 189–201.
- Wahid S. A. On the distribution of non-attacking bishops on a chessboard. Revista de Matemática: Teoría y Aplicaciones 8(1), 2001, 47–62.
- Wanless I. M. Transversals in Latin squares. Quasigroups and Related Systems 15, 2007, 169–190.
- Wanless I. M. Transversals in latin squares: a survey. In: Surveys in Combinatorics 2011, Cambridge University Press, 2011, 403–437.
- Zaker M. Maximum transversal in partial Latin squares and rainbow matchings. Discrete Applied Mathematics 155(4), 2007, 558–565.
:::
