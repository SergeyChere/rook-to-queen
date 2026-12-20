# Queens between P and NP-completeness: literature review, step 1 (18 Dec 2026)

> **Corrections of 18 Dec 2026.** This review was written before the full literature check. Part of its wording
> was refined or corrected: the list is at the end of this file (the section "Corrections after the full
> literature check"), the reasons are in the report `literature_check.md`. The main text below is left as it
> was, so that the history of the check is kept; where they differ, the correction is right.
>
> Translated into English on 20 Dec 2026; the Russian original is in the git history of this file.


The author's decision (18 Dec): the paper narrows to one problem, queens. The aim: find and prove the boundary
at which the queens problem becomes NP-complete. Three paths: (1) from easy to hard, from a simple graph to
queens; (2) rooks → rooks with one diagonal → queens; (3) from hard to easy: queens as an array of quadruples
(row, column, two diagonals), then a graph, then a proof. Local and global checks and other problems come later.

Statuses: "text": the paper was opened and read as retold by the reading tool, not checked word for word;
"abstract": only the abstract or an excerpt; "from memory": not checked by a search.

## 1. What is known

| variant of the problem | complexity | source | status |
|---|---|---|---|
| Is there a placement of n queens | P: the answer is "yes" for n ≥ 4; NP-hard only if P = NP | Gent, Jefferson, Nightingale, JAIR 59 (2017), introduction | text |
| Find one placement | an explicit formula for all n, time O(n) | Hoffman, Loessi, Moore (1969); Bernhardsson (1991) | abstract |
| The number of placements Q(n) | no formula; asymptotics Q(n)^(1/n)/n → e^(−α), 1.94 < α < 1.9449 | Simkin (arXiv 2107.13460); lower bound Luria, Simkin (2021) | abstract |
| Completion (some queens already stand) | NP-complete and #P-complete (Theorem 37) | Gent et al., 2017 | text |
| Blocked squares (Blocked n-Queens) | NP-complete and #P-complete (Corollary 38) | ibid. | text |
| Excluded diagonals (both directions) | NP-complete and #P-complete (an intermediate problem of the reduction) | ibid. | text |
| Up to n/60 placed queens | can always be completed; there are sets of about n/4 that cannot be completed | Glock, Munhá Correia, Sudakov (2022) | abstract |
| Queens with squares that stop attacks | NP-complete (another problem: the solutions need not be placements of queens) | Martin, arXiv cs/0701049 (2007) | abstract |
| The largest number of queens on a polyomino | NP-complete | Langlois-Rémillard, Müßig, arXiv 2607.24668 | abstract |
| Rooks with blocked squares: is there a placement | P (perfect matching) | classical | — |
| Rooks with blocked squares: the number of placements | #P-complete (permanent) | Valiant (1979) | from memory |
| Rooks and one diagonal on the torus (semi-queens) without bans | the number of placements = the number of transversals of a cyclic Latin square; for even n there are none | Wanless (survey of transversals, 2007); Eberhard, Manners, Mrazović (asymptotics) | abstract |
| **Rooks and one diagonal with blocked squares or with completion** | **not found** | — | — |
| **The same on the torus** (a transversal of a cyclic Latin square over the allowed squares) | **not found** | — | — |

Close results for one diagonal (they do not settle the question, because we have a special colouring "colour =
diagonal r − c"): Itai, Rodeh, Tanimoto (1978): matching with constraints on pairs of edges is NP-complete; Zaker
(2007): a transversal in a partial Latin square with two squares in a row is NP-complete; Le, Pfender (2014): a
rainbow matching is hard already on paths.

## 2. What follows from this

1. The ordinary problem "is there a placement of n queens" cannot be NP-complete if P ≠ NP: the input is one
   number n, and the answer is known. Gent and coauthors note that it is often wrongly called NP-hard. So
   NP-completeness is possible only for variants whose input contains something more: queens already placed,
   blocked squares, excluded diagonals.
2. For queens with two diagonals the NP-completeness of such variants is proved (2017).
3. The open boundary is **one diagonal**:

| rung | in permutations σ | with bans: is there a placement | with bans: the number of placements |
|---|---|---|---|
| rooks | any permutation | P | #P-complete |
| rooks + one diagonal | σ(i) − i all distinct | **unknown** | #P-hard (already for rooks) |
| queens | σ(i) − i and σ(i) + i all distinct | NP-complete | #P-complete |

   An interesting detail: for counting, the difficulty appears already for rooks; for the question "is there",
   not before one diagonal. The two questions have different boundaries.
4. Our measurements (the second passes, `queens/LADDER.md`) point to a difficulty of one diagonal with excluded
   diagonals; this is not a proof.

## 3. The author's three paths in terms of the problem

**Path 1 (from a simple graph to queens).** A chain: exact cover with short candidates (P) → … → queens with bans
(NP-complete). Done: the chains by degrees and with conflict pairs (`chains/P_TO_NP.md`). Needed: build a chain
that ends exactly at queens and find the step where NP-completeness first appears.

**Path 2 (rooks → one diagonal → queens).** The main theorem of the paper, which has to be either proved or
refuted:

> Rooks with one diagonal and blocked squares (or with completion): NP-complete? Or polynomial?

Possible moves: (a) take the chain of reductions of Gent and coauthors (from restricted 1-in-3-SAT through
excluded diagonals) and see where in the gadgets the second diagonal is needed; (b) reduce from the problem of
Itai–Rodeh–Tanimoto or from a transversal in a partial Latin square, encoding the symbols by diagonals; (c) if no
reduction works, look for a polynomial algorithm (the structure "colour = r − c" is special). Every gadget is
checked by code on small boards.

**Path 3 (queens → quadruples → graph).** A queen on the square (r, c) is a quadruple (r, c, r − c, r + c); the
problem is to choose n quadruples with no coincidence in any coordinate (USP for d = 4, Section 4.2 of the
current paper). Translating into a graph proves only "not harder"; for NP-completeness a reduction in the other
direction is needed. What can be done here: describe how the queens graph differs from the general USP graph for
d = 4 (where NP-completeness is known) and which properties are lost on the way to rooks; this is exactly where
path 3 meets path 2.

## 4. Queries of this step

1. `n-queens problem survey Bell Stevens 2009 complexity results`
2. `explicit solutions n-queens all n Bernhardsson 1991 Hoffman Loessi Moore 1969 constructive`
3. `Simkin number of n-queens configurations asymptotic 2021`
4. `queens graph independent set NP-complete subgraph of queens graph induced; "queen graph" complexity domination`
5. `Martin 2007 n-queens generalisation NP-complete squares that block attacks`
6. `"semi-queens" OR "semiqueens" blocked squares completion NP-complete transversal partial cyclic Latin square` (extended search)
7. The queries of the second pass of milestone 1 about Gent et al., Itai–Rodeh–Tanimoto, Zaker, Le–Pfender (`chains/AUDIT.md`, A3).

## 5. What next in the review

- Read in full: Gent et al. 2017 (the chain of reductions, Theorems 13, 19, 23, 36, 37: where exactly the second
  diagonal is needed); the survey of Bell, Stevens (2009); Martin (2007).
- A search on transversals and Latin squares with blocked squares ("avoiding arrays", "transversal in partial
  cyclic Latin square", "orthomorphism completion").
- A search on permutations with forbidden differences ("permutation with distinct differences forbidden
  positions complexity").

## Corrections after the full literature check (18 Dec 2026)

The source is Section 6 of the report `literature_check.md`. The column "before" has the wording of this review,
the column "should become" the corrected one. The line numbers refer to the Russian original of this file
without the note at the top.

**Table 7. Corrections of the review `RESEARCH_1.md`**

| No. | lines | before | should become |
|---|---|---|---|
| R1.1 | 9–10 | three statuses: "text", "abstract", "from memory" | add "in person" (the full text was read directly, the numbers of theorems and pages were checked) and "secondary" (the statement is taken from another work) |
| R1.2 | 16 | "P: the answer is "yes" for n ≥ 4; NP-hard only if P = NP"; source "…introduction"; status "text" | "P: the answer is "yes" for all n except 2 and 3 (the first proof is Pauls, 1874, after Bell, Stevens, 2009, Theorem 3); NP-hard only if P = NP"; source "…p. 816"; status "in person" |
| R1.3 | 17 | "an explicit formula for all n, time O(n)"; status "abstract" | "an explicit construction; the time linear in n (in the size of the answer) is our remark, the sources do not have it"; sources with data: Math. Mag. 42(2) (1969), 66–72; SIGART Bull. 2(2) (1991), 7; status "abstract and secondary sources, full texts not obtained" |
| R1.4 | 18 | "no formula; asymptotics …"; "Simkin (arXiv 2107.13460); lower bound Luria, Simkin (2021)"; status "abstract" | "exact values only for small n; asymptotics … (Theorem 1.1)"; "Simkin, Adv. Math. 427 (2023), 109127; lower bound Luria, Simkin, SODA 2022, 2185–2197, and independently Bowtell, Keevash; the refinement α ∈ [1.944000752; 1.944001082] is by Nobel, Agrawal, Boyd (2023)"; status "text; abstracts in person" |
| R1.5 | 19–20 | status "text" | status "in person"; add the pages: Theorem 37, pp. 836–837, Corollary 38, p. 837 |
| R1.6 | 21 | "Excluded diagonals (both directions)"; "NP-complete and #P-complete (an intermediate problem of the reduction)" | "Excluded diagonals (both directions) with given sets of rows and columns (Problem 4)"; "NP-complete and #P-complete: a sentence after the proof of Theorem 37 (p. 837) and in the conclusion, without a theorem number; not claimed for the whole board"; status "in person" |
| R1.7 | 22 | "Up to n/60 placed queens"; "can always be completed; there are sets of about n/4 that cannot be completed"; status "abstract" | "Up to n/60 pairwise non-attacking queens"; "for all sufficiently large n they can always be completed: n/60 ≤ qc(n) ≤ n/4 (Theorem 1.2)"; source "…Res. Math. Sci. 9 (2022), issue 3, article 41"; status "in person" |
| R1.8 | 23 | "NP-complete (another problem: the solutions need not be placements of queens)"; status "abstract" | add: "a k × k′ board with wall squares, the number of queens is part of the input, a reduction from Planar 3-SAT; a preprint without journal publication"; status "text" |
| R1.9 | 24 | "NP-complete"; status "abstract" | add: "the reduction preserves the number of solutions; for rooks on a polyomino recognition is polynomial, only counting is #P-complete"; status "abstract in person, theorems text" |
| R1.10 | 26 | "Valiant (1979)"; status "from memory" | "Valiant, Theoret. Comput. Sci. 8(2) (1979), 189–201, Theorem 1 (p. 194)"; status "in person" |
| R1.11 | 27 | "…for even n there are none"; "Wanless (survey of transversals, 2007); Eberhard, Manners, Mrazović (asymptotics)"; status "abstract" | "…for even n there are none (Euler, 1782; Wanless, 2011, Theorem 2.2; in the 2007 survey a consequence of Maillet's theorem); for odd n there are (e^(−1/2) + o(1))·n!²/n^(n−1)"; "Wanless (2007, 2011); Eberhard, Manners, Mrazović, J. Eur. Math. Soc. 21 (2019), 441–463, Theorem 1.2"; status "text" |
| R1.12 | 28 | "**Rooks and one diagonal with blocked squares or with completion**: **not found**" | three rows: (1) "excluded diagonals on a subboard: NP-complete: Brunetti et al. (2008), Theorem 1; Hulett, Will, Woeginger (2008); status: text, secondary"; (2) "blocked squares and completion on the full board: not found (73 queries, 66 citing works)"; (3) "excluded diagonals on the whole board: open (binary X-rays of permutations; Nordh, 2017, Problem 14); with multiplicities NP-complete (Brunetti et al., 2008, Theorem 2)" |
| R1.13 | 29 | "**The same on the torus** …: **not found**" | "not found (confirmed by the check of 18 Dec 2026); for queens on the torus the hardness of completion is an open question (Brunner et al., 2025)" |
| R1.14 | 31–34 | "Itai, Rodeh, Tanimoto (1978): matching with constraints on pairs of edges is NP-complete; Zaker (2007): a transversal in a partial Latin square with two squares in a row is NP-complete; Le, Pfender (2014): a rainbow matching is hard already on paths." | "Itai, Rodeh, Tanimoto (1978): perfect matching with constraints on pairs of edges is NP-complete (the pairs intersect; for disjoint pairs see the comment to GT55 in Garey and Johnson and Rusu, 2008); Zaker (2007): NP-complete is the problem of a transversal of a given size k in a partial Latin square with two squares in each row and column (a full transversal is found there in polynomial time); Le, Pfender (2014): the largest rainbow matching is hard already on properly coloured paths (the perfect matching of a path is unique, this does not concern a placement of n pieces)." |
| R1.15 | 43–49 | "The open boundary is **one diagonal**"; in the table "rooks + one diagonal … **unknown**; #P-hard (already for rooks)" | "The boundary is **one diagonal**: for problems with prescribed sums along lines it is known (tomography: two directions P, three NP-complete); for the full board, Theorems 2 and 3 of the paper"; in the table "NP-complete (subboard: Brunetti et al., 2008; full board: the paper); #P-complete" |
| R1.16 | 53–54 | "…point to a difficulty of one diagonal with excluded diagonals; this is not a proof." | add: "This is a difficulty for the search: by the conjecture on binary X-rays the problem on the whole board is polynomial, and the criterion from the conjecture solves all 2400 measured instances correctly." |
| R1.17 | 93–98 | the plan "Read in full: Gent et al. 2017 …; the survey of Bell, Stevens (2009); Martin (2007)" and two search plans | mark as done: Gent et al. in person; Bell, Stevens text, partly; Martin text; the search on transversals and permutations with distinct differences was done (the results are in the literature check report). Remaining: the originals of Hulett–Will–Woeginger, Hoffman–Loessi–Moore, Bernhardsson, p. 203 of the book of Garey and Johnson |
