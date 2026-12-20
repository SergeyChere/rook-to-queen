# Novelty check: the complexity of problems about "semi-queens" (rook + one diagonal): completion, blocked squares, excluded diagonals

> Translated into English on 20 Dec 2026; the Russian original is in the git history of this file.

The state of the literature on 18 December 2026. The final version of the notes.

**How to read the statuses.** **[full text]**: the work was opened in full and read through the page-reading tool
(the tool retells the text; only the abstract and the keywords of Brunetti et al. were checked word for word by
eye); **[full text, partly]**: only a part of a long page was read, the amount is given; **[abstract]**: only the
abstract or a record; **[secondary source]**: the statement is taken from another work or from Wikipedia, the
original was not opened; **[own check]**: our computation, not literature.

**Notation from our paper.** T2 is BLOCKED SEMI-QUEENS (allowed squares A, the whole n×n board, n pieces); T3-C is
SEMI-QUEENS COMPLETION; T3-E is excluded diagonals on a subboard (rows R, columns C, excluded diagonals D); Cor.1 is
the #P-completeness of counting; OQ1 is open question 1 of the paper (excluded diagonals of one direction on the
whole board).

## 1. Is the complexity of the variants "completion / blocked squares / excluded diagonals" claimed anywhere for semi-queens, "rooks with one diagonal", other pieces, on the ordinary or the toroidal board?

### Takeaway

The statements T2 and T3-C were not found in chess terms (73 queries, the list is below), but the core of the result
is published in other terminology: the problem "rows + columns + one direction of diagonals, all prescribed sums
equal 0 or 1" is NP-complete (Brunetti, Del Lungo, Gritzmann, de Vries, 2008), and this is a special case of T3-E;
the same problem is NUMERICAL 3-DIMENSIONAL MATCHING with pairwise distinct numbers (Hulett, Will, Woeginger, 2008).
The thesis itself, "the difficulty appears with the first diagonal", is the boundary of discrete tomography known
since 1999, "two directions: P, three directions: NP-complete" (Gardner, Gritzmann, Prangenberg).

#### Verdict

