---
title: "Queens between P and NP-completeness: supplementary material"
subtitle: "To the preprint “Queens between P and NP-completeness: where the hardness appears”"
author: "Sergii Cherepanov"
affiliation: "Independent Researcher, Canada"
email: "che.sergii@gmail.com"
version: "Preprint, version 3.3 · 20 December 2026"
shorttitle: "Supplementary material"
lang: en
abstract-title: "Purpose"
keywords-title: "Keywords"
toc-title: "Contents"
abstract: |
  This file collects what is needed to check the paper but not to read it: the checks of the
  constructions by programs, the exhaustive search on small boards for Proposition 2, the full tables of
  the numbers $T(n, h)$, the method and all checks of the counting of A099152, the method and the data of
  the measurements on random boards, the numbers of armies of rooks and bishops, the literature review
  and the open questions that did not go into the paper. Numbers of theorems, propositions, lemmas and
  sections without the letter S refer to the paper; the tables and figures of this file carry the letter
  S. The programs and the data are in the archive of the paper, which is also an open repository.
---

# S1. Verification by code

## S1.1. Theorems 2–4 and Corollary 1

All steps of the constructions are implemented and compared with exhaustive search or a SAT solver on
small instances. Theorems 2 and 3: the program `worst_case/reduction.py`, the log `worst_case/verify.log`
(Table S1). Theorem 4: the program `worst_case/range_reduction.py`, the log `worst_case/range_verify.log`
(Table S2).

| what was compared | instances | discrepancies |
|:------------------------------------------------------|:----------------------------|:----------------|
| number of valid matchings (independent enumeration) and number of placements on edge squares after Lemmas 2 and 4; both items of Lemma 4 | 3000 (2157 with pairs; 1557 solvable, 826 with more than one solution) | 0 |
| properties of the filling (Theorem 2) and of completion (Theorem 3): the set $P$ is admissible, the free squares are exactly the edge squares | 300 boards, side up to 81,219 | 0 |
| answer for the full board of Theorem 2 (CaDiCaL) and for the source problem | 60 boards, side up to 9501 (39 solvable) | 0 |
| satisfiability of the formula and solvability of the constructed instance | 400 formulas (269 satisfiable) | 0 |
| number of placements and number of perfect matchings (Corollary 1) | 300 | 0 |

: **Table S1.** Verification of the constructions of Theorems 2 and 3 and of Corollary 1.

Rows were placed in two ways: by Lemma 3 and by a greedily built Sidon set.

| what was compared | instances | discrepancies |
|:------------------------------------------------------|:----------------------------|:----------------|
| number of valid matchings before and after Lemma 6; properties of the strict normal form | 2000 (1249 with pairs) | 0 |
| properties of the board (Lemmas 7 and 8) and the number of placements on the board against the number of valid matchings; $h = 1, 2, 3, 4$; one and two directions | 1800 boards, side up to 150 | 0 |
| answer for the full board (CaDiCaL, the constraint "at most one piece on $h + 1$ consecutive squares of a diagonal") and for the source problem | 240 boards | 0 |
| satisfiability of the formula and solvability of the constructed board | 240 formulas (210 satisfiable) | 0 |

: **Table S2.** Verification of the construction of Theorem 4.

## S1.2. Theorem 5 and Proposition 4

The construction of Theorem 5 is implemented in `worst_case/army_reduction.py`, the log is
`worst_case/army_verify.log` (Table S3). The exact answer is given by the SAT solver CaDiCaL: variables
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

: **Table S3.** Checks of the construction of Theorem 5 and of the algorithm of Proposition 4. The formulas are random: up to 4 variables and up to 9 clauses.

## S1.3. How to recompute

The programs and the data are in the archive of the paper, which is also an open repository. The
constructions of Theorems 2–5 are checked by `python3 worst_case/reduction.py verify`,
`python3 worst_case/range_reduction.py verify` and `python3 worst_case/army_reduction.py verify`; their logs are
`worst_case/verify.log`, `worst_case/range_verify.log` and `worst_case/army_verify.log`. All numbers of Section 7 of
the paper and of Sections S1.2 and S6 are recomputed by one command,
`python3 armies/recompute.py all`, which compares every number with the archive (instructions in
`armies/LOCAL_RUN.md`, in Russian). The new terms of A099152 and the numbers $T(n, h)$ are checked
quickly by `python3 a099152/check.py` and `python3 range_counts/check.py` (under a minute each); how to
extend the counting is described in `a099152/README.md` and `range_counts/README.md`. The commands of
the measurements on random boards are in `random_boards/LADDER.md`.

# S2. Completion with bounded range: exhaustive search on small boards

Proposition 2 of the paper guarantees completion if at least $64h + 1$ rows are free ($128h + 1$ for
two directions). Here is how many are needed in fact on small boards.

**Exhaustive search on small boards.** The constants were not optimised; the true bound is much
lower. Exhaustive search over all admissible partial placements on small boards
(`worst_case/complete_range.c`) gives the largest number of free rows for which a non-completable
placement still exists (Table S4).

| range and number of diagonals | $n = 5$ | 6 | 7 | 8 | 9 | 10 | 11 |
|:------------------------------|:-------|:-------|:-------|:-------|:-------|:-------|:-------|
| $h = 1$, one | 2 | 2 | 3 | 3 | 3 | 3 | 3 |
| $h = 2$, one | 3 | 3 | 3 | 4 | 4 | 4 | — |
| $h = 3$, one | 3 | 4 | 4 | 4 | 5 | 5 | — |
| $h = 1$, two | 3 | 4 | 4 | 4 | 5 | 5 | — |
| $h = 2$, two | 3 | 4 | 5 | 5 | 6 | 6 | — |
| $h = 3$, two | 3 | 4 | 5 | 5 | 6 | 6 | — |

: **Table S4.** The largest number of free rows for which the $n \times n$ board has an admissible partial placement that cannot be completed.

For $h = 1$ and one direction, on boards of side up to 11 every admissible partial placement with
four or more free rows can be completed (for $n = 11$, $2.03 \cdot 10^9$ partial placements were
checked). In the other rows of the table the value still grows with the board: the boards are small
compared with the range.

# S3. The numbers $T(n, h)$

## S3.1. Growth with the range

The numbers of placements for all $n$ from 4 to 14 are shown in Fig. S1; the values for $n = 14$ are in Table 4 of the paper.

![**Fig. S1.** The number of placements $T(n, h)$ on the empty board for $n = 4, \dots, 14$. Logarithmic scale; the left point of every line is the rooks ($n!$), the right point is the full range.](figures/figS1-counts-en.pdf){width=100%}

## S3.2. The limit, the convergence and the counting of pairs

For $h = 1$ the statement is classical. For one diagonal $T(n, 1) = D(n) + D(n - 1)$, where $D(n)$ is
the number of derangements; we checked this identity for $n \le 14$. For two diagonals it is
Hertzsprung's problem (OEIS A002464; Kaplansky, 1944, from secondary sources). For pieces that attack
diagonally only at distance exactly $k$, the limits $n!/e$ and $n!/e^2$ with corrections are also
known (Tauraso, 2006; OEIS entries A110128, A117574, A189281). The general rule is given by Kotesovec
(2013, Section 12.1, pp.\ 622–624): if leapers that together attack $m$ squares are added to the rook,
the share of placements among the $n!$ tends to $e^{-m/2}$. His examples include our piece with one
diagonal of range 2 (the rook with a semi-fers and a semi-alfil, limit $e^{-2}$). The book derives
the rule from the Poisson approximation and checks it by the Monte Carlo method for the rook with a
knight for $n$ up to 1000. Proposition 3 is a special case of this rule ($m = 2h$ for one diagonal and
$m = 4h$ for two); Appendix C of the paper proves it in full. We do not claim novelty.

