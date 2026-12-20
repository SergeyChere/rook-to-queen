# Full search for the main statements on the diagonal of bounded range and on the growth of A099152 (19 Dec 2026)

> Translated into English on 20 Dec 2026; the Russian original is in the git history of this file. The tags of the
> level of checking are translated as in `literature_check.md`: [FT] full text, [A] abstract, [S] secondary
> source, [O] our own computation or conclusion.

In version 1.0 of the paper the literature search for three points of the contribution (Theorem 4 and Proposition
2, the numbers T(n, h), the new term of A099152) was short (six queries), and novelty was not claimed. This report
is a separate search on these points. The tags of the level of checking are the same as in `literature_check.md`:
**[FT]**, the full text through the extraction tool (a retelling, errors are possible); **[A]**, an abstract, a
publisher's record or an OEIS entry; **[S]**, a secondary source or a fragment in the search results; **[O]**, our
own computation or conclusion. No full texts were read directly in this search.

## 0. Summary

| statement of the paper | found in the literature? | the closest thing found | what was changed in the paper |
|---|---|---|---|
| Theorem 4: the problem with blocked squares is NP-complete for every fixed range h ≥ 1 | no | "Parks" / Star Battle (regions); Martin, 2007 (queens of range 2 with walls); polyominoes (holes); tomography with non-adjacency (arbitrary sums); matchings with separation | Section 5.6 rewritten, two rows added to Table 1.1 |
| Proposition 2: with enough free rows a completion always exists, Problem C_h is in P | the qualitative part, yes | Coulson, Perarnau (2017), Theorem 4 | 5.3 and 5.6 say that it is a corollary; only the constants 64h + 1, 128h + 1 and the search are called ours |
| The limits T(n, h)/n! → e^(−h), e^(−2h) | for one distance, yes; for all distances up to h at once, no | Tauraso (2006), OEIS entries, Spahn and Zeilberger (2023), Kaplansky (1944) | Proposition 3 with a proof added; called standard, novelty not claimed |
| The rows T(n, h) | h = 2, two diagonals, yes (A396796); five rows, no | A396796 without a formula and asymptotics | no changes |
| "90% of the effect at a range of 0.54–0.70 of the side" | no | — | an explanation by the count of pairs of squares added (a heuristic, checked on the data) |
| The growth rate of A099152 | **yes, and we missed it** | Oakwood, certXiv:2612.00063 (12 Dec 2026); a numerical estimate by Piece of DIY (October 2026) | Sections 9.1, 9.3, 9.5, question 8; the agreement checked by a computation; a forecast for a(24) recorded |
| The new term a(23) | not in the OEIS on 19 Dec 2026 | — | no changes |

A search does not prove the absence of results. What was not done is in Section 7.

## 1. A missed source: the preprint on the growth rate of A099152

In the search of 18 Dec 2026 (the OEIS entry A099152, papers on the asymptotics of queens and semi-queens) the
preprint **Jacob Oakwood, "The exponential growth rate of semi-queens on an ordinary board", certXiv:2612.00063,
version 1 of 12 Dec 2026** was not found. The author of the paper pointed it out on 19 Dec 2026. The probable
reason: the search of 18 Dec started from the OEIS entry A099152 and from papers on the asymptotics of queens; the
OEIS entry has no link to the preprint, and certXiv is a new independent platform that our queries did not reach.