| statement of the paper | found? | what exactly is known |
|---|---|---|
| T3-E (subboard, excluded diagonals of one direction) | **yes, in an equivalent formulation** | coincides with 0-1-CONSISTENCY with three directions (2008) and with N3DM with distinct numbers (2008) in the case "exactly \|R\| allowed diagonals"; the NP-hardness of T3-E follows without a new argument |
| the thesis "the P / NP-completeness boundary lies between rooks and the first diagonal" | **yes, for problems with prescribed line sums** | 2 directions: P, 3 and more: NP-complete (1999, integer data; 2008, 0/1 data) |
| T2 (blocked squares, whole board) | not found | follows from T3-E by padding the board; the padding for semi-queens is not published |
| T3-C (completion) | not found | the closest is "completion of rooks with prescribed numbers of pieces on the diagonals" (Brunetti et al., Corollary 3); for queens the padding was done by Gent et al. (2017) |
| Cor.1 (#P-completeness) | not found | almost trivial (the permanent); there are solution-preserving reductions for N3DM with distinct numbers (2024) and for tomography (2008) |
| anything contradicting T2, T3, Cor.1 | not found | the conjecture on binary X-rays concerns only the case "whole board, n diagonals given" and does not contradict the theorems |

Conclusion for the paper: the novelty of the fact "with one diagonal the problem is NP-complete" cannot be claimed.
What remains not found is the statements T2 and T3-C for the full board, the padding lemma and the elementary proof
via a Sidon set. References are needed to Brunetti et al. (2008), Gardner–Gritzmann–Prangenberg (1999),
Hulett–Will–Woeginger (2008) and to the literature on X-rays of permutations.

### Cited Findings

**Discrete tomography (the main find).**

- Brunetti, Del Lungo, Gritzmann, de Vries, "On the reconstruction of binary and permutation matrices under
  (binary) tomographic constraints", Theoret. Comput. Sci. 406 (2008) 63–71. Theorem 1: for m ≥ 3 and pairwise
  linearly independent s1,…,sm ∈ Z² the problems 0-1-CONSISTENCY(S1,…,Sm) and 0-1-UNIQUENESS(S1,…,Sm) are
  NP-complete. Input: a number n and a value 0 or 1 for each line of each direction; question: is there a binary
  n×n matrix with these line sums. The statement was obtained in two independent passes of the tool. **[full
  text]** — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- The proof of Theorem 1 goes from three-dimensional binary tables with line sums 0/1 (0-1-CONSISTENCY_3,
  NP-completeness by Irving, Jerrum 1994) through Theorem 4 (lifting the dimension) and Theorem 7 (projection onto
  the plane; the transformation is polynomial and preserves the number of solutions). In the authors' words,
  Theorem 1 shows that the result of Gardner–Gritzmann–Prangenberg persists when all data are binary. **[full
  text]** — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- Ibid., Theorem 2: PERMUTATION(S3) is NP-complete for s3 = (1,1) or (−1,1). Input: n and nonnegative integer
  targets for each diagonal; question: is there an n×n permutation matrix with these diagonal sums. The targets are
  not limited to the values 0/1; the reduction is from RNMTS (Yu, 1996). **[full text]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- Ibid., Corollary 3: PRESCRIBEDPERMUTATION(S3,…,Sm) is NP-complete for m ≥ 3. In addition a partial permutation
  matrix P on the rows F1 and columns F2 is given, and the sought matrix must coincide with P on F1×F2. In the proof
  F1, F2 are the rows and columns with value zero in an instance of 0-1-CONSISTENCY, P is any permutation matrix on
  this block, and the targets are increased by the contribution of P and stop being binary. **[full text]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- Ibid., about queens: the case m = 4 with the directions (1,0), (0,1), (1,1), (1,−1) and unit sums over rows and
  columns is related to the n-queens problem; the authors note a partial contrast between Corollary 3 for two
  diagonal directions and the known results on queens (a placement exists for n = 1 and n ≥ 4). The complexity of
  queens completion is not stated separately. **[full text]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- The abstract and the keywords of the same work (checked by eye in the browser): the results are transferred to
  permutation matrices and interpreted in terms of other combinatorial problems, "including the queens' problem";
  the keywords include Queens' problem, Bipartite matching, Contingency table, Permutation. **[abstract]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- Gardner, Gritzmann, Prangenberg, "On the computational complexity of reconstructing lattice sets from their
  X-rays", Discrete Math. 202 (1999) 45–71: for finite subsets of the integer lattice given by the line sums in m
  pairwise non-parallel directions, consistency, uniqueness and reconstruction are polynomial for m = 2 and
  NP-complete (or NP-equivalent) for m ≥ 3. **[abstract]** —
  [TUM portal](https://portal.fis.tum.de/en/publications/on-the-computational-complexity-of-reconstructing-lattice-sets-fr/)
- Alpers, Gritzmann, "On the Reconstruction of Static and Dynamic Discrete Structures" (a survey, 2018), Theorem 13:
  CONSISTENCY and UNIQUENESS are in P for |S| ≤ 2 and NP-complete for |S| ≥ 3; the counting version for |S| ≥ 3 is
  complete in a counting class (the name of the class is distorted in the retelling); with three directions the
  matrix of the integer program stops being totally unimodular. **[full text, partly: the first 100 thousand
  characters of 123 thousand]** — [arXiv 1809.06141](https://arxiv.org/pdf/1809.06141)
- Li, Liu, Yao (2026) retell Theorem 1 of Brunetti et al. as follows: the existence of an integer triangular
  contingency table is NP-complete already with binary marginals; Theorem 2: the recognition of an X-ray of a
  permutation is NP-complete. **[full text]** — [arXiv 2608.01442](https://arxiv.org/pdf/2608.01442)

**N3DM with distinct numbers (the same problem under another name).**

- Wikipedia: Hulett, Will, Woeginger, "Multigraph realizations of degree sequences: Maximization is easy,
  minimization is hard", Oper. Res. Lett. 36(5) (2008) 594–596, Corollary 8: NUMERICAL 3-DIMENSIONAL MATCHING is
  strongly NP-hard even when the input multisets are sets and pairwise disjoint. **[secondary source]** —
  [Wikipedia](https://en.wikipedia.org/wiki/Numerical_3-dimensional_matching)
- MIT Hardness Group, "Tetris with Few Piece Types" (arXiv 2404.10712): Problem 3.2, Numerical 3DM with Distinct
  Integers (sets A, B, C of n numbers each, all 3n numbers distinct, each triple sums to t); strong NP-hardness for
  distinct numbers is attributed to [HWW08]; Theorem 3.3: 3-Partition and Numerical 3DM with distinct numbers are
  strongly ASP-complete, the reductions are one-to-one on solutions. **[full text, partly: characters 0–200 thousand
  of 572 thousand]** — [ar5iv 2404.10712](https://ar5iv.labs.arxiv.org/html/2404.10712)
- Wikipedia "3-partition problem": the variant with distinct inputs is as hard as the general one; next to it is a
  reference to Hulett, Will, Woeginger (2008). **[secondary source]** —
  [Wikipedia](https://en.wikipedia.org/wiki/3-partition_problem)

**X-rays of permutations: here semi-queens are named almost directly.**

- Bebeacua, Mansour, Postnikov, Severini, "On the X-rays of permutations", Electron. Notes Discrete Math. 20
  (2005) 193–203: the X-ray of a permutation is the sequence of the sums along the (anti)diagonals of its matrix;
  the recognition of an X-ray is NP-complete (references to Brunetti et al. and Gardner–Gritzmann–Prangenberg);
  counting binary X-rays is described as a queens problem modified so that the queens do not attack each other
  along one of the diagonal directions; the problem is polynomial if the matrix is "wrapped on a cylinder" (a
  reference to Del Lungo). **[full text]** — [arXiv math/0506334](https://arxiv.org/pdf/math/0506334)
- OEIS A099152 (Bebeacua, Severini, 2004): the number of n×n permutation matrices with sum 0 or 1 along each
  diagonal of one direction: 1, 1, 1, 3, 7, 23, 83, 405, 2113, 12657, 82297, 596483, …; comments: "modified n-queens
  problem"; permutations with pairwise distinct p(i) − i; perfect extremal Skolem-type sequences; transversals of
  the n×n matrix with entries i + j (Cavenagh–Wanless). Nothing about complexity. **[full text of the entry]** —
  [OEIS A099152](https://oeis.org/A099152)
- OEIS A006717: the number of placements of 2n+1 semi-queens on the toroidal board (transversals of a cyclic Latin
  square, orthomorphisms, complete mappings of the cyclic group). Nothing about complexity. **[full text of the
  entry]** — [OEIS A006717](https://oeis.org/A006717)

**Works on queens and other pieces.**

- Gent, Jefferson, Nightingale, "Complexity of n-Queens Completion", JAIR 59 (2017) 815–848: Problem 4 (Excluded
  Diagonals Problem), an instance ⟨n, C, R, D−, D+⟩, diagonals of both directions are excluded; Theorem 37:
  completion is NP-complete and #P-complete; Corollary 38: Blocked n-Queens is NP-complete and #P-complete. The paper
  has no weak pieces, no single direction of diagonals, no toroidal completion and no question "which constraint
  creates the hardness". **[full text]** — [eprints.whiterose.ac.uk](https://eprints.whiterose.ac.uk/141513/1/n_queens_jair.pdf)
- Ibid.: the reference list has no Brunetti et al. (2008), Gardner–Gritzmann–Prangenberg, Del Lungo or discrete
  tomography at all; about Cadoli, Schaerf (2006) it is said that they considered queens completion but did not
  study the complexity of its recognition and counting. **[full text]** —
  [eprints.whiterose.ac.uk](https://eprints.whiterose.ac.uk/141513/1/n_queens_jair.pdf)
- Martin, "On the Complexity of a Derivative Chess Problem" (arXiv cs/0701049, 2007): QUEENS is a k×k′ board with
  black wall squares, m queens on white squares, an attack stops at a wall; NP-complete (a reduction from Planar
  3-SAT); variants are queens of range 2 and kings; there are no rooks and no single direction of diagonals.
  **[full text]** — [arXiv cs/0701049](https://arxiv.org/pdf/cs/0701049)
- Bell, Stevens, "A survey of known results and research areas for n-queens", Discrete Math. 309 (2009) 1–31: on
  complexity, the NP-hardness of a simultaneous system of distinct representatives for three families and a mention
  of Cadoli–Schaerf; among weakened variants, the result of Eickenscheidt (n queens moving only along the
  difference diagonals fit on a cylindrical board exactly for odd n), Bennett–Potts (zero-sum arrays), the "weaker
  variants" of Colbourn–Sagols and Taylor; the complexity of completion for such pieces is not discussed. **[full
  text, partly: the first 300 thousand characters of 433 thousand]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0012365X07010394)
- A popular account on Habr (2017) retells the result of Gent et al.; there is no single diagonal and no question
  about the source of the hardness there. **[full text]** — [habr.com](https://habr.com/en/articles/343738)

### Inferences

- **T3-E is a special case and a rephrasing of Theorem 1 (m = 3).** An instance of 0-1-CONSISTENCY with the
  directions (1,0), (0,1), (1,1): let R, C, D′ be the rows, columns and diagonals with value 1. If |R| ≠ |C| or
  |R| ≠ |D′|, the answer is "no". Otherwise the solutions are exactly the admissible sets of |R| semi-queens, one in
  each row of R and column of C, not standing on diagonals outside D′: there are |R| pieces, their diagonals are
  pairwise distinct and lie in D′, so every diagonal of D′ is occupied. This is an instance of Problem E with D the
  complement of D′. The number n enters the input size, since a value is given for each line. Hence the NP-hardness
  of T3-E follows from the work of 2008.
- **The same via N3DM with distinct numbers.** x + y + z = t is equivalent to (t − y) − x = z: the rows are the
  numbers of A, the columns the numbers t − b, the allowed diagonals the numbers of C. Strong NP-hardness gives a
  board of polynomial size (side t + 1). So T3-E also follows from Hulett–Will–Woeginger (2008), and the counting
  version from Theorem 3.3 of the MIT Hardness Group (2024).
- **T2 and T3-C were not found literally.** In Brunetti et al. Corollary 3 is "completion of rooks with a
  prescribed number of pieces on each diagonal", while in the completion of semi-queens the constraint is different:
  at most one piece on a diagonal and no prescribed diagonal. To pass from T3-E to T2 and T3-C one has to fill the
  rest of the board with forced pieces and put "excluding" pieces on the diagonals of D: our Lemma 5 and the
  construction in Theorem 3. For queens the same trick is in Gent et al. (Definition 16, Theorems 19 and 13).
- **Our proof is a different proof of a known fact.** The published proofs go from three-dimensional binary tables
  (Irving–Jerrum) and from problems of the 3-PARTITION type; ours goes from SAT via matching with conflict pairs and
  a Sidon set. It can be claimed as an elementary self-contained proof, but in the part T3-E not as a new theorem.
- **The two literatures are not connected.** Gent et al. do not cite tomography; the works on tomography and X-rays
  do not cite Gent et al. We did not find the link "queens completion ↔ tomography with binary data" in explicit
  form; it can be stated in the paper as an observation.
- **How the introduction of the paper should be rewritten.** Instead of "we did not find this result", "the
  boundary is known in discrete tomography (1999, 2008); we transfer it to chess formulations with the full board
  (blocked squares, completion) and give an elementary proof".

### Gaps

- The original source Hulett–Will–Woeginger (2008) was not opened (the journal is closed, zbMATH returned an error,
  ResearchGate and bohrium are protected against automatic reading). The number "Corollary 8" is known only from
  Wikipedia; the fact itself is confirmed also by the paper of the MIT Hardness Group.
- The body of the paper of Brunetti et al. on ScienceDirect is an embedded PDF; the statements were obtained through
  the reading tool (three passes, consistent with each other and with the retellings in Li–Liu–Yao, Bebeacua et al.,
  Nordh). Before citing them in the paper, the statements of Theorem 1, Theorem 2, Corollary 3 should be read in the
  PDF by eye.
- The full list of citations of Gent et al. in Google Scholar was not obtained (no access); OpenAlex was used (66
  works with a counter of 72). The Semantic Scholar API was refused by the network settings of the environment.
- "Not found" does not prove absence: the search went over open texts and search results; theses and closed
  journals may have been missed.

#### All search queries (73) and sources

Sources: general web search (normal and extended mode); OpenAlex (the list of works citing W2752707359); OEIS
(A099152, A006717); arXiv and ar5iv; ScienceDirect (open archive); PubMed Central; MaRDI/zbMATH (records);
Wikipedia; the repositories White Rose, CWI, NTU, TUM, ANU, UCC, Monash; erikdemaine.org; J-STAGE; Electronic
Journal of Combinatorics; Habr. Not accessible: the Semantic Scholar API, the zbMATH review page, ResearchGate,
bohrium, mediaTUM, HAL (the page of Rusu), the scan of the paper of Yu–Hoogeveen–Lenstra at CWI (without a text layer).

1. `"semi-queens" NP-complete completion`
2. `Gent Jefferson Nightingale "Complexity of n-Queens Completion" excluded diagonals problem`
3. `"semiqueens" OR "semi-queens" toroidal transversal cyclic Latin square complexity`
4. `"numerical matching with target sums" distinct integers strongly NP-complete permutation sums`
5. `RN3DM "restricted numerical 3-dimensional matching" Yu Hoogeveen Lenstra two permutations sum strongly NP-hard`
6. `cstheory "sum of two permutations" NP-complete "permutation sums" given integers`
7. `Hulett Will Woeginger "3-partition" "distinct" strongly NP-hard "numerical 3-dimensional matching" distinct integers`
8. `Hulett Will Woeginger "Multigraph realizations of degree sequences: Maximization is easy, minimization is hard" pdf`
9. `Yu Hoogeveen Lenstra "Minimizing makespan in a two-machine flow shop with delays and unit-time operations is NP-hard" pdf RN3DM`
10. `stackexchange "permutations" π(i)+σ(i)=a_i NP-complete "2-machine flow shop" OR "RN3DM" "permutation sums"`
11. `"numerical 3-dimensional matching" "distinct" integers "strongly NP" Hulett Will Woeginger Corollary sets disjoint`
12. `"RN3DM" distinct integers u_j permutations "λ" "μ" strongly NP-complete "all distinct" OR "pairwise distinct" restricted numerical 3-dimensional matching`
13. `Brunetti Del Lungo Gritzmann de Vries "On the reconstruction of binary and permutation matrices under (binary) tomographic constraints"`
14. `permutation matrix reconstruction diagonal sums NP-complete discrete tomography "queens" binary X-rays three directions`
15. `"binary and permutation matrices" "tomographic constraints" Brunetti Gritzmann core.ac.uk OR sciencedirect "queens" NP-hard "S3" OR "three directions" permutation`
16. `"RNMTS" OR "restricted numerical matching with target sums" strictly increasing distinct targets NP-hard open permutation matrices diagonal`
17. `Nordh "A note on X-rays of permutations and a problem of Brualdi and Fritscher"`
18. `Brualdi Fritscher "Hankel and Toeplitz X-rays of permutations" binary X-ray non-attacking queens`
19. `Nordh "Perfect Skolem sets" conjecture necessary conditions sufficient permutation displacements`
20. `Nordh "A note on the hardness of Skolem-type sequences" Discrete Applied Mathematics 2010 NP-complete X-rays permutations`
21. `deciding whether a Latin square has a transversal NP-complete Colbourn orthogonal mate complexity`
22. `"partial transversal" completion Cayley table cyclic group "NP-complete" OR complexity "orthomorphism" extend partial`
23. `LinkedIn "Queens" puzzle NP-complete proof arXiv`
24. `toroidal OR modular n-queens completion NP-complete complexity "modular queens"`
25. `Hsiang Hsu Shieh "On the hardness of counting problems of complete mappings" #P-complete toroidal n-queen "beyond the #P-class"`
26. `"rainbow perfect matching" NP-complete bipartite graph edge-colored complexity "rainbow matching" properly colored complete bipartite hardness`
27. `Del Lungo "Reconstructing permutation matrices from diagonal sums" Theoretical Computer Science 2002 cylinder queens`
28. `"semi-queens" OR "semiqueens" OR "semi-queen" NP-hard OR NP-complete OR complexity site:stackexchange.com OR site:mathoverflow.net`
29. `"n-queens" completion NP-complete "rooks" "one diagonal" OR "single diagonal" OR "only one diagonal direction" variant complexity`
30. `Kunt "n-queens problem in higher dimensions" completion NP-complete partial solution higher-dimensional`
31. `OEIS "semi-queens" OR "semiqueens" non-attacking n X n board permutations "distinct differences" p(i)-i all distinct sequence`
32. `Brualdi Fritscher 2014 "X-rays of permutations" Hankel Toeplitz "Skolem" binary "non-attacking" abstract`
33. `Woeginger "3-PARTITION" "pairwise distinct" strongly NP-hard "Multigraph realizations" Corollary numerical matching distinct research.tue.nl`
34. `"A note on the hardness of Skolem-type sequences" Nordh abstract "multi Skolem" strongly NP-complete "coupled task"`
35. `"Queens" LinkedIn game NP-complete OR NP-hard paper 2025 "Star Battle" NP-complete proof regions`
36. `"Multigraph realizations of degree sequences" Woeginger "distinct" "3-PARTITION" abstract sciencedirect strongly NP-hard "pairwise distinct"`
37. `cstheory.stackexchange permutation "distinct differences" OR "p(i)-i distinct" NP-complete rooks "no two on the same diagonal" forbidden positions`
38. `Bell Stevens "A survey of known results and research areas for n-queens" semi-queens complexity completion NP pdf`
39. `"ETH Lower Bounds for n-Queens" "Time Waits for Nobody"`
40. `"Light Up Variants are NP-Complete" IEICE 2025 queen rook bishop variants`
41. `"A Quantum N-Queens Solver" Torggler "excluded diagonals" variant NP-complete "N-queens completion" definition`
42. `"Leprechauns on the chessboard" Escamocher O'Sullivan complexity completion pieces`
43. `mathoverflow OR cstheory "transversal" "cyclic Latin square" OR "Cayley table" forbidden cells OR "avoiding" NP-complete decide existence orthomorphism "prescribed" complexity`
44. `"Costas array" completion OR extension "NP-complete" OR "NP-hard" partial Costas array decide complexity`
45. `Montgomery survey "Transversals in Latin squares" 2024 arXiv 2406.19873 Ryser Brualdi Stein algorithmic complexity NP`
46. `Pokrovskiy "Rainbow subgraphs and their applications" survey complexity NP-hard rainbow matching Cayley sum colouring`
47. `site:cstheory.stackexchange.com n-queens completion NP-complete rooks diagonal variant OR "one diagonal" OR "only one direction"`
48. `site:mathoverflow.net "semiqueens" OR "semi-queens" OR "toroidal semiqueens" complexity OR completion OR NP`
49. `site:math.stackexchange.com rooks "distinct differences" OR "no two on the same diagonal" "one direction" permutation NP-complete OR complexity queens "one diagonal"`
50. `"A note on the hardness of Skolem-type sequences" sciencedirect Nordh 2010`
51. `Gardner Gritzmann Prangenberg "On the computational complexity of reconstructing lattice sets from their X-rays" three directions NP-complete CONSISTENCY`
52. `"Queens" LinkedIn puzzle "NP-complete" colored regions one queen per row column region proof 2024 OR 2025 OR 2026`
53. `"Star Battle" puzzle NP-complete proof paper complexity "Two Not Touch"`
54. (a query in Russian; its words: queens problem, completion, NP-complete, "one diagonal" OR "semi-queens" OR "rooks with a diagonal", complexity)
55. `bipartite perfect matching "distinct differences" OR "distinct edge lengths" OR "distinct sums" labels NP-complete "numerical matching" rainbow difference coloring`
56. `"amazons" OR "superqueens" completion problem NP-complete n-amazons blocked squares complexity chess piece "completion" variants knights rooks bishops NP-complete`
57. `Irving Jerrum "Three-dimensional statistical data security problems" NP-complete binary three-dimensional contingency tables 0-1 line sums Latin square`
58. `Brualdi Fritscher "Hankel and Toeplitz X-rays of permutations" Linear Algebra and its Applications 449 abstract binary Skolem`
59. `Mikhailovskii "New explicit solution to the N-Queens Problem and its relation to the Millennium Problem" completion variants`
60. `"n-queens" "discrete tomography" OR "X-rays" permutation matrices diagonal sums "completion" NP-complete Gent Brunetti connection`
61. `Zaker "Maximum transversal in partial Latin squares and rainbow matchings" NP-complete abstract`
62. `Cavenagh Wanless "On the number of transversals in Cayley tables of cyclic groups" "i+j" matrix transversals non-cyclic abstract`
63. `"half-queens" OR "one-way queens" OR "queens with one diagonal" OR "rooks and one diagonal" non-attacking NP-complete OR complexity OR completion`
64. `"Latin array" OR "partial Latin square" transversal "NP-complete" "forbidden" OR "prescribed" cells transversal existence complexity rainbow perfect matching properly colored bipartite`
65. `"A survey of known results and research areas for n-queens" sciencedirect.com/science/article/pii Discrete Mathematics 309 2009`
66. `"orthomorphism" OR "complete mapping" "NP-complete" decide existence extension partial "cyclic group" OR "Z_n" restricted positions permutation "x -> f(x) - x"`
67. `"#P-complete" counting "semi-queens" OR "transversals" "cyclic Latin square" restricted cells OR completion OR "partial transversal" counting complexity`
68. `"permutation matrix" completion "diagonal sums" binary "at most one" per diagonal partial permutation NP-complete tomography "prescribed" queens one diagonal direction`
69. `non-attacking rooks "forbidden squares" additional constraint "no two on the same diagonal" NP-complete rook placement diagonal constraint complexity board restricted`
70. `Cadoli Schaerf "Partial solutions with unique completion" n-queens complexity completing partial solutions`
71. `"Improved asymptotic upper bound on the n-queens completion threshold" arXiv 2606.24400 abstract`
72. `Rusu "Maximum weight edge-constrained matchings" Discrete Applied Mathematics 156 2008 662-672 abstract`
73. `"edge-constrained matching" OR "coloured matchings in bipartite graphs" cited rainbow perfect matching colours "differences" OR "sums" of vertex labels NP-complete "Rusu" OR "Cameron" bipartite`

Queries 28, 37, 43, 47–49 are aimed at StackExchange and MathOverflow: the results did not contain a single question
or answer on the complexity of semi-queens, "rooks with distinct differences" or transversals of a cyclic square
with bans. Query 44 (Costas arrays) and query 66 (orthomorphisms) gave no complexity results.

## 2. Works citing Gent–Jefferson–Nightingale (2017): weak pieces, one direction of diagonals, the source of hardness

### Takeaway

The 66 citing works from OpenAlex contain neither a result about a piece weaker than the queen with one diagonal nor
an analysis of which constraint (rows, columns, diagonals) creates the hardness; the closest is the remark of the
MIT Hardness Group (2025) that the question of the hardness of queens completion on the torus is open. In Gent et al.
themselves, the intermediate problem excludes only difference diagonals, but the piece remains a queen and attacks
along both directions.

### Cited Findings

- OpenAlex: the paper of Gent et al. (W2752707359) has a citation counter of 72, the list contains 66 works of
  2018–2026. **[full text of the results]** —
  [OpenAlex](https://api.openalex.org/works?filter=cites:W2752707359&per-page=200&select=title,publication_year,doi,primary_location)
- Gent et al. (2017), the chain of reductions: Problem 5 is a set of instances of Problem 4 with empty D+ (only
  difference diagonals are excluded), connected by the condition "no sum diagonal is common to queens from different
  instances"; Problem 4 → Problem 3 is Theorem 19 (Definition 16: one pre-placed queen for each excluded diagonal);
  Problem 3 → completion is Theorem 13. **[full text]** —
  [eprints.whiterose.ac.uk](https://eprints.whiterose.ac.uk/141513/1/n_queens_jair.pdf)
- Glock, Munhá Correia, Sudakov, "The n-queens completion problem", Res. Math. Sci. 9 (2022): n/60 ≤ qc(n) ≤ n/4;
  about complexity only a reference to Gent et al.; a toroidal construction is used in Proposition 4.2; there are no
  semi-queens, rooks or "one diagonal"; the open questions are the asymptotics of the threshold, fractional
  completion, the number of completions, embedding into a larger board. **[full text, partly: characters 0–100
  thousand and 150–225 thousand of 225 thousand]** — [PMC9259550](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259550/)
- MIT Hardness Group (Brunner, Demaine, Gomez, Hecher, Zhang), "ETH Lower Bounds for n-Queens: Time Waits for
  Nobody" (2025): completion on an n×n board needs 2^{Ω(√n)} under ETH, with "holes" 2^{Ω(n)}; an O*(8^n)
  algorithm; a generalisation to "manifold" boards (grid, torus); among the open questions, whether the problem stays
  hard on the n×n torus. Rooks, semi-queens and the variant with one direction of diagonals are not mentioned at all;
  the gadgets transmit the signal along the diagonals of the queen, and there are no remarks on which lines of attack
  are needed for hardness; there is no tomography and no Latin squares either. **[full text]** —
  [erikdemaine.org](https://erikdemaine.org/papers/Queens_IWOCA2025/paper.pdf)
- Torggler et al., "A Quantum N-Queens Solver", Quantum 3 (2019): "excluded diagonals N-queens completion" is
  solved, with sets D+ and D− of both directions and fixed queens; NP-completeness by a reference to Gent et al.; no
  single direction and no weak pieces. **[full text]** — [arXiv 1803.00735](https://arxiv.org/pdf/1803.00735)
- Kunt, "The n-Queens Problem in Higher Dimensions" (arXiv 2406.06260, 2024): a survey and integer models for
  (n, d)-queens; rooks are mentioned as permutation matrices and Latin squares; the modular board after Pólya and
  Nudelman; in the part read there is nothing about the complexity of completion for weak pieces. **[full text,
  partly: the first 100 thousand characters of 1.1 million]** — [arXiv 2406.06260](https://arxiv.org/html/2406.06260v1)
- Mikhailovskii, "New explicit solution to the N-Queens Problem and its relation to the Millennium Problem"
  (arXiv 1805.07329, 2018): an explicit construction of placements and a conjecture that would imply polynomial
  completion; no variants with one diagonal, rooks or the torus. **[full text, partly: the first 100 thousand
  characters of 285 thousand]** — [ar5iv 1805.07329](https://ar5iv.labs.arxiv.org/html/1805.07329)
- Langlois-Rémillard, Müßig, "Maximum independent queen set on polyominoes is NP-complete" (arXiv 2607.24668,
  July 2026): INDQUEENS on polyominoes is NP-complete, the reduction preserves the number of solutions; counting the
  independent sets of rooks on polyominoes is #P-complete, although search is polynomial; there are no intermediate
  pieces. **[abstract]** — [arXiv 2607.24668](https://arxiv.org/abs/2607.24668)
- Langlois-Rémillard, Müßig, Roldán, "Complexity of chess domination problems", Res. Math. Sci. (2025): only rooks
  and queens on polyominoes and polycubes. **[abstract]** — [arXiv 2211.05651](https://arxiv.org/abs/2211.05651)
- Escamocher, O'Sullivan, "Leprechauns on the chessboard", Discrete Math. (2021): pieces stronger than the queen
  (the leprechaun of range k; range 2 is the amazon, also called the superqueen); there are no pieces weaker than the
  queen; about complexity only a reference to Gent et al. **[full text]** —
  [cora.ucc.ie](https://cora.ucc.ie/server/api/core/bitstreams/b4880912-31b3-4353-b5ed-e681edba84b1/content)
- Uejima, Masuda, Yamamoto, "Light Up variants are NP-complete", IEICE Trans. Inf. Syst. (2025): a variant of the
  Light Up puzzle with light in eight directions, as for a queen; NP-completeness from Circuit-SAT; no variants
  "row, column and one diagonal". **[abstract]** —
  [J-STAGE](https://www.jstage.jst.go.jp/article/transinf/advpub/0/advpub_2025FCP0003/_article/-char/ja)
- Halberstam, Lee, Schildkraut, "Modular n-queens in higher dimensions" (arXiv 2611.14754, November 2026): an
  existence criterion for placements on the modular board (Z/nZ)^d; nothing about complexity. **[abstract]** —
  [arXiv 2611.14754](https://arxiv.org/abs/2611.14754)
- Mata Ali, Mencia, "A QUBO Formulation for the Generalized LinkedIn Queens and Takuzu/Tango Game" (arXiv
  2410.06429): QUBO models for the LinkedIn Queens game; the abstract has neither a proof of NP-completeness nor a
  reference to one. **[abstract]** — [arXiv 2410.06429](https://arxiv.org/abs/2410.06429)

### Inferences

- By their titles the other works of the OpenAlex list do not concern the question: solvers and benchmarks (MILP,
  CP, QUBO, quantum annealing, Rydberg platforms, photonic optimisation, GPGPU, island models, Las Vegas, LLM and
  neurosymbolic methods), counting and the structure of solutions ("Counting N Queens", "Hidden Structure…",
  "Chasing First Queens…", "Finding First and Most-Beautiful Queens…"), queens graphs (spectrum, domination, "Art
  Gallery Problem with Rook and Queen Vision", the independence threshold for amazons), "Toroidal Hertzsprung's
  Problem", "Queens, Attack!", teaching and applied texts, two works with claims about P and NP. Their texts were not
  opened.
- In Gent et al. "one direction of excluded diagonals" is already present as a technical detail (Problem 5), but
  the connection between the gadgets goes through the second direction. Therefore a result for semi-queens is not
  obtained from their chain by simply crossing out the second direction; T3 is not covered by this work.
- The NP-completeness of LinkedIn Queens and Star Battle did not come up in the search (queries 23, 35, 52, 53); in
  these games there is a ban on adjacency and coloured regions instead of diagonals, so they do not concern
  semi-queens.

### Gaps

- The check of the citing works relies on OpenAlex (66 entries); Google Scholar has a longer list, but it is not
  accessible.
- For Kunt (2024), Mikhailovskii (2018), Glock et al. (2022) only part of the text was read; the statement "there is
  nothing about weak pieces" refers for them to the part read.
- The work "Improved asymptotic upper bound on the n-queens completion threshold" (arXiv 2606.24400) was found but
  not opened; by its title it is about the threshold of queens completion.

## 3. Equivalent formulations: transversals and orthomorphisms, permutations with distinct differences, Costas arrays, rainbow matchings

### Takeaway

Complexity results exist exactly under the names that were not in our list of equivalents: discrete tomography
with three directions, X-rays of permutations, Skolem sets, N3DM and NMTS with distinct numbers. In the literature
on Latin squares, orthomorphisms and rainbow matchings no complexity results for the "difference" colouring were
found; there are only combinatorial theorems on the completion of short partial transversals.

### Cited Findings

**Formulation (b): permutations with prescribed or distinct differences and sums.**

- Ikenmeyer, Mulmuley, Walter, "On vanishing of Kronecker coefficients", §5.1, the chain 3D MATCHING → … → RN3DM →
  RNMTS → PERMUTATION. RN3DM (Yu, 1996): given u_1,…,u_n and e, are there permutations λ, μ with
  j + λ(j) + u_μ(j) = e. RNMTS (Brunetti et al.): given 2 ≤ y_1 ≤ … ≤ y_n ≤ 2n with sum n(n+1), are there
  permutations σ, π with σ(k) + π(k) = y_k. PERMUTATION: the sums of a permutation matrix along the diagonals
  i + j = l equal given z_l. Repeated targets are allowed. **[full text]** — [arXiv 1507.02955](https://arxiv.org/pdf/1507.02955)
- Yu, Hoogeveen, Lenstra, "Minimizing makespan in a two-machine flow shop with delays and unit-time operations is
  NP-hard", J. Sched. 7 (2004) 333–348: the problem is strongly NP-hard already with unit operations; among the
  consequences is the strong NP-hardness of a strongly restricted version of Numerical 3-Dimensional Matching.
  **[abstract]** — [UU portal](https://research-portal.uu.nl/en/publications/minimizing-makespan-in-a-two-machine-flow-shop-with-delays-and-un/)
- Wikipedia: in this restricted version two of the three sets consist of the numbers from 1 to k. **[secondary
  source]** — [Wikipedia](https://en.wikipedia.org/wiki/Numerical_3-dimensional_matching)
- Nordh, "Perfect Skolem sets", Discrete Math. 308 (2008) 1653–1664: Theorem 15: a set of displacements is
  realised by a permutation of S_n if and only if {a_i + n} is a perfect extremal Skolem multiset; the NP-completeness
  of recognising such multisets follows from Brunetti et al.; the work of Bebeacua et al. studies an equivalent
  problem. **[full text]** — [arXiv math/0506155](https://arxiv.org/pdf/math/0506155)
- Nordh, "A note on X-rays of permutations and a problem of Brualdi and Fritscher" (arXiv 1707.03928, 2017),
  Proposition 4: extremal Skolem sets of size n correspond one-to-one to binary diagonal X-rays of n×n permutation
  matrices; for non-binary vectors recognition is NP-complete, and the existence of Skolem multisets is NP-complete
  (a reference to Nordh 2010). **[full text]** — [arXiv 1707.03928](https://arxiv.org/pdf/1707.03928)
- Nordh, "NP-completeness of generalized multi-Skolem sequences", Discrete Appl. Math. (2007): the existence question
  for generalised multi-Skolem sequences is NP-complete. **[abstract]** — [sciweavers](https://www.sciweavers.org/node/264994)
- Nordh, "A note on the hardness of Skolem-type sequences", Discrete Appl. Math. 158 (2010) 964–966: the record has
  only the bibliographic data and the keywords (NP-completeness, Skolem sequence, coupled task scheduling).
  **[abstract]** — [MaRDI](https://portal.mardi4nfdi.de/wiki/Publication:972331)

**Formulation (c): transversals of a cyclic Latin square, orthomorphisms, complete mappings.**

- Wanless, "Transversals in Latin squares: a survey" (2011): the survey has no statements on the NP-completeness of
  problems about transversals; §6.3: semiqueens (the variant of Vardi) and the connection of toroidal queens with
  transversals of the cyclic square; §7, footnote 17: the conclusions of Hsiang–Hsu–Shieh on the complexity of
  counting depend on whether n or the Cayley table is given as input; §5: the completion of short partial
  transversals in Z_n (Grüttmüller; Stones–Wanless) as a combinatorial question. **[full text]** —
  [users.monash.edu.au](https://users.monash.edu.au/~iwanless/papers/transurveyBCC.pdf)
- Kuhl, McGinn, Schroeder, "Completing partial transversals of Cayley tables of Abelian groups", Electron. J.
  Combin. 28(3) (2021) #P3.60: for an abelian group of odd order n and k ∈ {2, 3} every partial transversal of length
  k can be completed if and only if n > 3k − 1 or n ∈ {k, k+1}; the conjecture of Grüttmüller for general k is open;
  not a word about computational complexity. **[full text]** —
  [combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i3p60/pdf/)
- Cavenagh, Wanless, "On the number of transversals in Cayley tables of cyclic groups", Discrete Appl. Math. 158
  (2010) 136–146: an exponential lower bound on the number of transversals of the addition table modulo n for odd n;
  the same number counts orthomorphisms and placements of semi-queens on the torus; complexity is not discussed.
  **[abstract]** —
  [ANU](https://researchportalplus.anu.edu.au/en/publications/on-the-number-of-transversals-in-cayley-tables-of-cyclic-groups/)
- Montgomery, "Transversals in Latin squares" (a survey, 2024): the part read has not a single statement on
  computational complexity; queens are not mentioned. **[full text, partly: the first 100 thousand characters of
  311 thousand]** — [ar5iv 2406.19873](https://ar5iv.labs.arxiv.org/html/2406.19873)
- Eberhard, Manners, Mrazović, "Additive triples of bijections, or the toroidal semiqueens problem": the asymptotics
  of the number of additive triples of bijections (orthomorphisms of Z/nZ, semi-queens on the torus, transversals of
  the cyclic square); nothing about complexity. **[abstract]** — [arXiv 1510.05987](https://arxiv.org/abs/1510.05987)
- Bowtell, Keevash, "The n-queens problem" (arXiv 2109.08083): the number of toroidal placements of queens; the
  abstract has neither semi-queens nor complexity. **[abstract]** — [arXiv 2109.08083](https://arxiv.org/abs/2109.08083)

**Formulation (a): rainbow perfect matching.**

- Cameron, "Coloured matchings in bipartite graphs", Discrete Math. 169 (1997) 205–209: Theorem 3: in a bipartite
  graph in which each colour occurs on at most two edges, the existence of a perfect matching with pairwise
  different colours is NP-complete (with a reference to Itai–Rodeh, Itai et al., Valiant); Theorem 4: the same for
  the complete bipartite graph without a bound on the size of the colour classes; for the complete graph K_{n,n}
  with colours on at most two edges such a matching always exists (the theorem of Stein) and is found in O(n²).
  **[full text]** — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0012365X9600115X)
- Le, Pfender, "Complexity results for rainbow matchings", Theoret. Comput. Sci. (2014): results only on the
  maximum rainbow matching (APX-completeness on properly coloured paths, trees, 2-regular graphs; polynomial cases);
  of earlier complexity results only Itai–Rodeh–Tanimoto is named, where the colouring is not proper; the problem is
  called multiple choice matching [GT55] in Garey–Johnson; there are no arithmetically defined colourings.
  **[full text]** — [arXiv 1312.7253](https://arxiv.org/pdf/1312.7253)
- Rusu, "Maximum weight edge-constrained matchings", Discrete Appl. Math. 156 (2008) 662–672: only the record is
  available, with the keywords "3-degree bipartite graph", "maximum weight matching", "NP-completeness"; the list of
  cited works contains the work of Stein on transversals of Latin squares; the record says nothing about colourings
  given by differences or sums of labels. **[abstract]** — [MaRDI](https://portal.mardi4nfdi.de/wiki/Publication:2476253)
- Saito, Wu, Matsumoto, "Rainbow Perfect and Near-Perfect Matchings in Complete Graphs with Edges Colored by Circular
  Distance" (arXiv 2012.06083, 2020): the only work found on rainbow matchings with a "difference" colouring (the
  colour of an edge is the circular distance between the numbers of the vertices of the complete graph); a rainbow
  perfect matching exists exactly for n ≡ 0 or 2 (mod 8); the abstract says nothing about complexity, bipartite
  graphs or queens. **[abstract]** — [arXiv 2012.06083](https://arxiv.org/abs/2012.06083)
- Wikipedia "Rainbow matching": the only complexity statement is that the maximum rainbow matching is NP-hard already
  in edge-coloured bipartite graphs (after Garey–Johnson); colourings given by differences or sums of labels and the
  complexity of the existence of transversals are not there. **[secondary source]** —
  [Wikipedia](https://en.wikipedia.org/wiki/Rainbow_matching)
- Zaker, "Maximum transversal in partial Latin squares and rainbow matchings", Discrete Appl. Math. (2007):
  Theorem 2: it is NP-complete to decide whether a duplex (a partial Latin square in which each row, column and
  symbol occurs exactly twice) has a transversal of size k; Theorem 4: the same in terms of rainbow matchings.
  **[abstract (review)]** — [MaRDI](https://portal.mardi4nfdi.de/wiki/Publication:869577)

### Inferences

- The list of equivalent formulations in the paper should be extended: (d) binary X-rays of permutations and 0-1
  tomography with three directions; (e) extremal Skolem sets; (f) N3DM and NMTS (problems [SP16], [SP17] in
  Garey–Johnson) with pairwise distinct numbers; (g) transversals of the matrix with entries i + j without reduction
  modulo n.
- T2 is a special case of "a rainbow perfect matching in a properly coloured bipartite graph": the squares of one
  diagonal c − r form a matching. The general problem has long been NP-complete (Itai–Rodeh–Tanimoto, Cameron,
  Zaker), but its hardness does not transfer automatically to a special colouring; the transfer is given exactly by
  tomography and N3DM.
- Our Lemma 1 (matching with conflict pairs) after the normal form of Lemma 2 coincides with Theorem 3 of Cameron
  (each colour on two edges); it can be cited together with Itai–Rodeh–Tanimoto.
- The combinatorial analogue of the result of Glock et al. for semi-queens on the torus is the conjecture of
  Grüttmüller (length k can be completed for n > 3k − 1); it is worth mentioning next to open question 3 of the
  paper.

### Gaps

- The complexity of "extending a partial orthomorphism", "a transversal of the cyclic square over allowed cells" and
  "completing a Costas array" was not found in the literature (queries 22, 43, 44, 64, 66).
- The survey of Pokrovskiy on rainbow subgraphs was met only as a reference in other works and was not read; the
  survey of Montgomery was read to one third.
- The text of Rusu (2008) was not opened: the HAL page is closed by protection against automatic reading. By the
  title and keywords these are matchings with constraints on pairs of edges in bipartite graphs of degree 3, that
  is, the general, not the arithmetic, case. The works citing Rusu and Cameron were not gone through separately;
  among those found by the search none considers a bipartite graph with the colour "difference of the labels of the
  ends" from the point of view of complexity.
- The text of Nordh (2010) was not opened; which problems exactly are proved NP-complete there is known only from
  the reference to it in the note of Nordh (2017).
- Brualdi, Fritscher, "Hankel and Toeplitz X-rays of permutations", Linear Algebra Appl. 449 (2014) 350–380, is
  known only from the references in Nordh (2017) and Li–Liu–Yao (2026); the text itself was not opened.

## 4. Is the complexity of the problem "excluded diagonals of one direction" on the WHOLE board known? And of toroidal queens and toroidal semi-queens with completion?

### Takeaway

For the whole board it is known: the version with multiplicities (it is given how many rooks stand on each
diagonal) is NP-complete; the version "exactly n diagonals are given, one piece on each" is an open problem
(Brunetti et al. 2008; Nordh 2017, Problem 14), and there is a conjecture of 2005, checked up to n = 20, which
implies polynomiality. Our OQ1 in the general form was not found in the literature, but the same conjecture implies
that it is polynomial too. The complexity of completion on the torus was not found for queens (for the MIT Hardness
Group it is an open question) or for semi-queens.

### Cited Findings

**The whole board, one direction.**

- Brunetti et al. (2008): it is unknown whether RNMTS remains NP-hard on instances with strictly increasing targets
  γ_1 < γ_2 < … < γ_n (obtained by the second pass of the tool). **[full text]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- Nordh (2017), Problem 14: a polynomial algorithm for recognising binary diagonal (Toeplitz) X-rays of
  permutations is left as an open question; it follows at once from Conjecture 3. For doubly stochastic matrices the
  question is solved by linear programming. **[full text]** — [arXiv 1707.03928](https://arxiv.org/pdf/1707.03928)
- Ibid., Conjecture 3 (from Bebeacua et al.) in an equivalent form: (a_1 < … < a_n), 0 < a_i < 2n, are the numbers of
  the occupied diagonals of a permutation with a binary X-ray if and only if a_1 + … + a_k ≥ k² for all k with
  equality at k = n. Conjecture 2 (Nordh 2008): the same for extremal Skolem sets. Conjecture 17: a binary X-ray of a
  doubly stochastic matrix is realised by a permutation matrix. Conjectures 15 and 17 together imply Conjectures 3 and
  2. **[full text]** — [arXiv 1707.03928](https://arxiv.org/pdf/1707.03928)
- Nordh (2008): the general conjecture on perfect Skolem sets (Conjecture 8) was checked by a search for all sets of
  size at most 20; the extremal case is Conjecture 10, equivalent to Conjecture 4.2 of Bebeacua et al.; for multisets
  the conditions are insufficient (the example {4,4,4,8,8,8}), and Brunetti et al. imply that there are no simple
  necessary and sufficient conditions there if P ≠ NP. **[full text]** — [arXiv math/0506155](https://arxiv.org/pdf/math/0506155)
- Bebeacua et al. (2005): the number of binary X-rays is at most the number of score sequences of tournaments
  (A000571); the conjecture is that these numbers are equal (a bijection with the integer points of the polytope
  x_1 + … + x_i ≥ i², x_1 + … + x_n = n², x_{i+1} − x_i ≥ 1); without the binary condition the statement is false. In
  the arXiv version this is Conjecture 5, by the references of Nordh and Li–Liu–Yao Conjecture 4.2. **[full text]** —
  [arXiv math/0506334](https://arxiv.org/pdf/math/0506334)
- Li, Liu, Yao, "Binary X-rays of doubly stochastic matrices" (arXiv 2608.01442, August–September 2026): Theorem 1.7:
  every binary vector satisfying the necessary conditions is an X-ray of a doubly stochastic matrix (this solves
  Conjecture 15 of Nordh); the conjecture for permutation matrices (Conjecture 1.5; Conjecture 17 of Nordh) is called
  open; a doubly stochastic matrix of order 12 is given whose X-ray is not realised by a permutation, which refutes a
  strengthened generalisation. **[full text]** — [arXiv 2608.01442](https://arxiv.org/pdf/2608.01442)
- Li, Yao, "Binary X-rays of permutations" (an MIT UROP+ report, September 2025): an earlier version of the same
  result; the problem was suggested by Alex Postnikov; the recognition of an X-ray for integer sequences is called
  NP-complete with references to Gardner et al. and Brunetti et al. **[full text]** —
  [math.mit.edu](https://math.mit.edu/research/undergraduate/urop-plus/documents/2025/Li_Benjamin.pdf)
- Davis, Schroeder, "Relating tournaments and permutations with xrays" (arXiv 2606.21532, June 2026): from a
  permutation they build 1- and 2-tournaments with suitable score sequences; the conjecture on binary X-rays is not
  proved, a more general conjecture is proposed. **[abstract]** — [arXiv 2606.21532](https://arxiv.org/abs/2606.21532)

**Cylinder and torus.**

- Del Lungo, "Reconstructing permutation matrices from diagonal sums", Theoret. Comput. Sci. (2002): in the abstract,
  the reconstruction of a sum of k permutation matrices from diagonal sums is NP-complete; the variant where the
  matrices lie on a cylinder is solved in O(kn²) using a generalisation of Hall's theorem on finite abelian groups.
  **[abstract]** — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397502000154)
- MIT Hardness Group (2025): the hardness of queens completion on the n×n torus and the very existence of lower
  bounds for the torus are in the list of open questions. **[full text]** —
  [erikdemaine.org](https://erikdemaine.org/papers/Queens_IWOCA2025/paper.pdf)
- Gent et al. (2017): modular (toroidal) solutions are used only as a tool of the proof (Theorem 2 after Pólya,
  Lemma 7); there is no separate toroidal problem. **[full text]** —
  [eprints.whiterose.ac.uk](https://eprints.whiterose.ac.uk/141513/1/n_queens_jair.pdf)
- Bell, Stevens (2009): on the modular board f is a solution of the queens problem if and only if f and −f are
  complete mappings; n pieces with one (difference) diagonal fit on a cylindrical board exactly for odd n
  (Eickenscheidt). **[full text, partly]** — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0012365X07010394)
- Kuhl, McGinn, Schroeder (2021): for toroidal semi-queens (partial transversals of Cayley tables of abelian groups)
  only combinatorial completion thresholds are known. **[full text]** —
  [combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i3p60/pdf/)

### Inferences

- **OQ1 with "exactly n allowed diagonals" is a known open problem** (the strict RNMTS in Brunetti et al.;
  Problem 14 in Nordh; the binary conjecture in Bebeacua et al., Li–Liu–Yao). The paper must name and cite it, not
  formulate it as our own question.
- **If the conjecture on binary X-rays is true, OQ1 is polynomial also in the general form** (more than n allowed
  diagonals): one has to choose among the allowed numbers a_1 < … < a_n with partial sums at least k² and full sum
  n²; this is a dynamic program over the triple (current value, number chosen, sum), of the order of n⁴ steps. The
  conclusion is ours; it was not found in the literature. So NP-completeness of OQ1 should not be expected; a more
  precise wording is "OQ1 lies in P if the conjecture of Bebeacua–Mansour–Postnikov–Severini holds".
- **[own check]** A search for n ≤ 11 confirms the conjecture in the form of Conjecture 3: the numbers of placements
  1, 1, 3, 7, 23, 83, 405, 2113, 12657, 82297, 596483 agree with A099152, the numbers of binary X-rays are 1, 1, 2, 4,
  9, 22, 59, 167, 490, 1486, 4639, and the sets themselves agree with the sets given by the inequalities.
- **[own check]** The criterion based on the conjecture gave the same answer as the solver on all 2400 of our
  instances "excluded diagonals of one direction, whole board" from `queens/exdiag_*.csv` (n = 12: 900, of them 218
  without a solution; n = 16: 900, of them 170 without a solution; n = 20: 600, all with a solution); 0 discrepancies.
  For n ≤ 20 this must be so, since Nordh checked the conjecture up to size 20. So the difficulty of this row of
  Table 7.2 is a difficulty for search and CDCL, not a difficulty of the problem: all these instances are solved by
  the criterion in polynomial time. Script: `check_binary_xray_conjecture.py` in this folder.
- The distinction "a multiset is hard, a set is presumably easy" repeats three times: RNMTS, X-rays, Skolem
  sequences. For the paper this means that on the whole board the boundary is drawn not by the number of diagonal
  directions but by whether multiplicities are allowed.
- On the cylinder the variant "the numbers of pieces on each diagonal modulo n are given" is polynomial (Hall's
  theorem, Del Lungo); with pairwise distinct diagonals n must be odd. Our open question 2 (the torus with blocked
  squares) and the completion of toroidal semi-queens as complexity problems were not found in the literature.

### Gaps

- The full text of Del Lungo (2002) was not opened: only the abstract is available on ScienceDirect. It is unclear
  whether it discusses the binary case in the plane.
- The complexity of the completion of toroidal queens and toroidal semi-queens: not a single statement was found,
  except the formulation of the open question by the MIT Hardness Group (for queens).
- Up to which n the conjecture of Bebeacua et al. was checked in the works of 2005–2026, other than the bound 20 in
  Nordh (2008), is not stated.
- The scan of the paper of Yu–Hoogeveen–Lenstra (CWI) has no text layer; the definition of RN3DM is taken from the
  retellings in Ikenmeyer–Mulmuley–Walter and Brunetti et al. Whether their reduction needs repeated values u_j was not
  checked against the original; Brunetti et al. write directly that for strictly increasing targets the question is
  open.

## 5. Is the #P-completeness of counting the completions of semi-queens claimed anywhere?

### Takeaway

Not found. For the piece itself there is no statement, but it is almost trivial (inherited from the permanent), and
for equivalent problems there are solution-preserving reductions: N3DM with distinct numbers (2024) and 0-1
tomography (2008).

### Cited Findings

- MIT Hardness Group, "Tetris with Few Piece Types" (2024), Theorem 3.3: Numerical 3DM with distinct numbers is
  strongly ASP-complete, that is, the reductions are one-to-one on solutions; the introduction says that the
  distinctness of the numbers is needed for #P- and ASP-hardness. **[full text, partly]** —
  [ar5iv 2404.10712](https://ar5iv.labs.arxiv.org/html/2404.10712)
- Brunetti et al. (2008), Theorem 7: the transformation 0-1-CONSISTENCY_m → 0-1-CONSISTENCY(S1,…,Sm) is polynomial
  and preserves the number of solutions; the problem 0-1-UNIQUENESS (is there a second solution) is also
  NP-complete. **[full text]** — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- Hsiang, Hsu, Shieh, "On the hardness of counting problems of complete mappings", Discrete Math. 277 (2004)
  87–100: Theorem 2: counting the transversals and complete mappings of a closed structure with an identity is
  #P-complete (a reduction from the permanent of a 0/1 matrix, the input is the operation table); Theorem 5,
  Corollary 6.1, Theorem 7: for cyclic and abelian groups, for queens and toroidal queens counting is "outside #P",
  because the input is a single number n. There are no variants with a partial assignment or bans. **[full text]** —
  [NTU repository](https://scholars.lib.ntu.edu.tw/bitstream/123456789/119456/1/04.pdf)
- Gent et al. (2017): #P-completeness is proved for queens (Theorem 37, Corollary 38) by a chain of
  solution-preserving reductions from Restricted 1-in-3-SAT. **[full text]** —
  [eprints.whiterose.ac.uk](https://eprints.whiterose.ac.uk/141513/1/n_queens_jair.pdf)
- Langlois-Rémillard, Müßig (2026): counting the independent sets of rooks on polyominoes is #P-complete while search
  is polynomial: the same effect "for counting, hardness is present already for rooks". **[abstract]** —
  [arXiv 2607.24668](https://arxiv.org/abs/2607.24668)
- Alpers, Gritzmann (2018), Problem 3: it is open whether the counting version of CONSISTENCY with two directions is
  #P-complete. **[full text, partly]** — [arXiv 1809.06141](https://arxiv.org/pdf/1809.06141)

### Inferences

- Corollary 1 of the paper is correct and not stated literally anywhere, but there is little novelty in it: with an
  empty set of conflicts it is the permanent, and for a subboard with excluded diagonals the same follows from
  Theorem 3.3 (2024).
- The paper should state the difference from Hsiang–Hsu–Shieh: for them "outside #P" comes from the input being a
  single number; for us the input is a board with constraints, and counting lies in #P.

### Gaps

- A statement of the #P-completeness of counting for 0-1-CONSISTENCY with three directions was not found in explicit
  form: in the survey of Alpers–Gritzmann the class is named in Theorem 13, but its notation is distorted in the
  retelling of the tool, and for binary data we did not see a separate statement.
- The paper of Irving, Jerrum (SIAM J. Comput. 23 (1994) 170–184) was not opened; it is known only from the reference
  in Brunetti et al.