The convergence is slow. For $h = 2$ and $n = 23$ the ratio $T(n, h)/n!$ exceeds the limit by a
factor of $1.14$ for one diagonal and $1.10$ for two; for $h = 4$ and $n = 17$ by factors of $1.81$
and $2.72$. It decreases as $n$ grows in all six computed rows. Extrapolation of the exact terms and
a Monte Carlo count on boards up to $400 \times 400$ agree with the limit (Section S3.4).

Counting pairs is a heuristic, not a proof. The effect itself is larger than the mean number of
pairs: at $n = 14$ the ratio $\ln(n!/T(n, h))/\lambda(n, h)$ grows from $1.00$ at $h = 1$ to $1.22$
at full range for one diagonal and from $1.08$ to $1.38$ for two. In the limit at full range the
effect equals $0.944n$ for queens (Simkin, 2023; Nobel, Agrawal, Boyd, 2023), while counting pairs
gives $2n/3$; for semi-queens
it is $0.422n$ by the preprint of Oakwood (2026) against $n/3$. Counting pairs is exact only for a
fixed range (Proposition 3). The law by which the share of the effect depends on $h/n$ on large
boards remains open (Section S8, question 5). The same scale — the range relative to the side of the
board — is seen in the measurements of Section 4.3 of the paper; this is an observation, not a proved connection.

## S3.3. Which sequences are known

Every row $T(n, h)$ with $h$ fixed is a sequence in $n$. Table S5 shows which of them are in the
OEIS and in the book of Kotesovec (2013).