What is in the preprint **[FT: the page and the PDF through the tool]**
([certXiv:2612.00063](https://certxiv.org/abs/certxiv:2612.00063/the-exponential-growth-rate-of-semi-queens-on-an-ordinary-board)):

- A theorem is claimed: lim (1/n)·ln(a(n)/n!) = V, that is, a(n) = n!·exp(nV + o(n)); ρ = e^V lies between
  0.6554531858683474091393226091 and 0.6554531858683474091393226093 (V ≈ −0.42243). V is the value of a
  variational problem on densities on the square with uniform marginals.
- The existence of the limit and the bounds −1/2 ≤ V ≤ −0.4085 are formalised in Lean 4. The decimal digits of ρ
  were obtained by a separate program in rational arithmetic, not in Lean.
- The status in the words of the preprint itself: the arguments, the programs and the formalisation were produced
  with the help of AI (ChatGPT and Claude are named), there was no human review; parts of the approximation
  argument are given as sketches.
- The page of the preprint shows the verification level TCB-3 ("Audited Exploratory"); the author claimed TCB-0.
  The automatic reproduction is marked as unsuccessful: the build passed, the checking program exited with code
  139.
- The subexponential factor and the convergence of the ratios of neighbouring terms are left open.
- Of the known terms of the sequence only a(4) = 7 is used.
- A companion work of the same author is about the OEIS sequence A322859 (permutations with distinct 2p(i) − i),
  certXiv:2612.00062; the repository
  [JakeSmithDev/A322859-growth-rate](https://github.com/JakeSmithDev/A322859-growth-rate) **[FT: README]**:
  "AI-assisted, unrefereed"; the generalisation to all rules u·p(i) − v·i, including p(i) − i, is not
  machine-checked. The terms a(19)–a(22) of the sequence A322859 were added by the same author on 11 Dec 2026
  **[A]**.

What there was before the preprint:

- The website Piece of DIY, the page
  ["The semi-queen constant"](https://pieceofdiy.com/queens/lab/semi_queen_constant.html) (3 Oct 2026, updated
  16 Oct 2026) **[FT]**: the number of placements ≈ 1.59·n!·0.6555^n; the rate is from a computation of the limit
  shape, the factor from a Monte Carlo count on boards up to 512 × 512; it is presented as a measurement, not as a
  proof; the exact terms are taken from the OEIS up to n = 21. The same page mentions an earlier fit by Kotesovec
  (2013): 1.55·n!·0.656^n **[S]**. The preprint of Oakwood cites this page as the source of the estimate 0.6555
  and of the factor 1.59.
- Bowtell and Keevash (2021) write that their methods should give for the ordinary board the lower bound
  ((1 + o(1))·n/e²)^n **[S: a fragment of the text in the search results]**
  ([arXiv:2109.08083](https://arxiv.org/pdf/2109.08083)).
- The OEIS entry A099152 on 19 Dec 2026 has 23 terms (n from 0 to 22), no a(23), no formula and no asymptotics
  **[FT of the entry]**.

What we did ourselves **[O]** (`a099152/growth_check.py`, output in `a099152/growth_check.txt`):

| n | a(n)/a(n − 1) − nρ | n²·(a(n)/(nρ·a(n − 1)) − 1) | C(n) = a(n)/(n!·ρ^n) |
|----|--------|--------|--------|
| 19 | 0.0089 | 0.258 | 1.5695 |
| 20 | 0.0083 | 0.252 | 1.5705 |
| 21 | 0.0074 | 0.237 | 1.5713 |
| 22 | 0.0073 | 0.246 | 1.5721 |
| 23 | 0.0069 | 0.243 | 1.5729 |

The known terms and our a(23) agree with ρ: the ratios of neighbouring terms differ from nρ by thousandths, the
correction behaves like 0.24/n², and the factor C(n), extrapolated with a correction of order 1/n, gives
1.587–1.590, which agrees with the estimate 1.59. The step 0.655 of the increments of the ratios, on which the
forecast for a(23) was built on 18 Dec, is ρ. This is agreement, not a confirmation of the theorem: the preprint is
not refereed, and we did not check its arguments. The converse is also true: the agreement is an argument for
a(23), but a weak one (an error in a(23) of a fraction of a percent would be visible, an error in the trailing
digits would not).

The forecast for a(24) from these data was written in `a099152/PREDICTIONS.md` and pushed to the repository on
19 Dec 2026 at 01:40 author's time (commit c58f238), before the result was obtained: the ratio a(24)/a(23) between
15.7369 and 15.7383.

## 2. Theorem 4: blocked squares with bounded range

We searched for the problem: one piece in each row and each column, some squares are blocked, the pieces must not
stand on one diagonal at distance at most h; and for its reformulations (permutations with forbidden positions and
a ban on close values in close positions; matching with conflicts between neighbouring squares; binary matrices
with sums 1 and a non-adjacency condition).

| source | what it contains | how it differs from Theorem 4 | level |
|---|---|---|---|
| Minevich, Cunningham, Karan, Gyllinsky. Parks… [arXiv:2411.02251](https://arxiv.org/abs/2411.02251), 2024 | One piece in each row, column and region, no diagonal adjacency; NP-complete | There are regions, no blocked squares; the proof is built on the regions | FT (18 Dec) |
| The LinkedIn game Queens | The same rules, one piece per region | No separate work on the NP-completeness of exactly this game was found; there is a QUBO formulation of the problem ([arXiv:2410.06429](https://arxiv.org/abs/2410.06429)) | S |
| Martin B. On the complexity of a derivative chess problem. [arXiv:cs/0701049](https://arxiv.org/abs/cs/0701049), 2007 | A k × k′ board of white and black squares and a number m: place m queens on the white squares, the black squares block attacks. NP-complete (from planar 3-SAT); stays NP-complete when a queen moves at most two squares in any direction; the clause gadget also works for kings | The number of pieces m is given, not "one in each row and column"; walls interrupt attacks; the range is bounded in all directions | FT |
| Langlois-Rémillard, Müßig. Maximum independent queen set on polyominoes is NP-complete. [arXiv:2607.24668](https://arxiv.org/abs/2607.24668), 2026 | The largest set of non-attacking queens on a polyomino is NP-complete and #P-complete; for rooks counting is #P-complete | Queens of full range; the hardness comes from the shape of the board, pieces do not attack across holes | FT |
| Alpert, Roldán. Art gallery problem with rook and queen vision. Graphs and Combinatorics, 2021, [arXiv:1810.10961](https://arxiv.org/abs/1810.10961) | Rooks on a polyomino: the largest set is found in polynomial time | Rooks without a diagonal | A |
| Langlois-Rémillard, Müßig, Roldán. Complexity of chess domination problems. [arXiv:2211.05651](https://arxiv.org/abs/2211.05651) | Domination problems by queens and rooks on polyominoes and polycubes | Domination, not placement by rows and columns | A |
| Costa, Jarray, Picouleau. ENDM 20 (2005), 281–297; Brunetti, Costa, Frosini, Jarray, Picouleau, in Advances in Discrete Tomography and Its Applications (2007), 125–150 | A binary matrix from row and column sums under the condition "all neighbours of a one are zeros", several kinds of adjacency, complexity results | The sums are arbitrary, there are no blocked squares. Which cases exactly are hard is not visible from the abstracts | A |
| Frosini, Picouleau, Rinaldi. DGCI 2008, LNCS 4992, 392–400 | The condition "each one has exactly one neighbour of four"; consistency is NP-complete (from 3-colour tomography) | Another condition; the sums are arbitrary | FT |
| Brocchi, Frosini, Picouleau. Theoretical Computer Science 406 (2008), 43–54 | Constraints on a neighbourhood of fixed size; a dynamic program for a fixed number of rows | The sums are arbitrary | A |
| Alpers, Gritzmann. Reconstructing binary matrices under window constraints… [arXiv:1702.06121](https://arxiv.org/abs/1702.06121), 2017 | Row and column sums and constraints on k × k blocks; the problems Rec(k, ν, t): some in P, some NP-hard | The blocks do not overlap; in the hard cases the sums differ; the case of permutation matrices is not treated | FT |
| Manurangsi, Segal-Halevi, Suksompong. On maximum bipartite matching with separation. [arXiv:2303.02283](https://arxiv.org/abs/2303.02283), 2023 | The vertices of one side stand on a line (or a grid); the occupied vertices of this side must be more than s apart. For every fixed s ≥ 1 it is NP-hard to decide whether the other side is covered | The constraint is on one side; for us a conflict is determined by both the row and the column | A |
| Darmann, Pferschy, Schauer, Woeginger (2011); Öncan, Zhang, Punnen (2013); Öncan et al. (2019); Agrawal et al. (2020) | Matchings and assignments with conflict pairs: NP-hardness, algorithms | General conflict graphs, without the geometry of the board | S (the first one is in the paper since 18 Dec) |
| Chatham. Reflections on the n + k dragon kings problem (2018); Independence and domination on shogiboard graphs (2018) | A rook with the move of a king (dragon king): existence and number of placements | Complexity is not discussed | S |
| arXiv:2508.11570 (T-metacell) | The complexity of the puzzles Grand Tour, Entry Exit, Yagit, Zahlenschlange | Not related to the problem | FT |

Conclusion. The problem of Theorem 4 lies between three known families: puzzles with regions (hardness from the
regions), chess problems on boards with holes and walls (hardness from the shape of the board), and tomography with
adjacency conditions (hardness from the sums). The variant "the sums equal 1, some squares are blocked, closeness
along a diagonal is banned" was not found in any of them. The weakest point of this conclusion is the two works on
tomography with non-adjacency, read only from their abstracts.

## 3. Proposition 2: completion with bounded range

Coulson, Perarnau. Rainbow matchings in Dirac bipartite graphs.
[arXiv:1711.02916](https://arxiv.org/abs/1711.02916) **[FT]**. A set of conflicts is a set of unordered pairs of
edges; it is k-bounded if every edge belongs to at most k pairs. Theorem 4: for every ε > 0 there are μ > 0 and n₀
such that for n ≥ n₀ a balanced bipartite graph on 2n vertices with minimum degree at least (1/2 + ε)n has, for
every μn-bounded set of conflicts, a perfect matching without conflicts. The proof is a lopsided version of the
local lemma.

Application to Problem C_h **[O]**: the vertices are the free rows and columns (m of each), the edges are the
squares not attacked along a diagonal by the placed pieces (degree at least m − D, where D = 2h or 4h), the
conflicts are the pairs of squares that attack each other along a diagonal (each square is in at most D pairs).
For m ≥ m₀(h) a completion exists. Hence **the qualitative part of Proposition 2 is a corollary of a known
theorem**. What remains in the paper: the explicit bounds 64h + 1 and 128h + 1 (a direct application of the local
lemma to an almost complete graph) and the table of the search on small boards.

Nearby **[S]**: Erdős, Spencer (1991): Latin transversals with (n − 1)/16 repetitions; Bissacot et al.: an
improvement of the constant to 27/256; Harris, Srinivasan: a constructive local lemma for permutations; Perarnau,
Serra; Delcourt, Postle; Glock, Joos (a rainbow blow-up lemma). For queens of full range: Glock, Munhá Correia,
Sudakov (2022; in the paper since 18 Dec).

## 4. The numbers T(n, h): sequences, limits, "90%"

Sequences **[A: OEIS entries]**:

- [A396796](https://oeis.org/A396796): two diagonals, h = 2 (D. Ngo, 2 Sep 2026; a(17)–a(24) by M. Fuller). The
  entry has no formula and no asymptotics; the comments have only the analogue of range 1 (A002464) and the
  inequalities A000170(n) ≤ a(n) ≤ A002464(n). Our values for n ≤ 21 agree with the b-file of the entry.
- A ban on one distance: [A110128](https://oeis.org/A110128) (|p(i + 2) − p(i)| ≠ 2; a rook and an alfil),
  A117574, A189281–A189284, the triangle A333706. Formulas and asymptotics are known for them:
  a(n)/n! ~ (1 + 4/n + 8/n²)/e² for A110128 (Tauraso, 2006; the quadratic term by Kotesovec, 2011),
  (1 + 8/n + 30/n²)/e² for A117574, (1 + 3/n + 2/n²)/e for A189281.
- The five rows of the paper (one diagonal, h = 2, 3, 4; two diagonals, h = 3, 4) were not found in the OEIS (the
  author's search by terms, 18 Dec 2026); the rows h ≥ 5 were not checked.

Counting methods **[A]**: Spahn, Zeilberger (2023, [arXiv:2211.02550](https://arxiv.org/abs/2211.02550)):
permutations in which the difference of the elements at distance r is not s; one pair (r, s), inclusion–exclusion
with weights, a dynamic program; there is no method for several distances at once. Claesson (2022): a
generalisation of Hertzsprung's problem to patterns of adjacent positions and values; it does not cover distances
greater than 1. Tauraso (2006): a formula for a ban on one distance (the "dinner table problem") **[S: from the OEIS
entry]**.

Limits **[O]**. Proposition 3 of the paper (T(n, h)/n! → e^(−h) and e^(−2h) for fixed h) was not found in this form,
but it is a standard argument: sums of probabilities over sets of events and the Bonferroni inequalities (the method
of moments for the Poisson law). For h = 1 the result is classical: Kaplansky (1944, 1945) **[S]**; the general
theory is in Barbour, Holst, Janson (1992), Arratia, Goldstein, Gordon (1990) **[S]**. Checks: the exact terms of
A396796 up to n = 24, extrapolated by a polynomial in 1/n, give 0.0182–0.0186 against e^(−4) = 0.0183
(`range_counts/pair_count.py`); Monte Carlo on 100 × 100 and 400 × 400 boards agrees with the limit
(`range_counts/mc_limit.py`).

The observation about 90% **[O]**. Not found in the literature. An explanation: there are exactly (n − t)² pairs of
squares of one diagonal at distance t, so the mean number of pairs of pieces attacking each other at distance at
most h equals λ(n, h) = Σ (n − t)²/(n(n − 1)), and the share λ(n, h)/λ(n, n − 1) ≈ 1 − (1 − h/n)³ reaches 90% at
h ≈ 0.54n. On our data (`range_counts/pair_count.txt`):

| n | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|
| h giving 90% of the effect, one diagonal | 5 | 6 | 6 | 7 | 7 | 8 |
| h giving 90% of the pairs | 5 | 6 | 6 | 7 | 7 | 8 |
| h giving 90% of the effect, two diagonals | 5 | 7 | 7 | 8 | 8 | 9 |

For one diagonal the agreement is complete; for two the measurement is one square more. The effect itself is larger
than the mean number of pairs: for n = 14 by a factor of 1.00–1.22 (one diagonal) and 1.08–1.38 (two). In the limit
at full range: 0.944n against 2n/3 for queens (Simkin, 2023) and 0.422n against n/3 for semi-queens (Oakwood, 2026,
not refereed). So the count of pairs is a heuristic: it explains the scale 0.54n but does not give the exact share
on large boards.

## 5. What this means for novelty

- **Theorem 4** remains not found after a search that can no longer be called short. The wording in the paper is
  "not found in the literature"; the word "new" is still not used. There are more neighbours, and they are closer
  than we thought: Martin (2007) already considered queens of bounded range.
- **Proposition 2** is not a new result.
- **Proposition 3** is standard; novelty is not claimed.
- **a(23)** is a new term that is not in the OEIS on 19 Dec 2026; this has not changed.
- **The asymptotics of A099152** is not our result and not an open question in its former wording: the rate is
  claimed by another author. Our contribution here is the check of agreement on 23 terms and the estimate of the
  factor.
- **The observation about 90%** remains ours, but now with a simple explanation; this makes it less mysterious and
  more reliable.

## 6. Queries

The second half of the search (after the author's message about the preprint), an exact count: 17 search queries
and 15 page requests, 13 of them successful. The first half: about 20 queries and 9 pages; the exact list of the
queries of the first half was not kept, the topics are listed below.

Topics of the queries: LinkedIn Queens and Star Battle, complexity; queens and kings of bounded range; dragon kings;
the independent set in the graph of kings and rooks on a board with holes; matchings with conflicts and their
geometric variants; permutations with forbidden positions and a ban on adjacent values; tomography with adjacency
conditions and window constraints (four queries); the local lemma and matchings without conflicts; Spahn and
Zeilberger; Claesson; the book and the page of Kotesovec; a rook with a fers and an alfil, n!/e⁴; the Poisson
approximation for permutations (Kaplansky, Barbour–Holst–Janson); the asymptotics of the number of semi-queens;
certXiv and A099152; Queens Lab and "semi-queen constant".

Pages read: certXiv:2612.00063 (the page, the PDF, the reference list); the repository A322859-growth-rate;
pieceofdiy.com/queens and the page about the constant; OEIS A099152, A322859, A396796 (the entry and the b-file),
A110128; arXiv:cs/0701049, 2607.24668, 2508.11570, 1711.02916 (the page and the PDF), 2211.02550, 1702.06121,
2303.02283; Frosini–Picouleau–Rinaldi (a copy of the text); the CEDRIC record for Costa–Jarray–Picouleau; the
Kotesovec page in the OEIS wiki. The HAL page with the work of Brunetti and coauthors did not open (protection
against robots).

## 7. What was not done

1. The full texts of Costa–Jarray–Picouleau (2005), Brunetti et al. (2007), Brocchi–Frosini–Picouleau (2008) were
   not read. If they treat the case where all sums equal 1, it may turn out to be close to Theorem 4 for two
   directions and h = 1 (without blocked squares such a case is trivial, so we do not expect a coincidence, but we
   did not check).
2. The book of Kotesovec (2013, about 800 pages) was not looked through by its text; the fit 1.55·n!·0.656^n is
   taken from the page of Piece of DIY. (The book was checked later, for version 3.2: `kotesovec_check.md`.)
3. The remark of Simkin on semi-queens, which the preprint of Oakwood cites, was not checked.
4. We did not check the theorem of Oakwood; the formalisation in Lean was not rebuilt.
5. We did not search closed databases (MathSciNet, zbMATH) or journals on chess composition.
6. The rows T(n, h) for h ≥ 5 were not searched for in the OEIS.
7. The original of Kaplansky (1944, 1945) was not opened; the reference is given from secondary sources.