| range | one diagonal | two diagonals |
|:------------------|:--------------------------------------|:--------------------------------------------|
| $h = 1$ | OEIS A000255 with the index shifted by one | OEIS A002464 (Hertzsprung's problem) |
| $h = 2$ | not in the OEIS; Kotesovec (2013, p.\ 647) up to $n = 16$ | OEIS A396796 (D. Ngo, 2026; terms up to $n = 24$ by M. Fuller) |
| $h = 3$ and $h = 4$ | not found | not found |
| $h \ge n - 1$ | OEIS A099152 | OEIS A000170 |

: **Table S5.** The rows $T(n, h)$ in the OEIS and in the book of Kotesovec (2013). The search of the OEIS by terms was done on 18 December 2026 (the rows with $h \ge 5$ were not checked); the book was checked on 19 December 2026.

Five rows were not found in the OEIS. We computed them up to $n = 23$ for $h = 2$, up to $n = 19$ for
$h = 3$ and up to $n = 17$ for $h = 4$; their terms are given in Section S3.4. The row $h = 2$ for two
diagonals agrees with A396796 for all $n \le 23$. The entry A396796 has neither a formula nor
asymptotics. Kotesovec (2013, p.\ 647) gives the row $h = 2$ for one diagonal up to $n = 16$ as the
number of placements of rooks with a semi-fers and a semi-alfil; all 16 numbers agree with ours, so
only its terms for $n$ from 17 to 23 are new. The rows $h = 3$ and 4 are not in the book.

The OEIS has related sequences in which only the distance exactly $k$ is forbidden: the triangle
A333706 for two diagonals and A189281–A189284 for one ($k$ from 2 to 5). For a single forbidden
distance there are formulas and a general counting method (Tauraso, 2006; Spahn, Zeilberger, 2023). In
our setting all distances from 1 to $h$ are forbidden at once.

## S3.4. The numbers and their checks

Table S6 gives the values of $T(n, h)$ for $n = 10$, 12 and 14.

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

: **Table S6.** The number of placements $T(n, h)$ for $n = 10$, 12 and 14. The column headings give the number of diagonals and $n$.

At $n = 14$ with one diagonal the number of placements drops at successive steps of the range by
factors of $2.54$, $2.36$, $2.18$, $2.02$, $1.86$, $1.70$, $1.51$, $1.33$, $1.20$, $1.11$, $1.05$,
$1.02$ and $1.00$, and with two diagonals by factors of $7.48$, $6.02$, $4.45$, $4.01$, $3.45$,
$3.07$, $2.64$, $2.22$, $2.00$, $1.62$, $1.32$, $1.11$ and $1.02$.

**How the numbers were obtained and checked.** For $n \le 11$: exhaustive search
(`range_counts/counts_range.c`); for $n = 12$, 13 and 14: a row-by-row dynamic program
(`range_counts/counts_range_dp.c`) whose state is the set of occupied columns together with the columns of
the last $h$ rows. The dynamic program agrees with the exhaustive search for $n \le 11$; the values
for $n = 12$, 13 and 14 are confirmed by a second, separately written exhaustive search
(`range_counts/time_range.c`). For $h = 1$ and for the full range the values agree with the known sequences,
the row $h = 2$ for two diagonals agrees with A396796 for $n \le 23$, and the row $h = 2$ for one
diagonal agrees with the table of Kotesovec (2013, p.\ 647) for $n \le 16$. The comparison with A396796
exposed an error in the first version of the dynamic program for $n \ge 16$ (the number of column 15
coincided with an internal marker); the error is fixed, and it did not affect the values for
$n \le 14$. All the values are in `range_counts/range_all.txt`.

**Extending the rows.** On the author's server the same dynamic program extended the rows $h = 2$ to
$n = 23$, $h = 3$ to $n = 19$ and $h = 4$ to $n = 17$ for both numbers of diagonals
(`range_counts/results/range_droplet/`). The largest computation, $h = 2$ at $n = 23$, took 36 to 40 minutes
and about 12 GB of memory. For two diagonals and $h = 2$ all 9 new values agree with A396796.

**A second check.** In the full recheck of the work (20 December 2026) all the values in
`range_counts/range_all.txt` were recomputed by newly written programs that do not use the earlier code
(`range_counts/recheck/`). For $n \le 14$ all 210 values agree (exact count: a row-by-row dynamic program for
$h \le 4$, an exhaustive search for $h \ge 5$), and for $n$ from 15 to 22 all 32 values agree (the
dynamic program, compared modulo $2^{64}$). A third program, which keeps the states in dense arrays
rather than in hash tables, recomputed exactly the whole row $h = 2$ for $n$ from 3 to 23, for one and
for two diagonals (42 values), including both values at $n = 23$; there are no discrepancies. All these
programs use one scheme, a row-by-row dynamic program, so the agreement checks the programs, not the
scheme. Independently of our programs, only the rows $h = 2$ are confirmed for $n \ge 15$: for two
diagonals by the entry A396796, and for one diagonal by the table of Kotesovec for $n \le 16$. The
terms of the five rows not found in the OEIS are given in Table S7.

| piece | terms, starting from $n = 0$ |
|:------------------|:------------------------------------------------------------------------------|
| one diagonal, $h = 2$ | 1, 1, 1, 3, 8, 30, 157, 1048, 7929, 68251, 660232, 7069407, 82948157, 1058074881, 14574813942, 215575225911, 3407132220806, 57297666954631, 1021483869401190, 19241858439177545, 381867237059332778, 7963188457134665417, 174076897218450173977, 3980526409884799058207 |
| one diagonal, $h = 3$ | 1, 1, 1, 3, 7, 23, 104, 625, 4446, 35887, 332695, 3451519, 39474991, 493046217, 6671940717, 97190501908, 1515896926936, 25199348865019, 444675889028552, 8300567134868874 |
| one diagonal, $h = 4$ | 1, 1, 1, 3, 7, 23, 86, 452, 2819, 21283, 187514, 1867270, 20645594, 250445635, 3305519528, 47134354131, 721722431285, 11806182209759 |
| two diagonals, $h = 3$ | 1, 1, 0, 0, 2, 10, 24, 96, 612, 4268, 32100, 285268, 2937150, 34040108, 435427406, 6074760940, 91561906608, 1480891461918, 25557754647426, 468480032026130 |
| two diagonals, $h = 4$ | 1, 1, 0, 0, 2, 10, 8, 56, 304, 1820, 12000, 88712, 830700, 8989664, 108701428, 1443294456, 20812451098, 324156199246 |

: **Table S7.** The terms of the five sequences $T(n, h)$ not found in the OEIS, starting from $n = 0$.

**Checks of Proposition 3.** The ratio of $T(n, h)/n!$ to the limit at the largest computed $n$ is
$1.14$ (one diagonal, $h = 2$), $1.37$ ($h = 3$) and $1.81$ ($h = 4$); for two diagonals it is
$1.10$, $1.55$ and $2.72$. It decreases as $n$ grows in all six rows, but slowly. For two diagonals
and $h = 2$ the ratio $T(n, h)/n!$ equals $0.0222$ at $n = 14$ and $0.0201$ at $n = 24$ (from
A396796), the limit being $e^{-4} = 0.0183$; extrapolating the exact terms of A396796 by a polynomial
in $1/n$ gives between $0.0182$ and $0.0186$ (`range_counts/pair_count.py`). A Monte Carlo count on
$100 \times 100$ and $400 \times 400$ boards agrees with the limit (`range_counts/mc_limit.py`): at
$n = 400$, $h = 2$ and one diagonal the share is $0.1355 \pm 0.0005$ against $e^{-2} = 0.1353$.

**Work of backtracking.** As a reference point we measured the work of a plain backtracking search
that counts all placements row by row (`range_counts/time_range.c`; a node is a placed piece). The results
are given in Table S8.

| | rooks | $h = 1$ | $h = 2$ | $h = 4$ | full range |
|:----------------------------------|:----------|:----------|:----------|:----------|:-------------|
| one diagonal: nodes at $n = 13$ | $1.69 \cdot 10^{10}$ | $7.25 \cdot 10^{9}$ | $3.39 \cdot 10^{9}$ | $9.76 \cdot 10^{8}$ | $2.64 \cdot 10^{8}$ |
| one diagonal: growth from $n = 12$ to $n = 13$, times | 13.00 | 12.84 | 12.57 | 11.71 | 8.63 |
| two diagonals: nodes at $n = 13$ | $1.69 \cdot 10^{10}$ | $2.68 \cdot 10^{9}$ | $5.60 \cdot 10^{8}$ | $5.89 \cdot 10^{7}$ | $4.67 \cdot 10^{6}$ |
| two diagonals: growth from $n = 12$ to $n = 13$, times | 13.00 | 12.83 | 12.13 | 9.90 | 5.46 |

: **Table S8.** The work of backtracking on the empty board.

For rooks the number of nodes grows almost exactly $n$ times from the board $n - 1$ to the board $n$.
For a fixed $h$ the growth factor is close to $n$, and in the measured range its lag behind $n$ on
the whole decreases as the board grows (one diagonal, $h = 1$: $0.22$, $0.19$, $0.18$, $0.16$ for
$n = 10, \dots, 13$; two diagonals, $h = 4$: $3.68$, $3.71$, $3.39$, $3.10$). At full range the
factor is noticeably smaller than $n$ and falls further behind. A diagonal of fixed range shortens
the search but leaves the character of its growth the same; it changes only when the range grows with
the board. This is a measurement of one algorithm on the empty board, not
a statement about the complexity of the problems of Section 3 of the paper.

# S4. Counting A099152

## S4.1. What was known

A099152($n$) is the number of placements of $n$ semi-queens on the empty board, that is, the number
of permutations with pairwise distinct $\sigma(i) - i$. On 20 December 2026 the OEIS entry has 23
terms, $n$ from 0 to 22. The terms $a(14)$–$a(18)$ were added by Wanless (2010), $a(19)$–$a(21)$ by
W. Schubert (2011–2012), and $a(22) = 162{,}620{,}408{,}199{,}641{,}115$ by V. Jovovic (5 December
2026). A counting method is published only for $n \le 18$: transversals were enumerated and grouped
by the sets of occupied diagonals (Cavenagh, Wanless, 2010). The only program in the OEIS entry is a
memoised recursion that gives the terms up to $n = 12$; the formula of Pratt (2016) needs about
$n \cdot 8^n$ operations. How $a(19)$–$a(22)$ were obtained we could not establish from open sources.

## S4.2. Method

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
this bound. The structure of the program (`a099152/sqcount.c`) and a comparison with a direct transfer
of ColorSplit are described in Section S4.5.

## S4.3. Results and checks

$$a(23) = 2{,}452{,}698{,}322{,}587{,}379{,}741, \qquad a(24) = 38{,}599{,}821{,}607{,}389{,}728{,}249.$$

Table S9 shows the size of the computation for the last terms.

| $n$ | $a(n)$ | states | time | memory | disk |
|:---|:-----------------------------|:-------------|:-----------------------------|:----------|:----------|
| 21 | $11{,}271{,}715{,}349{,}614{,}463$ | $3.25 \cdot 10^{8}$ | 174 s (first version of the program) | 1.1 GB | 2.5 GB |
| 22 | $162{,}620{,}408{,}199{,}641{,}115$ | $7.51 \cdot 10^{8}$ | 266 s | 3.0 GB | 2.3 GB |
| 23 | $\mathbf{2{,}452{,}698{,}322{,}587{,}379{,}741}$ | $3.11 \cdot 10^{9}$ | 33 min | 1.1 GB | 9.3 GB |
| 24 | $\mathbf{38{,}599{,}821{,}607{,}389{,}728{,}249}$ | $7.20 \cdot 10^{9}$ | 93 min (author's server); 87 min (repeated run) | up to 2.2 GB | 20.9 GB |

: **Table S9.** Computation of the last terms of A099152 on two cores. The new terms are in bold.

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
   (Section S4.6).
7. *Forecasts committed before the computation.* For the ratio $a(23)/a(22)$ the forecast was
   $15.08 \pm 0.02$; obtained: $15.0824$. For $a(24)/a(23)$ the forecast was between $15.7369$ and
   $15.7383$; obtained: $15.73770$.
8. *A repeated run for $a(24)$.* In the recheck of the work on 20 December 2026, $a(24)$ was computed
   once more with the same program on another machine and with a different split of the data: the
   same value, the same number of states and the same largest bucket. This checks reproducibility; it
   is not an independent recount.

**Caveat.** The values of $a(23)$ and $a(24)$ were computed by two separately written programs of one
method. Agreement of two programs checks the implementation but not the method itself: an
error in the method would be common to both. The method is justified in Section S4.2 and checked on all
known terms. There is no recount by another method yet. A natural way is a direct transfer of
ColorSplit to one diagonal on a GPU: it is a different algorithm and different code, but it is much
more expensive (Section S4.5). The full list of checks with the numbers is given in Section S4.6.

## S4.4. Growth of the sequence

Bowtell and Keevash (2021) remark that their method should give, for the ordinary board, the lower
bound $((1 + o(1))\,n/e^2)^n$. Kotesovec (2013, p.\ 672) fitted the approximation
$1.55013 \cdot n! \cdot 0.65588^n$ by least squares to the five largest terms known to him (up to
$n = 21$); this is a fit, not a proof (the method is described on p.\ 621 of the book). In October 2026 the site
Piece of DIY published the numerical estimate $1.59 \cdot n! \cdot 0.6555^n$; this is a measurement,
not a proof. On 12 December 2026 the preprint of Oakwood (certXiv:2612.00063) appeared; it claims the
theorem
$$a(n) = n! \cdot \exp\bigl(nV + o(n)\bigr), \qquad \rho = e^V = 0.6554531858683474\ldots$$
The status of this result must be stated. By the preprint's own account, the arguments, the programs
and the formalisation were produced with the help of AI, and there was no human refereeing. The
preprint's page shows a verification tier lower than the one declared by the author: the automatic
replay of the formalisation ended with an error. We did not verify the theorem; details about the
preprint are in Section S7.6.

The known terms and the new terms agree with this rate (Table S10). The ratio $a(n)/a(n - 1)$ exceeds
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

: **Table S10.** Agreement of the terms of A099152 with the growth rate $\rho = 0.65545\ldots$ of the preprint of Oakwood (2026).

This is agreement, not a proof: the rate is taken from an unrefereed preprint, and the existence of a
constant multiplier has not been proved. From these data a forecast for $a(24)$ was committed before
the result was obtained (Section S4.3, check 7). The same method gives a forecast for the next term:
the ratio $a(25)/a(24)$ lies between $16.3921$ and $16.3934$, that is,
$a(25) \approx 6.3276 \cdot 10^{20}$.

## S4.5. The counting program

The states of the method of Section S4.2 are kept in "buckets" (layer $d$, number of pieces $j$,
displacement sum $s$). The bucket $(d, j, s)$ is built from the buckets $(d + 1, j, s)$ and
$(d + 1, j - 1, s - d)$, so the computation goes in increasing $s$, only a narrow band of buckets
lies on disk, and memory holds one bucket or a part of it per thread. The reflection
$(r, c) \to (n - 1 - c, n - 1 - r)$ preserves every diagonal; one representative of each pair of
states is stored. The cut by the displacement sum is almost exact: at $n = 18$ it leaves $7.52$
million states in the last layer, of which $7.27$ million are actually needed (experiment
`a099152/experiments/dp2.c`). The program is `a099152/sqcount.c`.

The number of states grows $9.0$–$9.6$ times per two steps of $n$ for $n$ from 16 to 24 (about 4 times
when passing to odd $n$ and $2.3$ times when passing to even $n$), and so do the time and the disk
space. The counters are 64-bit
with an overflow check; there was no overflow at $n = 23$ and $n = 24$. For $n = 23$ the buckets were
split into 8 parts, for $n = 24$ into 16 (into 32 in the repeated run). The time for $n = 23$ was
measured while other computations were running on the same machine. The partial sums for $n = 22$,
23 and 24 and the log of rounds of the first computation for $n = 24$ are in `a099152/results/`.

For comparison we also made a direct transfer of ColorSplit to one diagonal: colouring by the parity
of $c - r$, enumeration of the sets of one colour one by one, the parity law, no symmetries
(`a099152/experiments/semi_cs.c`). Table S11 compares it with the working program.

| $n$ | direct transfer: search steps | time, s | `sqcount`: states | time, s |
|:----|:------------|:--------|:------------|:--------|
| 14 | $1.99 \cdot 10^{8}$ | 2.5 | $1.03 \cdot 10^{5}$ | 0.1 |
| 15 | $1.22 \cdot 10^{9}$ | 15 | $4.03 \cdot 10^{5}$ | 0.2 |
| 16 | $8.15 \cdot 10^{9}$ | 102 | $9.20 \cdot 10^{5}$ | 0.3 |

: **Table S11.** The direct transfer of ColorSplit and the working counting program.

The number of steps of the direct transfer grows 6–7 times per unit of $n$, the number of states
about three times on average. A direct transfer on a GPU would be an independent check of the new
terms: it is a different algorithm and different code. By the measurements of the prototype it is
much more expensive than counting queens: at $n = 14$ it makes 15 times more search steps than the
same prototype for queens (8 times at $n = 12$), and the ratio grows with $n$.

## S4.6. Checks of the new terms: the full list

1. All known terms $a(1), \dots, a(22)$ are reproduced.
2. The partial sums over the triples "number of pieces above the main diagonal, sum of their
   displacements, whether there is a piece on the main diagonal" for $n \le 12$ coincide with an
   independent enumeration of all placements (`a099152/brute_sums.c`).
3. The first version of the program (without splitting buckets), the working version, and the working
   version with buckets split into 8 parts and a threshold of 2000 records give identical partial
   sums for $n \le 17$.
4. A check modulo 4. The symmetries of the problem are the transposition $T$, the rotation by 180°
   and their product (which preserves every diagonal, so only the anti-diagonal is fixed by it).
   Hence $a(n) \equiv \mathrm{fix}_T + \mathrm{fix}_R - 1 \pmod 4$, where $\mathrm{fix}_T$ and
   $\mathrm{fix}_R$ are the numbers of placements symmetric under $T$ and under the rotation. They
   are counted by a separate program (`a099152/sym_mod4.c`). The formula agrees with all known terms
   ($n$ from 1 to 22). For $n = 23$: $\mathrm{fix}_T = 4{,}815{,}002{,}197$,
   $\mathrm{fix}_R = 861{,}237{,}693$, hence $a(23) \equiv 1 \pmod 4$, as obtained; the symmetric
   placements were counted while the value of $a(23)$ was not yet known. For $n = 24$ (the author's
   server): $\mathrm{fix}_T = 2{,}430{,}145{,}085$, $\mathrm{fix}_R = 9{,}106{,}121{,}793$, hence
   $a(24) \equiv 1 \pmod 4$, as obtained. In the recheck of 20 December 2026 both counts, for $n = 23$
   and for $n = 24$, were repeated and gave the same numbers.
5. A recount of $a(23)$ with the build that does not use the symmetry (all states are stored, twice
   as many; the `-DNOSYM` switch) gave the same value and the same 290 partial sums.
6. A recount of $a(23)$ with the same program on the author's server (8 threads, 16 bucket parts)
   gave the same value, the same number of states ($3{,}111{,}473{,}537$), the same largest bucket
   and the same 290 partial sums: the result files agree line by line. This checks reproducibility on
   another machine; it is not an independent recount.
7. *A separately written program.* At the author's request, an agent of Meta AI wrote its own program
   of the same method (`a099152/recount_meta_ai/sqcount_indep.c`) and ran it on its own virtual machine
   for $n = 21$, 22 and 23; the logs are in the same folder. The program is built differently: the
   states are kept in sorted arrays and merged rather than kept in hash tables; the symmetry is not
   used, so there are about twice as many states; the cut by the displacement sum and the checkpoints
   are its own. The values $a(21)$, $a(22)$ and $a(23)$ agree with the known ones, and all 252 partial
   sums for $n = 22$ and all 290 for $n = 23$ agree with ours. The logs were produced by this program:
   for $n \le 17$ it gives the known terms, our run for $n = 22$ reproduced its log in every number,
   and for $n = 23$ we reproduced the first 20 of the 22 layers (up to $935{,}587{,}281$ states). We
   did not repeat the last two layers and the final join for $n = 23$: they need about 75 GB of disk.
   The comparison is `a099152/recount_meta_ai/compare.py`. On 20 December 2026 the Meta AI agent sent a
   computation of $a(24)$ with the same program (a variant with less memory and checkpoints per
   bucket, `a099152/recount_meta_ai/a24/`): the same value, and all 328 partial sums agree with ours
   (`a24/compare24.py`). We checked this variant for $n = 12$, 16, 18 and 20; we did not repeat its run
   for $n = 24$.
8. For $n = 24$ the first rounds ($s$ from 78 to 81) of the computation on the author's server and of
   the cloud run gave the same numbers of states and the same largest bucket.
9. The forecast committed before the run (`a099152/PREDICTIONS.md`): the ratio
   $a(23)/a(22) = 15.08 \pm 0.02$ (the ratios of consecutive terms grow almost linearly, in steps of
   about $0.655$). Obtained: $15.0824$. The step $0.655$ coincides with the rate $\rho$ of the
   preprint of Oakwood (2026), which we did not know of when the forecast was written.
10. The forecasts for $a(24)$ committed before the result was obtained: the ratio
   $a(24)/a(23) = 15.74 \pm 0.04$ (18 December 2026) and, from the rate $\rho$, between $15.7369$
   and $15.7383$ (19 December 2026). Obtained: $15.73770$; both forecasts held.
11. A repeated run for $a(24)$ with the same program (20 December 2026) on the cloud machine where the
   recheck of the work was done: the program was built from a clean copy of the archive, 2 threads, 32
   bucket parts instead of 16; the run took 87 min (other checks were running on the machine). It gave
   the same value, the same number of states
   (7,201,186,222) and the same largest bucket; the numbers of states per round agree with the log of
   the first computation, and the partial sums of the rounds $s$ from 78 to 81 agree with those saved
   earlier. All 328 partial sums are in `a099152/results/result_24.txt`. This checks reproducibility on
   another machine; it is not an independent recount.

The value of $a(23)$ is supported by checks 1–7 and 9, and the value of $a(24)$ by checks 1–4, 8, 10
and 11 and also by check 7; there was no recount of $a(24)$ without the symmetry. There is no
recount by another method yet.

# S5. Measurements on random boards: details

## S5.1. From the rook to the queen by directions: the full table

Table S12 is the full version of Table 2 of the paper.

| piece | input | worst case | invisible among unsolvable | median backtracking steps |
|:----------------|:----------------|:--------------------------|:----------------------|:----------------------|
| rooks | blocked squares | P | 0% | at most 35 (maximum) |
| one diagonal | blocked squares | NP-complete (Theorem 2) | 3–10% | no growth up to $n = 40$ |
| part of the second diagonal (share $q$) | blocked squares | NP-complete | at $n = 20$: 3, 13, 43, 46 and 87% for $q = 0$, $0.25$, $0.5$, $0.75$ and 1 (over the whole grid of $p$: 2, 7, 14, 18 and 33%) | grows with $q$ |
| queens | blocked squares | NP-complete (Gent et al.) | 90–93% for $n$ from 40 to 56 | 49,501 at $n = 40$; 1,077,866 at $n = 56$ |
| one diagonal | excluded diagonals, whole board | open; in P if the conjecture of Section 3.4 of the paper holds | 26–31% | 43,607 at $n = 16$ |
| queens | excluded diagonals, whole board | NP-complete with prescribed sets of rows and columns (Gent et al.); the whole board is not addressed in the source | 61–78% | 393 at $n = 12$; 6010 at $n = 16$; 193,943 at $n = 20$ |
| torus, one diagonal (obligatory) | blocked squares | open | from 6 to 34% for $n$ from 11 to 23 | from 11 to 85 |
| torus, queens | blocked squares | open (Brunner et al., 2025) | 65–100% | from 46 to 13,749 for $n$ from 13 to 23 |

: **Table S12.** Random instances at the threshold: from the rook to the queen by diagonal directions.

## S5.2. Method and all series

**Method.** For each piece and kind of input, random instances were generated near the threshold
(about half have a solution). For each instance: the answer (CaDiCaL 1.5.3; if its limit was
exhausted, backtracking, then CP-SAT), the local check (a line with no allowed square or with one),
counting (a linear program), the check modulo 2, and the number of steps of backtracking without
memory. Predictions were committed before the runs; those that failed are listed in
`random_boards/LADDER.md`. There were 40–100 instances per point. Unlike the generators of Gent and
co-authors (2017, Section 5), which keep at least four free squares in every row and column, ours do
not reject empty or nearly empty lines: these are caught by the local check. CaDiCaL conflict counts
depend on the encoding of the at-most-one constraints; we use the pairwise encoding (for every line,
one clause for every pair of its squares).

For rooks the counting check is exact: this is a classical fact — all vertices of the bipartite
perfect matching polytope are integral (the constraint matrix is totally unimodular). The
implementation was checked against this fact on 3300 instances, with no discrepancy.

**On Table S12.** The share of invisible instances is counted over the two grid points nearest to the
threshold. The position of the threshold for queens is known: in Gent and co-authors (2017,
Section 5.2) the transition lies at $\kappa \approx 0.97$, that is, at about $6.5 \cdot n^{0.03}$
free squares per row ($n$ up to 60). With excluded diagonals and one diagonal, CaDiCaL needs up to
775 thousand conflicts on some instances, while counting refutes most unsolvable instances at once
(185 of 218 at $n = 12$, 127 of 170 at $n = 16$). This is the known gap between resolution and
counting arguments: the pigeonhole principle needs exponential resolution refutations, while cutting
planes refute it in polynomial time (Buss, Nordström, 2021). The criterion derived from the
conjecture on binary X-rays was checked on 2400 instances at $n = 12$, 16 and 20.

**On Table 3 of the paper.** The share of allowed squares $p$ varied from $0.10$ to $0.60$ in steps of $0.025$;
100 instances per point, 142,800 in total (`random_boards/ladder3.py`; the predictions committed before the
run are in `random_boards/PREDICTIONS3.md`, the full table in `random_boards/range_table.md`). All answers were
obtained by CaDiCaL within its limit. The threshold is the share of allowed squares at which half of
the instances are solvable; invisible instances are counted at the grid point nearest to the
threshold. A median number of backtracking steps equal to $n$ means that a solution was found without
backtracking; a value below $n$ means that at this grid point more than half of the instances are
unsolvable and the search detects this at once. At $h = 1$ the threshold moves by at most $0.02$ (by
$0.021$ at $n = 12$). The share of invisible instances for all sizes is given in Table S13.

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

: **Table S13.** Two diagonals: the share of invisible instances among unsolvable ones at the threshold, %.

**Predictions.** The predictions about monotonicity of the threshold, the small rise with one
diagonal, the growth of backtracking and the exactness of counting for rooks held. Specific ones
failed: at $n = 24$ the threshold for two diagonals rose by $0.103$ (at least $0.12$ was expected),
and at $n = 20$ the midpoint of the rise fell at $h = 8$ (3–6 was expected); at $n = 12$ the shift of
the threshold at the first step is $0.021$ (at most $0.02$ was expected); with one diagonal of full
range at $n = 20$, 13% of the instances are invisible (at most 8% was expected). The comparison is in
`random_boards/range_eval.txt`.

# S6. Armies of rooks and bishops: counts and random boards

## S6.1. The number of armies on the empty board

Let $M(n, b)$ be the number of armies of $n - b$ rooks and $b$ bishops on the empty $n \times n$
board: $n$ pieces in total, as in the queens problem. At the edges these are known numbers:
$M(n, 0) = n!$, and $M(n, n)$ is the number of placements of $n$ bishops (OEIS A002465). We counted
the armies of all compositions $(r, b)$, split by the colours of the bishops, for $n \le 11$
(Section S6.4). For the $8 \times 8$ board:
$$\begin{gathered} M(8, b) = 40{,}320,\ \ 88{,}488,\ \ 294{,}296,\ \ 1{,}001{,}736,\ \ 2{,}938{,}536, \\ 7{,}107{,}240,\ \ 14{,}086{,}608,\ \ 22{,}084{,}888,\ \ 22{,}522{,}960 \end{gathered}$$
for $b = 0, 1, \dots, 8$. The dependence on the composition for $n$ from 5 to 11 is shown in Fig. S2.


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


The share $M(n, 1)/(n \cdot n!)$ is the probability that a randomly chosen rook of a random placement
is alone on its diagonals. For $n$ from 6 to 11 it stays near $0.274$; it equals $0.27114$ for
$n = 100$ and $0.27072$ for $n = 1000$; the difference from the limit decreases as $0.048/n$. The
proof is standard (Appendix D.3 of the paper); we did not check the novelty of the proposition beyond the general
search.

Four rooks and nine bishops fit on the $8 \times 8$ board (there are 56 such armies), and the product
$r \cdot b$ never exceeds 36. In the problem of Jelliss (2005) on the largest product of the numbers
of pieces of two kinds, the result given for rooks and bishops is $5 \times 7 = 35$ (S. Ylikarjula),
as the best one found; checked against the page of the journal. A short search gave no later results
on this problem; we do not claim that the number 36 is new.

The counting program enumerates the placements of the rooks and counts the bishops for each of them.
Most of the work goes into the compositions with about half rooks, and the least into the edges
(Section S6.4): this method has the same hill as the worst case.

![**Fig. S2.** The number of armies of $n$ pieces on the empty $n \times n$ board as a function of the number of bishops, divided by $n!$ (the number of placements of rooks only). Left: bishops; right: semi-bishops (Section S6.3). The scale is logarithmic.](figures/figS2-army-counts-en.pdf){width=100%}

## S6.2. Random boards

The experiment is arranged as in Section 4 of the paper. A square of the board is open with probability $p$;
$n - b$ rooks and $b$ bishops must be placed; $n = 12$, 16, 20 and 24, nine compositions from rooks
only to bishops only, $47{,}430$ boards in total. For every board the exact answer was found and two
cheap checks were applied. The *separate check* asks whether the rooks fit without the bishops and
the bishops without the rooks (two matchings). *Counting* is a linear program in which pieces may be
placed "in fractions". A board is *invisible* if there is no army and both checks pass it. The results
are shown in Fig. S3, the numbers are in Section S6.5.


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
   unsolvable boards are invisible (Table S12).
4. **The solver finds the middle the hardest.** The median number of conflicts of CaDiCaL on the
   boards that passed both checks is, for $n = 24$, 320 for rooks only, 6574 for the half-and-half
   composition and 65 for bishops only. For the half-and-half composition it grows by a factor of
   $2.5$–$3.6$ per four squares of the side: 233, 743, 2651 and 6574 for $n = 12$, 16, 20 and 24; on
   the additional boards with $n = 28$ and 32 it is $25{,}687$ and $36{,}393$. But this is a
   difficulty for a resolution solver, not for the problem. The solver CP-SAT, which reasons with
   counting (a linear relaxation), finds the answer for the same boards in 10–79 conflicts (the
   medians for $n$ from 12 to 32) and in less than a second. The same is known for rooks
   (Section S5.2).

These are measurements on small boards, not a statement about hardness: the boards near the threshold
are sparse (for $n = 24$ and the half-and-half composition about 46 squares of 576 are open), and the number
of conflicts depends on the solver and on the encoding.

![**Fig. S3.** Armies on random boards. Left: the threshold (the share of open squares at which half of the boards have an army); centre: the share of invisible boards among the unsolvable ones near the threshold; right: the median number of conflicts of the SAT solver on the boards that passed both checks (logarithmic scale; a zero median is shown as 1). Horizontal axis: the share of bishops in an army of $n$ pieces.](figures/figS3-army-random-en.pdf){width=100%}

## S6.3. Semi-bishops and a short diagonal

Like the rook in Sections 3–6 of the paper, the bishop can be weakened in two ways.

A **semi-bishop** attacks along the diagonals of one direction. Theorem 5 remains true for it: the
construction uses only one diagonal direction of the bishops. We counted the armies with semi-bishops
for $n \le 10$ (Fig. S2, right; Section S6.4). At the edge $b = n$ this gives the OEIS sequence A187235
(the number of placements of $n$ semi-bishops), and all its terms up to $n = 10$ agree with ours.
There are more armies with semi-bishops than with bishops: for $n = 10$, twice as many with one
bishop and 49 times as many with nine. On random boards the hill for semi-bishops is lower: for the
half-and-half composition $2.5$–$7.5$% of the unsolvable boards are invisible instead of 20–29%, and the
median number of conflicts of CaDiCaL for $n = 24$ is 617 instead of 6574 (Section S6.5). As
with queens (Section 4 of the paper), noticeable difficulty on random boards is tied to the second diagonal direction.

A **bishop of range $h$** attacks along a diagonal no farther than $h$ squares. For such bishops we
counted the armies of $n$ pieces for $n \le 8$ (Section S6.4). On the $8 \times 8$ board there are 17
times more armies of four rooks and four bishops of range 1 than with ordinary bishops
($50{,}121{,}686$ against $2{,}938{,}536$), and 45 times more armies of eight bishops. We did not study
the complexity of Problem A for bishops of bounded range.

## S6.4. Counting programs and tables

**Method and checks.** The program `armies/count/armies.c` enumerates the placements of the rooks and
for each of them counts the bishops on the free squares separately by colour: bishops of different
colours do not attack each other, so their numbers are multiplied. The number of bishops of one
colour is counted by dynamic programming over the diagonals of one direction with a mask of the
occupied diagonals of the other. The armies of all compositions $(r, b)$, split by colour, were
counted for $n \le 11$. Checks: an independent square-by-square search (`brute.c`) gave the same
tables in full for $n \le 8$ (319 numbers for $n = 8$); rooks only give $\binom{n}{r}^2 r!$; bishops
only give OEIS A002465 ($n$ bishops, $n \le 11$), and bishops on white squares only give OEIS A274106;
for even $n$ the splits by colour are symmetric. The numbers of armies of $n$ pieces are given in
Table S14.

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

: **Table S14.** The number of armies of $n - b$ rooks and $b$ bishops on the empty $n \times n$ board.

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
are given in Table S15.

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

: **Table S15.** The number of armies of $n - b$ rooks and $b$ semi-bishops on the empty $n \times n$ board.

**Bishops of bounded range.** The numbers of Table S16 were obtained by a square-by-square search
(`armies/count/brute_range.c`); at full range they agree with Tables S14 and S15, and they do not
increase as the range grows. For $h = 1$ and $b = 8$ there are no rooks, and a bishop of range 1 is a
fers (a semi-bishop is a semi-fers); both numbers agree with the tables of Kotesovec (2013,
pp.\ 422–423; OEIS A201861 and A244288).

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

: **Table S16.** The $8 \times 8$ board: the number of armies of $8 - b$ rooks and $b$ bishops of range $h$ (bishops attack along both diagonal directions, semi-bishops along one).

## S6.5. Random boards: method and tables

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
results for all sizes are in Table S17, the comparison of bishops and semi-bishops for $n = 24$ in
Table S18.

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

: **Table S17.** Armies of $n - b$ rooks and $b$ bishops on random boards: the threshold $p^*$ and the share of invisible boards among the unsolvable ones near the threshold ("inv.").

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

: **Table S18.** Random $24 \times 24$ boards, bishops and semi-bishops: the threshold, the share of invisible boards among the unsolvable ones and the median number of conflicts of CaDiCaL on the boards that passed both checks.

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

# S7. Literature review

## S7.1. Results closest to Theorem 4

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
  (Section S7.4).

The settings of these papers differ from ours: they have regions, walls, holes or arbitrary line
sums. The case "one piece in every row and column, some squares blocked, a short diagonal" is not
singled out in them. A detailed comparison and the level at which each source was checked are in
Section S7.4.

## S7.2. What is known about problems on the board

Table S19 collects the known results on the complexity of placement problems.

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

: **Table S19.** Known results on the complexity of placement problems.

## S7.3. Theorems 2 and 3

The statement of Theorem 3 about Problem E is known in other terms (Brunetti et al., 2008,
Theorem 1; Hulett, Will, Woeginger, 2008). We did not find Theorem 2 and the statement of Theorem 3
about Problem C in the literature (check of 18 December 2026: 73 queries and 66 papers citing Gent
and co-authors); this does not prove that no such results exist. Gent and co-authors consider queens
only, and their constructions use both diagonal directions: sum-diagonals link the gadgets,
difference-diagonals are excluded inside the clause gadget. The reduction there goes from restricted
1-in-3-SAT through a problem with excluded diagonals of both directions and prescribed sets of rows
and columns (their Problem 4); the four steps of the chain (Theorems 36, 23, 19, 13) preserve the
number of solutions.

## S7.4. Theorem 4 and Proposition 2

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
Appendix B.2 of the paper; it is also a standard application of the local lemma for permutations. We regard only
the explicit constants and the data of the exhaustive search as new. For queens of full range the
completion problem has been studied separately (Glock, Munhá Correia, Sudakov, 2022).

## S7.5. The numbers $T(n, h)$

Numbers of placements on the empty board for a rook with an added short move are collected by
Kotesovec (2013, Section 12.1, pp.\ 622–648) and in the OEIS; the book also gives the general rule for
their limit (Section S3.2). The piece of range 2 with two diagonals appeared in the OEIS in
September 2026 as a counting problem (A396796); the entry has no formula, no asymptotics and nothing
about complexity. The generalisation of Hertzsprung's problem by Claesson (2022) concerns adjacent
positions and does not extend to distances greater than one (according to the abstract). We did not
find the observation about the range at which 90% of the effect of the diagonal is reached in the
literature; its explanation by counting pairs (Section 5 of the paper) is elementary.

## S7.6. The growth rate of A099152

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
only $a(4)$. We did not verify the theorem; Section S4.4 shows only that the known terms and the new
terms agree with it.

A literature search does not prove that no such results exist.

## S7.7. Armies of rooks and bishops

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
  the same split by colour as ours. The book of Kotesovec (2013) places only pieces of one kind (a
  composite piece also counts as one kind); it has no placements of different pieces on one board. In
  the theory of
  Chaiken, Hanusa and Zaslavsky (2014), the number of placements of $q$ identical pieces for a fixed
  $q$ is a quasipolynomial in $n$; pieces with different moves are named as a direction for the
  future (Section 7.4 of the preprint).

In the literature we found, mixed armies occur only as problems about the largest number of pieces.
The search of the OEIS by the terms of the sequences $M(n, 1)$, $M(n, 2)$ and of the number of all
armies has not been made: automated search by terms is closed on the site. A search does not prove
that no such results exist.

# S8. Further open questions

These are the questions that did not go into Section 9 of the paper, and detailed versions of questions 4 and 6.

1. **The toroidal board** with one obligatory diagonal and blocked squares (a transversal of the
   cyclic Latin square through allowed cells). We found no complexity results; only combinatorial
   theorems on completing short partial transversals are known (Kuhl, McGinn, Schroeder, 2021).
2. **The size of the board.** How far can the board in Theorems 2 and 3 be shrunk, and how many
   pieces must be pre-placed for completion to stay hard? For queens, for all sufficiently large $n$
   any $n/60$ mutually non-attacking pieces can be completed, while some sets of about $n/4$ pieces
   cannot (Glock, Munhá Correia, Sudakov, 2022).
3. **Literature on the whole board.** Are the whole-board statements (blocked squares, completion)
   in the literature? The sub-board problem is known (Section 3.2 of the paper). Sources behind paywalls have not
   been examined, first of all the original of Hulett, Will, Woeginger (2008).
4. **Queens: excluded diagonals on the whole board.** Gent and co-authors prove NP-completeness only
   with prescribed sets of rows and columns. For the whole board, which their generator of hard
   instances uses, we do not know the complexity.
5. **The numbers $T(n, h)$.** Is there a formula or a recurrence for a fixed $h \ge 2$, and what are
   the corrections to the limit of Proposition 3? A search for short recurrences with polynomial
   coefficients in the available terms for $h = 2$ and $h = 3$ found nothing
   (`range_counts/guess_recurrence.py`); there are not enough terms for long recurrences. For a range that
   grows with the board: does the limit $\Phi(\alpha)$ of $\ln(n!/T(n, \alpha n))/n$ exist, and what
   is it? Only its values at $\alpha = 1$ are known: $0.944$ for queens (Simkin, 2023; the digits are
   from Nobel, Agrawal, Boyd, 2023) and, by the preprint of Oakwood (2026), $0.422$ for semi-queens. Counting pairs gives the approximation
   $(1 - (1 - \alpha)^3)/3$ per direction; for $n$ from 9 to 14 it correctly predicts the range that
   gives 90% of the effect of one diagonal.
6. **Armies: the worst case.** What is the complexity of the completion of an army? In the
   construction of Theorem 5 the rooks are few and the bishops are many; is the problem hard when
   the bishops are few, and at what growth rate of the smaller of the numbers $r$ and $b$ does the
   hardness appear? For $\min(r, b) = O(\log n)$ the algorithm of Proposition 4 is
   quasi-polynomial. Armies with bishops of bounded range have not been studied either.
7. **Armies: counting.** Is it true for all $n \ge 2$ that an army has at most $2n - 2$ pieces
   (checked for $n \le 11$)? Are there formulas for $M(n, b)$ with $b \ge 2$, and why, from $n = 9$
   on, does the composition of one rook and $n - 1$ bishops give more placements than bishops only?
   The sequences of Section S6.1 have not been searched for in the OEIS by their terms.
8. **Armies: random boards.** Why does a placement of $n$ rooks on a random board almost always
   allow one of the rooks to be replaced by a bishop? Are mixed compositions hard on larger boards
   for solvers that reason with counting? For $n \le 32$ the median number of conflicts of CP-SAT
   grows slowly: from 10 to 79.

# References

::: refs
- Alpers A., Gritzmann P. Reconstructing binary matrices under window constraints from their row and column sums. Fundamenta Informaticae 155(4), 2017. arXiv:1702.06121.
- Alpert H., Roldán É. Art gallery problem with rook and queen vision. Graphs and Combinatorics 37(2), 2021. arXiv:1810.10961 (according to the abstract).
- Bell J., Stevens B. A survey of known results and research areas for n-queens. Discrete Mathematics 309(1), 2009, 1–31.
- Bernhardsson B. Explicit solutions to the N-queens problem for all N. ACM SIGART Bulletin 2(2), 1991, 7.
- Bowtell C., Keevash P. The n-queens problem. arXiv:2109.08083, 2021.
- Brunetti S., Costa M.-C., Frosini A., Jarray F., Picouleau C. Reconstruction of binary matrices under adjacency constraints. In: Advances in Discrete Tomography and Its Applications, Birkhäuser, 2007, 125–150 (according to the abstract).
- Brunetti S., Del Lungo A., Gritzmann P., de Vries S. On the reconstruction of binary and permutation matrices under (binary) tomographic constraints. Theoretical Computer Science 406(1–2), 2008, 63–71.
- Brunner J., Demaine E. D., Gomez T., Hecher M., Zhang M. (MIT Hardness Group). ETH lower bounds for n-queens: time waits for nobody. IWOCA 2025, LNCS 15885, 287–301.
- Buss S., Nordström J. Proof complexity and SAT solving. In: Handbook of Satisfiability, 2nd ed., 2021.
- Cavenagh N. J., Wanless I. M. On the number of transversals in Cayley tables of cyclic groups. Discrete Applied Mathematics 158, 2010, 136–146.
- Chaiken S., Hanusa C. R. H., Zaslavsky T. A $q$-queens problem. I. General theory. Electronic Journal of Combinatorics 21(3), 2014, #P3.33. arXiv:1303.1879 (from the text of the preprint, in part).
- Chatham D. Arrangements of mutually non-attacking chess pieces of mixed type. Recreational Mathematics Magazine 11(18), 2024, 1–16 (from the abstract).
- Cherepanov S. ColorSplit: counting n-queens solutions by splitting the board into colors. Zenodo, 2026. doi:10.5281/zenodo.23901119.
- Claesson A. From Hertzsprung's problem to pattern-rewriting systems. Algebraic Combinatorics 5(6), 2022, 1257–1277 (according to the abstract).
- Costa M.-C., Jarray F., Picouleau C. Reconstruction of binary matrices under adjacency constraints. Electronic Notes in Discrete Mathematics 20, 2005, 281–297 (according to the abstract).
- Coulson M., Perarnau G. Rainbow matchings in Dirac bipartite graphs. arXiv:1711.02916, 2017.
- Frosini A., Picouleau C., Rinaldi S. Reconstructing binary matrices with neighborhood constraints: an NP-hard problem. In: Discrete Geometry for Computer Imagery (DGCI 2008), LNCS 4992, 2008, 392–400.
- Gardner R. J., Gritzmann P., Prangenberg D. On the computational complexity of reconstructing lattice sets from their X-rays. Discrete Mathematics 202, 1999, 45–71.
- Gent I. P., Jefferson C., Nightingale P. Complexity of n-Queens Completion. Journal of Artificial Intelligence Research 59, 2017, 815–848.
- Glock S., Munhá Correia D., Sudakov B. The n-queens completion problem. Research in the Mathematical Sciences 9(3), 2022, article 41.
- Hoffman E. J., Loessi J. C., Moore R. C. Constructions for the solution of the m queens problem. Mathematics Magazine 42(2), 1969, 66–72.
- Hulett H., Will T. G., Woeginger G. J. Multigraph realizations of degree sequences: maximization is easy, minimization is hard. Operations Research Letters 36(5), 2008, 594–596 (after secondary sources).
- Jelliss G. P. Chess-piece arrangement problems, part 4: Multiple unguard arrangements. The Games and Puzzles Journal 39, May–June 2005 (online, mayhematics.com/j/gpj39.htm).
- Kaplansky I. Symbolic solution of certain problems in permutations. Bulletin of the American Mathematical Society 50, 1944, 906–914 (from secondary sources).
- Kotesovec V. Non-attacking chess pieces (chess and mathematics), 6th ed., 2013 (file revised in 2016), 795 pp. The author's electronic book, www.kotesovec.cz.
- Kuhl J., McGinn D., Schroeder M. W. Completing partial transversals of Cayley tables of Abelian groups. Electronic Journal of Combinatorics 28(3), 2021, #P3.60.
- Langlois-Rémillard A., Müßig M. Maximum independent queen set on polyominoes is NP-complete. arXiv:2607.24668, 2026.
- Manurangsi P., Segal-Halevi E., Suksompong W. On maximum bipartite matching with separation. arXiv:2303.02283, 2023 (according to the abstract).
- Martin B. On the complexity of a derivative chess problem. arXiv:cs/0701049, 2007.
- Minevich I., Cunningham G., Karan K. A., Gyllinsky J. V. Parks: a doubly infinite family of NP-complete puzzles and generalizations of A002464. arXiv:2411.02251, 2024.
- Nagy G. Non attacking chess pieces. IBM Research, Ponder This Challenge, August 2003 (the page of the problem: research.ibm.com/blog/ponder-this-august-2003).
- Nobel P., Agrawal A., Boyd S. Computing tighter bounds on the n-queens constant via Newton's method. Optimization Letters 17, 2023, 1229–1240. arXiv:2112.03336 (from the abstract and the introduction).
- Oakwood J. The exponential growth rate of semi-queens on an ordinary board. certXiv:2612.00063, version 1, 12 December 2026 (a preprint produced with the help of AI; not refereed).
- OEIS Foundation. The On-Line Encyclopedia of Integer Sequences, sequences A000170, A000255, A002464, A002465, A099152, A110128, A117574, A187235, A189281–A189284, A201861, A244288, A250000, A274106, A333706, A378590, A396796. oeis.org (accessed 18–20 December 2026).
- Pauls. Das Maximalproblem der Damen auf dem Schachbrete. Deutsche Schachzeitung 29, 1874, 129–134, 257–267 (cited after Bell, Stevens, 2009).
- Piece of DIY. The semi-queen constant. pieceofdiy.com/queens/lab/semi_queen_constant.html, 3 October 2026, updated 16 October 2026 (a web page; a numerical estimate).
- Pratt K. Closed-form expressions for the n-queens problem and related problems. arXiv:1609.09585, 2016.
- Santos E. G. Counting nonattacking chess piece placements: bishops and anassas. Journal of Integer Sequences 28, 2025, article 25.8.6. arXiv:2411.16492 (in part).
- Simkin M. The number of n-queens configurations. Advances in Mathematics 427, 2023, article 109127.
- Spahn G., Zeilberger D. Counting permutations where the difference between entries located r places apart can never be s (for any given positive integers r and s). Enumerative Combinatorics and Applications 3(2), 2023, article S2R10. arXiv:2211.02550 (according to the abstract).
- Tauraso R. The dinner table problem: the rectangular case. Integers 6, 2006, article A11. arXiv:math/0507293 (according to the OEIS entry A110128).
- Valiant L. G. The complexity of computing the permanent. Theoretical Computer Science 8(2), 1979, 189–201.
- Wanless I. M. Transversals in latin squares: a survey. In: Surveys in Combinatorics 2011, Cambridge University Press, 2011, 403–437.
:::
