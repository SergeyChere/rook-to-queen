# Tomography got ahead of the semi-queens, but the full board is free

> Translated into English on 20 Dec 2026; the Russian original is in the git history of this file. The problem
> names follow the English paper: Problem B (blocked squares), Problem C (completion), Problem E (excluded
> diagonals), CPM (perfect matching with conflict pairs). The theorem numbers are those of the paper version of
> 18 Dec 2026.

The main thesis of the paper, that NP-completeness appears already with the first diagonal, is not new: the
problem with excluded diagonals on a subboard (the first half of Theorem 3) coincides with the NP-complete problem
of the consistency of binary tomographic data in three directions (Brunetti, Del Lungo, Gritzmann, de Vries, 2008)
and with numerical three-dimensional matching with pairwise distinct numbers (Hulett, Will, Woeginger, 2008), and
the boundary "two directions of lines: P, three: NP-complete" has been known since 1999. Only the statements for
the full board were not found in the literature: blocked squares (Theorem 2) and completion (the second half of
Theorem 3), the filling lemma and the proof via a Sidon set; #P-completeness for semi-queens is not stated
literally, but it is almost trivial. So what can be claimed is the transfer of a known boundary to chess settings
with the full board and a new elementary proof, but not the boundary itself. The paper has no false references; a
few attributions need narrowing: for Itai, Rodeh and Tanimoto the pairs of edges intersect, for Gent and coauthors
the problem with excluded diagonals is hard only with given sets of rows and columns, the first proof of the
existence of placements was given by Pauls (1874), and the absence of transversals in a cyclic square of even
order is a result of Euler (1782). The thresholds for queens (κ ≈ 0.97 for blocked squares, d/n ≈ 1 for excluded
diagonals) were published in 2017; what remains new is the ladder from rooks to queens and the observations about
one diagonal. The first open question of the paper is a known open problem about binary X-rays of permutations,
and by a conjecture of 2005, checked up to n = 20, it is polynomial: the criterion from the conjecture agreed with
the solver on all 2400 instances of the paper, so the "difficulty of one diagonal" there is a difficulty of the
search, not of the problem. There are no complexity results about the toroidal board with bans; the sequence
A099152 has 23 known terms (up to n = 22, the last one added on 5 December 2026), but the counting method is
described only up to n = 18. The full list of corrections is in Section 6.

*How to read the tags of the level of checking (the state of the literature on 18 December 2026).*
**[FT-direct]**: the full text, read by the checker directly, the numbers of theorems and pages checked; **[FT]**:
the full text through the extraction tool (a retelling, recognition errors are possible; "partly": a part was
read); **[A]**: an abstract, a publisher's record or a bibliographic entry; **[S]**: a secondary source; **[O]**:
our own computation or conclusion, not literature (the scripts are in the notes folder). A tag refers to the
statement before it. The key places (the work of Brunetti and coauthors, three works on X-rays, the survey of
Wanless of 2007, the conjecture of Grüttmüller) were rechecked in a separate pass when the report was prepared,
and the scripts of our own checks were rerun; this is stated in the text.

## 1. The problem on a subboard was published in 2008; no statements for the full board were found

### Tomography with three directions and Problem E are one and the same problem

Theorem 1 of the work of Brunetti, Del Lungo, Gritzmann and de Vries (Theoretical Computer Science 406 (2008),
63–71) states: for m ≥ 3 pairwise linearly independent directions the problems 0-1-CONSISTENCY and
0-1-UNIQUENESS are NP-complete. The input is a number n and a value 0 or 1 for each line of each direction; the
question is whether there is a binary n × n matrix with these line sums **[FT: three consistent passes of the tool
and a control pass when the report was prepared; the abstract and the keywords: direct]**
([Brunetti et al., 2008](https://www.sciencedirect.com/science/article/pii/S0304397508004131)). Take the
directions (1,0), (0,1), (1,1) and denote by R, C and D′ the rows, columns and diagonals with value 1. If these
sets have different sizes, the answer is "no"; if equal, the solutions are exactly the admissible sets of
semi-queens, one in each row of R and each column of C, not standing on diagonals outside D′. This gives an
instance of Problem E of the paper with D equal to the complement of D′, so **the NP-hardness of Problem E follows
from the work of 2008 without a new argument** **[O]**. The published proof goes from three-dimensional binary
tables with line sums 0 and 1 (their NP-completeness is Irving and Jerrum, 1994 **[S]**) through a lifting of the
dimension and a projection onto the plane, and the projection preserves the number of solutions (Theorem 7)
**[FT]**.

A second form of the same problem is NUMERICAL 3-DIMENSIONAL MATCHING with pairwise distinct numbers. The equality
x + y + z = t is equivalent to (t − y) − x = z: the numbers of the first set serve as rows, the numbers t − y as
columns, the numbers of the third set as allowed diagonals **[O]**. The strong NP-hardness of the variant in which
the three input sets have no repetitions and do not intersect is given by Corollary 8 of the note of Hulett, Will
and Woeginger (Operations Research Letters 36(5) (2008), 594–596) **[S: Wikipedia; the same attribution is in the
paper of the MIT Hardness Group; the original was not opened, the MaRDI record confirms only the authors, the
journal, the year and the DOI]** ([Wikipedia](https://en.wikipedia.org/wiki/Numerical_3-dimensional_matching),
[MaRDI](https://portal.mardi4nfdi.de/wiki/Publication:957360)). Strong hardness means a board of polynomial size.
In 2024 the MIT Hardness Group proved for this variant strong ASP-completeness, that is, reductions that are
one-to-one on solutions (Theorem 3.3) **[FT partly: 200 of 572 thousand characters]**
([MIT Hardness Group, 2024](https://ar5iv.labs.arxiv.org/html/2404.10712)); from this the hardness of counting
also follows for Problem E.

The thesis of the paper itself is a known boundary of discrete tomography. For finite lattice sets given by line
sums, consistency, uniqueness and reconstruction are polynomial for two directions and NP-complete (or
NP-equivalent) for three or more: Gardner, Gritzmann and Prangenberg, Discrete Mathematics 202 (1999), 45–71
**[A]** ([TUM portal](https://portal.fis.tum.de/en/publications/on-the-computational-complexity-of-reconstructing-lattice-sets-fr/)).
The survey of Alpers and Gritzmann repeats the boundary (Theorem 13) and connects it with the loss of total
unimodularity at the third direction **[FT partly]** ([arXiv 1809.06141](https://arxiv.org/pdf/1809.06141)). The
work of 2008 transfers the boundary to data of zeros and ones; rooks with bans are exactly two directions,
semi-queens three.

The literature on X-rays of permutations names semi-queens almost directly. Bebeacua, Mansour, Postnikov and
Severini (2005) describe the count of binary X-rays as a queens problem in which the pieces do not attack each
other along one diagonal direction; they call the recognition of an X-ray NP-complete and the problem on the
cylinder polynomial **[FT; confirmed by a control pass]** ([arXiv math/0506334](https://arxiv.org/pdf/math/0506334)).
The OEIS entry A099152 presents the same sequence as a modified queens problem **[FT of the entry]**
([OEIS A099152](https://oeis.org/A099152)). In the work of 2008 the queens problem is in the abstract and in the
keywords **[direct]**, and Corollary 3 is the closest published relative of Problem C: a partial permutation
matrix has to be completed with prescribed numbers of pieces on the diagonals **[FT]**. It differs from the
completion of semi-queens in the constraint itself: there the number of pieces on each diagonal is prescribed,
while in Problem C a diagonal holds at most one piece and no diagonal is mandatory **[O]**.

### The search found no statements for the full board

The statements of Theorem 2 and of Problem C were not found in chess terms or in any other terms. The search
included **73 queries** (six of them aimed at StackExchange and MathOverflow) and a look at **66 works** citing
Gent, Jefferson and Nightingale, from the OpenAlex list with a counter of 72 **[FT of the results; the works
themselves mostly by their titles]**
([OpenAlex](https://api.openalex.org/works?filter=cites:W2752707359&per-page=200&select=title,publication_year,doi,primary_location)).
None of these works has a piece weaker than the queen with one diagonal or an analysis of which constraint
creates the hardness; the closest is the open question of the MIT Hardness Group about the hardness of completion
on the torus **[FT]** ([Brunner et al., 2025](https://erikdemaine.org/papers/Queens_IWOCA2025/paper.pdf)). The
passage from Problem E to the full board requires filling the rest of the board with forced pieces and putting
"excluding" pieces on the diagonals of D; this is Lemma 5 and the construction of Theorem 3. For queens the same
trick was published in 2017 (Definition 16, Theorems 19 and 13) **[FT-direct]**
([Gent et al., 2017](https://eprints.whiterose.ac.uk/141513/1/n_queens_jair.pdf)); for semi-queens the padding is
not published.

The two literatures do not see each other. The reference list of Gent and coauthors has neither the work of 2008,
nor Gardner–Gritzmann–Prangenberg, nor tomography at all **[FT]**, and the works on tomography and X-rays do not
cite Gent. The connection "queens completion ↔ tomography with binary data" was not found in explicit form, and it
can be stated in the paper as our own observation **[O]**.

Corollary 1 (#P-completeness) is not stated literally anywhere, but there is little novelty in it: with an empty
set of pairs it is the permanent, and for a subboard the same follows from Theorem 3.3 (2024) and from the
solution-preserving transformation of 2008. Hsiang, Hsu and Shieh proved the #P-completeness of counting
transversals for a structure given by an operation table, and for cyclic groups and queens they placed counting
outside #P only because the input there is a single number n **[FT, OCR copy]**
([Hsiang, Hsu, Shieh, 2004](https://scholars.lib.ntu.edu.tw/bitstream/123456789/119456/1/04.pdf)). This does not
contradict the statements of the paper: its input is a board with constraints.

The literature on rainbow matchings and Latin squares has no complexity results for the "difference" colouring.
Theorem 2 is a special case of a rainbow perfect matching in a properly coloured bipartite graph: the squares of
one diagonal form a matching. The general problem has long been NP-complete, but its hardness does not transfer by
itself to an arithmetically defined colouring; the transfer is given precisely by tomography and numerical
matching **[O]**. The surveys of Wanless (2007, 2011) and Montgomery (2024) contain no statements on the complexity
of the existence of transversals **[FT; Montgomery partly]**
([Wanless, 2011](https://users.monash.edu.au/~iwanless/papers/transurveyBCC.pdf),
[Montgomery, 2024](https://arxiv.org/pdf/2406.19873)), and Lee in November 2026 writes about colourings coming
from Latin squares: "we know of no such result" **[FT partly]** ([Lee, 2026](https://arxiv.org/pdf/2611.12780)).

**Table 1. Verdict on the statements of the paper**

| statement of the paper | found? | what is known | level of checking |
|---|---|---|---|
| Theorem 3, Problem E (subboard, excluded diagonals) | yes, in an equivalent formulation | 0-1-CONSISTENCY with three directions (2008); numerical three-dimensional matching with distinct numbers (2008) | FT through the tool; S |
| The thesis "the boundary lies between rooks and the first diagonal" | yes, for problems with prescribed line sums | two directions P, three NP-complete (1999; binary data 2008) | A; FT |
| Theorem 2 (blocked squares, full board) | no | follows from Problem E by padding the board; the padding for semi-queens is not published | 73 queries, 66 citing works |
| Theorem 3, Problem C (completion) | no | the closest is Corollary 3 of the work of 2008 (a different constraint); for queens, Gent et al. (2017) | FT; FT-direct |
| Corollary 1 (#P-completeness) | no | almost trivial (the permanent); for a subboard, the solution-preserving reductions of 2008 and 2024 | FT, partly |
| Anything contradicting Theorems 2, 3 and Corollary 1 | no | the conjecture on binary X-rays concerns only the whole board and does not contradict the theorems | FT |

### What can be claimed is the transfer to the full board and a new proof, but not the boundary

The sentence of the abstract "we did not find this result in the literature" must be replaced: for half of the
main result it is wrong. The correct position of the paper is this: the boundary is known in discrete tomography
(1999, 2008); the paper transfers it to chess settings with the full board (blocked squares and completion) and
gives an elementary proof from satisfiability via matching with conflict pairs and a Sidon set, while the
published proofs go from three-dimensional binary tables and problems of the 3-PARTITION type. The remaining
novelty is modest, and this should be said plainly: the passage from a subboard to the full board is a technical
padding, an analogue of the one made for queens in 2017, and a referee familiar with tomography will consider
Theorems 2 and 3 a consequence of a known result and a standard trick. What has value of its own is the bridge
between two unconnected literatures and a short proof checked by code.

Three caveats limit the reliability of the verdict. The original source Hulett–Will–Woeginger was not opened: the
number "Corollary 8" is known only from Wikipedia. The body of the paper of Brunetti and coauthors was read through
the tool (the statements agree between passes and with the retellings in Li–Liu–Yao, Bebeacua and coauthors and
Nordh), so Theorem 1, Theorem 2 and Corollary 3 must be read in the PDF by eye before being cited. Finally, "not
found" does not prove absence: the search went over open texts and search results, theses and closed journals may
have been missed, and the full list of Google Scholar citations is not accessible.

## 2. The references are correct in substance; Lemma 1, the "whole board" in Gent and the priorities need narrowing

### History of the queens problem: Pauls was first, and "there is no formula" is not a result of Simkin

According to the survey of Bell and Stevens, the first proof of the existence of a placement for all n > 3 was
given by Pauls in 1874 (Theorem 3 of the survey), not by Ahrens, to whom it is usually attributed **[FT partly: the
first 100 thousand characters]** ([Bell, Stevens, 2009](https://www.sciencedirect.com/science/article/pii/S0012365X07010394)).
Bowtell and Keevash state the same in their introduction: a placement exists if and only if n differs from 2 and 3
**[FT-direct]** ([arXiv 2109.08083](https://arxiv.org/html/2109.08083v1)). The row of Table 1.1 with the sources of
1969 and 1991 gives the impression that the result was obtained then, and it misses n = 1. The work of Hoffman,
Loessi and Moore appeared in Mathematics Magazine 42(2) (1969), 66–72 **[S]**
([the bibliography of Kosters](https://liacs.leidenuniv.nl/~kosterswa/nqueens/)); the note of Bernhardsson takes
one page (ACM SIGART Bulletin 2(2) (1991), p. 7), and its reference list has only two works, the algorithm of Sosic
and Gu and the paper of 1969 **[A]** ([Scilit](https://scilit.com/publications/1203db460c006b11ba841e7d92a6a568)).
The full texts of both works could not be obtained, so the "explicit formula" is confirmed by the abstract and
secondary sources, and the "linear time" from the author's reviews is our own consequence: the sources speak only
of an explicit construction. The remark "NP-hard only if P = NP" and the words that the problem has often been
wrongly called NP-hard are in Gent and coauthors on p. 816 **[FT-direct]**
([the text of the paper](https://object.cloud.sdsc.edu/v1/AUTH_da4962d3368042ac8337e2dfdd3e7bf3/ml-papers-txt/JAIR/2017/complexity_of_nqueens_completion__63dfd385.txt)).

The formulas of Simkin are cited correctly: there is a constant α, 1.94 < α < 1.9449, with Q(n)^(1/n)/n → e^(−α)
(Theorem 1.1) **[FT partly; the abstract: direct]** ([arXiv 2107.13460](https://arxiv.org/abs/2107.13460)). The
journal version is Advances in Mathematics 427 (2023), article 109127 **[S: the reference lists of two works of
2026; the DOI is not confirmed]** ([arXiv 2611.14754](https://arxiv.org/pdf/2611.14754)). The words "there is no
exact formula" are not a result of Simkin: Gent and coauthors report that the exact values are known up to n = 27
and leave the question of a closed formula open **[FT-direct]**; the OEIS entry A000170 now shows values up to
n = 30 **[FT of the page; the new terms were not rechecked]** ([OEIS A000170](https://oeis.org/A000170)). Nobel,
Agrawal and Boyd narrowed the interval to α ∈ [1.944000752; 1.944001082] **[FT]**
([Nobel et al., 2023](https://web.stanford.edu/~boyd/papers/pdf/n_queens.pdf)).

Theorem 1.2 of Glock, Munhá Correia and Sudakov holds for all sufficiently large n: n/60 ≤ qc(n) ≤ n/4, where qc(n)
is the largest size for which every set of pairwise non-attacking queens can be completed **[FT-direct]**
([ar5iv 2111.11402](https://ar5iv.labs.arxiv.org/html/2111.11402)). The paper appeared in Research in the
Mathematical Sciences 9 (2022), issue 3, article 41 **[FT]** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259550/));
the sentence of Section 8 "n/60 pieces can always be completed" omits both conditions. The work of Bowtell and
Keevash remains a preprint as of December 2026 **[A; the author's page]** ([arXiv](https://arxiv.org/abs/2109.08083)),
and the definition of the semi-queen and the criterion "on the torus only for odd n" are given in it as known facts
(Section 1.3) **[FT-direct]**.

Two more related results need refining in the author's reviews. In Martin (2007) the board is rectangular, the
black squares serve as walls, the number of queens is part of the input, and the work remained a preprint **[FT]**
([arXiv cs/0701049](https://arxiv.org/pdf/cs/0701049)). The results of Langlois-Rémillard and coauthors split in
two: in the paper of 2025 NP-completeness is proved on polycubes of dimension three and higher for queens and for
rooks, while for queens on a polyomino it is proved only in the preprint of 2026; for rooks on a polyomino
recognition is polynomial, only counting is #P-complete **[A: direct; the theorems: FT]**
([arXiv 2211.05651](https://arxiv.org/abs/2211.05651), [arXiv 2607.24668](https://arxiv.org/abs/2607.24668)).

### Gent, Jefferson, Nightingale: the theorems are confirmed page by page, the "whole board" is not

A direct reading of the main text (pp. 815–843) confirms everything the paper takes from this work. Theorem 37
(stated on p. 836, proved on p. 837): n-Queens Completion is NP-complete and #P-complete; Corollary 38 (p. 837):
the same for Blocked n-Queens; the chain Restricted 1-in-3-SAT → Problem 5 → Problem 4 → Problem 3 → Problem 2
goes through Theorems 36, 23, 19 and 13, and each of the four theorems states a reduction that preserves the number
of solutions; the #P-complete source is Restricted 1-in-3-SAT (Theorem 4) **[FT-direct]**
([Gent et al., 2017](https://jair.org/index.php/jair/article/view/11079)). For the step from completion to blocked
squares the authors speak only of #P-hardness; the preservation of the number of solutions there is visible from
the construction, but this is a conclusion **[O]**.

There are three inaccuracies. The completeness of the Excluded Diagonals Problem is a sentence after the proof of
Theorem 37 and in the conclusion, not a numbered theorem, and it refers to Problem 4 with given sets of columns and
rows. For the special case "the whole board" the work has no complexity statement at all: the proof relies on the
sets of rows and columns being proper, and only the generator of Section 5.4 uses the whole board. Therefore **the
row of Table 7.2 "queens, excluded diagonals, whole board: NP-complete (Gent et al.)" attributes too much to the
source** **[FT-direct]**. The third inaccuracy is a nuance: the gadgets use both directions of diagonals in
different roles (the sum diagonals connect the gadgets, the difference diagonals are excluded inside the clause
gadget), but the authors do not claim that the second direction is necessary, and they do not consider pieces
weaker than the queen; one should write "use", not "require". Their Problem 5 already contains the exclusion of
difference diagonals only as a technical detail, but the connection between the gadgets goes through the second
direction, so a result for semi-queens cannot be obtained from their chain by crossing something out **[O]**.

The definitions differ in two details. In their Problem 2 the set P may contain diagonal attacks (the answer is then
"no"), while in Problem C of the paper P is admissible by assumption. They take the input size to be at least n
(p. 820) **[FT-direct]**; the membership of Problem C in NP depends on this convention, and the paper should name
it. The label "the text was read as a retelling" in Section 5 of the paper can be removed.

### Lemma 1: in Itai, Rodeh and Tanimoto the pairs of edges intersect

The reference is correct and confirmed by direct reading: Journal of the ACM 25(4), October 1978, 517–525;
Theorem 1 (RCM is NP-complete) and Theorem 2 (RPM, the variant with a perfect matching, is NP-complete) are on
p. 519 **[FT-direct]** ([Itai, Rodeh, Tanimoto, 1978](https://csaws.cs.technion.ac.il/~itai/publications/Algorithms/Tanimoto.pdf)).
The reduction goes from the satisfiability of a general CNF, the constraint sets are pairs of edges with bound 1,
and the construction of the paper coincides with the composition of these two theorems up to discarding isolated
vertices. The first publication is the talk of Itai and Rodeh at ICALP 1977 (LNCS 52, 258–268) with the same
Theorems 1 and 2; Tanimoto is not a coauthor there **[FT-direct]**
([Itai, Rodeh, 1977](https://rd.springer.com/content/pdf/10.1007/3-540-08342-1_20.pdf)). An essential caveat:
**the pairs in their construction intersect** (one edge belongs to several sets), so NP-completeness for disjoint
pairs, that is, Lemma 2(a) of the paper, does not follow from their work. This is noted independently by Rusu and
by Kelk with Stamoulis **[FT-direct]** ([Rusu, 2008](https://www.sciencedirect.com/science/article/pii/S0166218X07003563),
[Kelk, Stamoulis](https://arxiv.org/pdf/1801.07937)).

The statement about disjoint pairs coincides with the comment to problem GT55 (MULTIPLE CHOICE MATCHING) in the
book of Garey and Johnson: the problem remains NP-complete for bipartite graphs and sets of two edges. The exact
text of the book was not obtained; the wording was reconstructed from four consistent secondary sources **[S]**.
Rusu (Discrete Applied Mathematics 156(5) (2008), 662–672) writes that a proof of this comment apparently does not
exist in print (one of the references of the book is a private communication of Valiant) and gives the first
published proof for disjoint pairs: Theorem 1, bipartite graphs with degrees at most 3. But the goal there is a
matching of a given weight (19k/2 edges with sides of 10k vertices), not a perfect one **[FT-direct]**. Darmann,
Pferschy, Schauer and Woeginger proved hardness for the maximum, not the perfect, matching (Theorem 11 of the
preprint) **[FT-direct, preprint]** ([Darmann et al.](https://optimization-online.org/wp-content/uploads/2009/10/2422.pdf)),
and Cameron gives the variant with a perfect matching without proof (Theorem 3) **[FT]**
([Cameron, 1997](https://www.sciencedirect.com/science/article/pii/S0012365X9600115X)). Result: Lemmas 1 and 2 of
the paper together give a short self-contained proof of the comment to GT55 in full form (bipartite graph, disjoint
pairs, perfect matching); a published proof of exactly this variant was not found, and it should be presented
carefully, as a side observation **[O]**.

Two sentences of the review `RESEARCH_1.md` about related works are inaccurate. In Zaker, NP-complete is the
problem of a transversal of a given size k in a partial Latin square with two squares in each row and column
(Theorem 2) **[FT]** ([Zaker, 2007](https://www.sciencedirect.com/science/article/pii/S0166218X06003301)); a full
transversal is found there in polynomial time via 2-SAT **[O]**. In Le and Pfender, the largest rainbow matching is
hard, including on properly coloured paths **[FT]** ([Le, Pfender, 2014](https://arxiv.org/pdf/1312.7253)); the
perfect matching of a path is unique, so this result is not a precedent for a placement of n pieces **[O]**.

### Lemma 3: the paper of 1941 has one element fewer

The attribution is correct. Erdős and Turán, for a prime p, build the set a_k = 2pk + (k² mod p) with indices
k = 1, …, p − 1, that is, one element fewer than in Lemma 3; the property is defined via sums, and the proof
coincides with the one given in the paper **[FT: a scan with recognition noise]**
([scan of the paper](https://old.renyi.hu/~p_erdos/1941-01.pdf)). The bibliographic data: Journal of the London
Mathematical Society 16 (1941), 212–215 **[S: the Zentralblatt entry; FT: the survey of O'Bryant]**
([Zentralblatt](https://emis.muni.cz/classics/Erdos/cit/06107301.htm), [O'Bryant](https://arxiv.org/pdf/math/0407117)).
The form with zero, 0 ≤ a < p, occurs in the literature on Golomb rulers with a reference to Erdős and Turán
**[FT]** ([Dimitromanolakis, 2002](https://www.cs.toronto.edu/~apostol/golomb/main.pdf)). The condition p ≥ 3 is
needed only for the last step of the proof in the paper: our own check confirms both forms for all primes p ≤ 400,
including p = 2, while with the factor p instead of 2p the property fails starting from p = 11 **[O; the script was
rerun, the result reproduced]**. Replacing it by the denser sets of Singer, Bose or Ruzsa would only improve the
constant in the size of the board.

### Proposition 1: item (1) belongs to Euler, item (3) follows from a theorem of 1991

Item (1) is a result of Euler: the memoir E530 was published in 1782 **[A]**
([Euler Archive](https://scholarlycommons.pacific.edu/euler-works/530/)). In the survey of Wanless of 2011 it is
Theorem 2.2, a consequence of the "delta lemma" (Lemma 2.1), and the proof of the paper coincides with both **[FT]**
([Wanless, 2011](https://users.monash.edu.au/~iwanless/papers/transurveyBCC.pdf)). In the survey of 2007, which is
in the reference list of the paper, the same fact is presented as a consequence of Maillet's theorem without
mentioning Euler **[FT; confirmed by a control pass]** ([arXiv 0903.5142](https://arxiv.org/pdf/0903.5142)), so the
word "known" needs the survey of 2011. A generalisation is Theorem 5 of Hall and Paige: a group with a nontrivial
cyclic Sylow 2-subgroup has no complete mapping **[FT]**
([Hall, Paige, 1955](https://msp.org/pjm/1955/5-4/pjm-v5-n4-p07-s.pdf)). Bell and Stevens also give an older chess
variant: n pieces attacking only along the difference diagonals fit on a cylindrical board exactly for odd n
(Eickenscheidt) **[FT partly]**.

Item (3) was not found literally in the literature (25 queries), but it follows from known results. By Moorhouse
(Designs, Codes and Cryptography 1 (1991), 7–29) the dependencies over GF(p) between the lines of a 3-net are given
by characters (Theorem 4.2), and Corollary 4.3 singles out exactly the case n ≡ 2 (mod 4) **[FT]**
([Moorhouse, 1991](https://ericmoorhouse.org/pub/loop1.pdf)). The exact statement is this: the system is
inconsistent modulo m if and only if m is divisible by 2^(v₂(n)), the largest power of two dividing n **[O: a
derivation and a direct computation for n from 2 to 40]**. Hence item (3) of the paper is correct, while the
working sentence of the repository "for n ≡ 0 (mod 4) there is a contradiction only modulo 4" is wrong for n
divisible by 8: the modulus 8, 16 and so on is needed there. The text of the paper itself does not have this
sentence; it stands in `queens/LADDER.md`, `queens/PREDICTIONS2.md` and `MILESTONES.md`.

The numbers and formulas about the torus from the author's review are confirmed. A006717 = 1, 3, 15, 133, 2025,
37851, 1030367, … for boards with side 1, 3, 5, … **[FT of the entry; O: a search up to n = 11]**
([OEIS A006717](https://oeis.org/A006717)); the number of placements of semi-queens on the torus for odd n equals
(e^(−1/2) + o(1))·n!²/n^(n−1): Theorem 1.2 of the work of Eberhard, Manners and Mrazović, Journal of the European
Mathematical Society 21(2) (2019), 441–463 **[FT; the journal record]** ([arXiv 1510.05987](https://arxiv.org/pdf/1510.05987),
[EMS Press](https://ems.press/journals/jems/articles/15797)).

### The permanent and #P: the theorem of Valiant is confirmed, the kind of reductions should be named

The reference is correct: Theoretical Computer Science 8(2) (1979), 189–201; Theorem 1 in its exact wording (p. 194)
states the #P-completeness of computing the permanent of a (0,1)-matrix **[FT-direct; the issue number: S]**
([Valiant, 1979](https://sites.math.washington.edu/~billey/colombia/references/valiant.permanent.1979pdf.pdf)).
Completeness is understood with respect to polynomial reductions with an oracle; the correspondence with perfect
matchings of a bipartite graph is called natural in the paper of Valiant and is not stated as a separate theorem.
Corollary 1 is correct in the same sense, because the correspondence "perfect matchings ↔ placements" is
one-to-one **[O]**. For Theorem 1 of the paper the reference Hopcroft, Karp, SIAM Journal on Computing 2(4) (1973),
225–231, with the bound O((m + n)√n) is enough **[FT]**
([Hopcroft, Karp, 1973](https://web.eecs.umich.edu/~pettie/matching/Hopcroft-Karp-bipartite-matching.pdf)).

**Table 2. The reference list of the paper: the verdict on each entry and the exact bibliographic data**

| entry in the paper | verdict and level of checking | what it should be |
|---|---|---|
| Bernhardsson, ACM SIGART Bulletin 2(2), 1991 | correct; the page is missing. A (Scilit); the reference list of Gent et al.: FT-direct. The full text was not obtained | Bernhardsson B. Explicit solutions to the N-queens problem for all N. ACM SIGART Bulletin 2(2), 1991, 7. doi:10.1145/122319.122322 |
| Bell, Stevens, Discrete Mathematics 309(1), 2009 | correct; the pages are missing. A (the journal record) | …Discrete Mathematics 309(1), 2009, 1–31. doi:10.1016/j.disc.2007.12.043 |
| Bowtell, Keevash, arXiv 2109.08083, 2021 | correct; no journal publication found as of December 2026. A; the author's page | no changes |
| Colbourn, Discrete Applied Mathematics 8, 1984 | correct; the issue and pages are missing. FT (Theorem 3.5) | …Discrete Applied Mathematics 8(1), 1984, 25–30. doi:10.1016/0166-218X(84)90075-1 |
| Erdős, Turán, J. London Math. Soc. 16, 1941 | correct; the pages are missing. Pages: S and FT; DOI: S (Wikipedia) | …Journal of the London Mathematical Society 16(4), 1941, 212–215. doi:10.1112/jlms/s1-16.4.212 |
| Gent, Jefferson, Nightingale, JAIR 59, 2017, 815–848 | correct. FT-direct | no changes; optionally doi:10.1613/jair.5512 |
| Glock, Munhá Correia, Sudakov, arXiv 2111.11402, 2022 | outdated: there is a journal version. FT (PMC) | …Research in the Mathematical Sciences 9(3), 2022, article 41. doi:10.1007/s40687-022-00335-1 |
| Hoffman, Loessi, Moore, Mathematics Magazine, 1969 | the volume and pages are missing. S. The full text was not obtained | …Mathematics Magazine 42(2), 1969, 66–72. doi:10.2307/2689192 (the JSTOR DOI) |
| Itai, Rodeh, Tanimoto, JACM 25(4), 1978, 517–525 | correct. FT-direct. The DOI 10.1145/322092.322093 is given in the notes from memory and was not checked | no changes; add the ICALP 1977 talk (Table 6) |
| Le, Pfender, Theoretical Computer Science, 2014 | the volume and pages are missing. A | …Theoretical Computer Science 524, 2014, 27–33. doi:10.1016/j.tcs.2013.12.013 |
| Simkin, arXiv 2107.13460, 2021 | outdated: there is a journal version. S (two reference lists of 2026); the DOI is not confirmed | Simkin M. The number of n-queens configurations. Advances in Mathematics 427, 2023, article 109127 |
| Valiant, Theoretical Computer Science 8, 1979 | correct; the issue and pages are missing. FT-direct; the issue: S. The DOI 10.1016/0304-3975(79)90044-6 was taken from the PII code and not checked | …Theoretical Computer Science 8(2), 1979, 189–201 |
| Wanless, Quasigroups and Related Systems 15, 2007 | correct; the pages are missing. FT (the running head of the arXiv version: 169–190; one copy has the preliminary pagination 11–33; not checked against the journal website) | …Quasigroups and Related Systems 15, 2007, 169–190; add the survey of 2011 (Table 6) |
| Zaker, Discrete Applied Mathematics, 2007 | the volume and pages are missing. FT | …Discrete Applied Mathematics 155(4), 2007, 558–565. doi:10.1016/j.dam.2006.08.002 |

One more remark on the list came from reading the sources of the paper **[O]**: seven entries (Bell–Stevens,
Bowtell–Keevash, Colbourn, Glock and coauthors, Le–Pfender, Wanless, Zaker) are not cited even once in the text of
either version. The corrections of Section 6 introduce references to all seven.

## 3. The thresholds for queens were published in 2017; what is new is the ladder, one diagonal and the share of "invisible" instances

Both threshold observations of the paper for queens are already in Section 5 of the work of Gent, Jefferson and
Nightingale. There each point has 1000 random instances, and three solvers are used: Lingeling, Minion and a
special search on bit masks. For blocked squares the generator leaves at least four free squares in each row and
column; the transition "solvable to unsolvable" lies at κ ≈ 0.97, that is, at about 6.5·n^0.03 free squares per
row, and it coincides with the peak of difficulty; the sizes reached are n ≤ 60 for the SAT solver (a peak mean of
681.9 s and about 3.5·10⁶ nodes), 40 for Minion and 35 for the search **[FT, three passes; FT-direct]**
([Gent et al., 2017](https://eprints.whiterose.ac.uk/141513/1/n_queens_jair.pdf)). For excluded diagonals the
generator uses the whole board and both directions; the transition lies at d/n ≈ 1 for sizes from 10 to 21, the
authors could not go further and write directly that they do not know whether the picture persists for large n.
The natural generator for completion did not give consistently hard instances, and the authors call these results
preliminary.

The measurements of the paper agree with this and are not new in this part. The threshold p ≈ c/n with c ≈ 6.8–7.3
(`queens/LADDER.md`) coincides with the formula 6.5·n^0.03, which gives about 7.1 for n = 20 and 7.3 for n = 40
**[O]**; the threshold 0.87–0.91 for queens with excluded diagonals and the ceiling n ≈ 20 repeat their Figure 11.
The costs also agree in order of magnitude: about 3.5·10⁶ Lingeling nodes on average at n = 60 against 1.08·10⁶
search steps as a median at n = 56, although a mean and a median and different solvers are not directly
comparable. The generators differ: the paper does not discard empty and almost empty lines, and it is exactly these
that its "local check" catches; this must be stated when comparing thresholds and shares of cheap refutations. The
numbers of CaDiCaL conflicts depend on the encoding of the "at most one" constraints: Subercaseaux, Przybocki and
Heule obtained, on 1584 encodings of the colouring of the queens graph, times for n = 8 from less than 20 ms to
76.82 core-hours **[FT]** ([Subercaseaux et al., 2026](https://easychair.org/publications/paper/xnQT/download)), so
the paper must name its encoding.

After 2017 no systematic repetitions of these experiments were found: among the roughly 60 citing works in the
Semantic Scholar list no title points to a reproduction of Section 5 with modern solvers **[metadata only]**
([Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1613/jair.5512/citations?fields=title,year,venue,externalIds&limit=300)).
The main new work is theoretical: Brunner, Demaine, Gomez, Hecher and Zhang proved that under ETH completion on an
n × n board needs 2^Ω(√n), and on a board with squares where a queen cannot be placed but through which an attack
passes, 2^Ω(n); the upper bound is O\*(8^n) **[FT, two passes]**
([Brunner et al., 2025](https://erikdemaine.org/papers/Queens_IWOCA2025/paper.pdf)). Their "holes" are Problem B of
the paper for queens. Growth "by a factor of 2.3 per four squares of the side" means about 1.23^n ≈ 2^(0.30·n) and
lies between these bounds **[O]**; no published fit of the growth rate at the threshold was found, so the number
itself is apparently new. Ready instances and a generator for comparability are in CSPLib, problem 080 **[FT of
the page]** ([CSPLib](https://www.csplib.org/Problems/prob080/)).

The threshold law is explained by the first moment, but there is no rigorous theorem. From the asymptotics of
Simkin the expected number of surviving solutions equals one at p₁ ≈ e^α/n ≈ 6.99/n **[O from FT]**; κ = 1 in the
formula of Gent and coauthors means the same, only with the hypothetical constant 2.54 instead of the one proved
later. For finite n the first-moment threshold is lower: from the exact values of Q(n) in the OEIS, p₁·n ≈ 5.91 at
n = 20 and 6.21 at n = 30, so the measured threshold lies 10–15% higher **[O]**. No theorem on the threshold for the
appearance of a placement of queens or semi-queens in a random subset of squares was found. For rooks the threshold
is classical: (ln n + c)/n because of empty lines **[S: the account of Erdős–Rényi in Frieze and Pittel]**
([Frieze, Pittel, 2023](https://www.math.cmu.edu/~af1p/Texfiles/matchplusnon.pdf)). Hence a caveat: with independent
blocking of squares the law p ≈ c/n cannot be asymptotic, because the empty-line threshold overtakes 6.99/n at n of
the order of 370, and the share of locally refutable instances at the threshold tends to one in the limit **[O]**.
The law holds for n from tens to the first hundreds.

The easiness of one diagonal with randomly blocked squares is not described in the literature, and it has a simple
possible explanation. From the term a(22) of the sequence A099152, the first-moment threshold for semi-queens is
p₁·n ≈ 3.63 at n = 22, while the empty-line threshold there is about 4.15: the "global" threshold lies below the
"local" one, and unsolvability is almost always local. For queens there is a window between the thresholds where
there are no local obstacles any more and no solutions yet **[O: a hypothesis to be checked on the data of the
paper]**.

The observation about excluded diagonals is a natural example of the known gap between resolution and "counting".
The pigeonhole principle requires exponential resolution refutations (Haken, 1985), and the time of CDCL is bounded
from below by the length of a resolution refutation; cutting planes refute it in polynomial time (Cook, Coullard,
Turán, 1987) **[S: the survey of Buss and Nordström]**
([Buss, Nordström, 2021](https://www.csc.kth.se/~jakobn/research/ProofComplexityChapter.pdf)). Solvers based on CNF
do very badly on families that are infeasible already as a linear program, while a MIP solver sees such
infeasibility at the root **[FT]**
([Elffers et al., 2018](https://www.csc.kth.se/~jakobn/project-proofcplx/docs/CombinatorialBenchmarksPBsolvers_SAT.pdf),
[Devriendt et al., 2021](https://rd.springer.com/content/pdf/10.1007/s10601-020-09318-x.pdf)). This is exactly what
the row "one diagonal, excluded diagonals" shows: counting rejects 185 of 218 and 127 of 170 unsolvable instances,
while the search and CaDiCaL spend tens and hundreds of thousands of steps. The literature suggests a control
experiment: a pseudo-Boolean solver on the linear input or a SAT solver with recognition of cardinality
constraints. The check modulo 2 and the linear program complement each other rather than being nested: Tseitin
formulas are caught by parity but not by counting, the pigeonhole principle the other way round.

For the weakness of counting at the threshold there is a close published analogue. In the completion of Latin
squares the solution of the linear relaxation is almost integral away from the transition and sharply "breaks into
fractions" at it **[FT]** ([Leahu, Gomes, 2004](https://www.cs.cornell.edu/gomes/pdf/2004_leahu_cp_quality.pdf)); it is
worth citing next to the 90–93% "invisible" instances of queens. The exactness of counting for rooks is a classical
fact: all vertices of the bipartite perfect matching polytope are integral **[FT: the lecture notes of Goemans]**
([Goemans, 2007](https://math.mit.edu/~goemans/18433S07/matching-notes.pdf)); the agreement on 3300 instances checks
the implementation, not the statement. For the torus there are no empirical works at all; from the asymptotics of
the numbers of placements one gets first-moment thresholds of about 20.1/n for queens and 7.4/n for semi-queens
**[O from FT]**, which agrees with a wide window between the local and global thresholds.

**Table 3. The measurements of Section 7 of the paper and what is known about them**

| observation of the paper | what the literature has | conclusion |
|---|---|---|
| Rooks: counting is exact (3300 instances) | integrality of the matching polytope (FT); the threshold of random rooks (ln n + c)/n (S) | a known fact, the starting point of the ladder |
| Queens, blocked squares: threshold c ≈ 6.8–7.3; 90–93% invisible; growth by 2.3 per 4 squares | κ ≈ 0.97, about 6.5·n^0.03, n ≤ 60 (FT-direct); first moment 6.99/n (O); 2^Ω(n) under ETH and O\*(8^n) (FT) | the threshold is not new; the share of invisible instances and the fit of the growth were not found in the literature |
| One diagonal, blocked squares: 3–10% invisible, the search does not grow up to n = 40 | nothing; a possible explanation: the first moment is below the empty-line threshold (O) | a new observation, the explanation is a hypothesis |
| Queens, excluded diagonals: threshold 0.87–0.91, n ≤ 20 | d/n ≈ 1, n from 10 to 21, the authors did not go further (FT-direct) | not new |
| One diagonal, excluded diagonals: 43,607 steps at n = 16; counting rejects 75–85% | the variant does not occur; the gap "resolution versus cutting planes" is known (S); the problem is polynomial by a conjecture (Section 4) | new as an example; the difficulty is for the search, not for the problem |
| Torus: 6–34% and 65–100% invisible | no empirical or complexity works; first moment 7.4/n and 20.1/n (O) | new; caveats needed about small n and the condition gcd(n, 6) = 1 |

## 4. The first open question is a known problem about binary X-rays; there are no results about the torus

### On the whole board the multiplicities are hard, not the diagonal

For the whole board with one direction of diagonals the literature distinguishes two cases. If it is given how many
rooks stand on each diagonal, the problem is NP-complete: this is Theorem 2 of the work of 2008 (PERMUTATION with
nonnegative integer targets, a reduction from restricted numerical matching with target sums, RNMTS) **[FT]**
([Brunetti et al., 2008](https://www.sciencedirect.com/science/article/pii/S0304397508004131)). If exactly n
diagonals are given and each must hold one piece, the problem is open: the authors write that they do not know
whether RNMTS remains NP-hard with strictly increasing targets **[FT; confirmed by a control pass]**, and Nordh
leaves open a polynomial algorithm for recognising binary diagonal X-rays of permutations (Problem 14) and remarks
that it follows at once from the conjecture **[FT; confirmed by a control pass]**
([Nordh, 2017](https://arxiv.org/pdf/1707.03928)). The first open question of the paper with exactly n allowed
diagonals is exactly this problem, and it must be named and cited, not formulated as our own.

The conjecture of Bebeacua, Mansour, Postnikov and Severini gives an explicit criterion. In the equivalent form of
Nordh, numbers 0 < a_1 < … < a_n < 2n are the numbers of the occupied diagonals of some permutation with a binary
X-ray if and only if a_1 + … + a_k ≥ k² for all k with equality at k = n; necessity is obvious, sufficiency is the
conjecture **[FT]** ([Bebeacua et al., 2005](https://arxiv.org/pdf/math/0506334)). Nordh checked a more general
conjecture on perfect Skolem sets by a search for all sets of size at most 20 **[FT; confirmed by a control pass]**
([Nordh, 2008](https://arxiv.org/pdf/math/0506155)). Li, Liu and Yao in 2026 proved the analogue for doubly
stochastic matrices (their Theorem 1.7, which is Conjecture 15 of Nordh); the conjecture for permutation matrices
reduced to one remaining statement (a binary X-ray of a doubly stochastic matrix is realised by a permutation
matrix) and remains open, while without the binary condition this is false already for order 12 **[FT; confirmed
by a control pass]** ([Li, Liu, Yao, 2026](https://arxiv.org/pdf/2608.01442)).

**If the conjecture is true, the first open question of the paper is solved in polynomial time, also in the general
form** where there are more than n allowed diagonals: one has to choose among the allowed numbers a_1 < … < a_n with
partial sums at least k² and full sum n², and this is a dynamic program over the triple "current number, number
chosen, sum" of the order of n⁴ steps **[O; this conclusion was not found in the literature]**. Our own check
confirms it: a search for n ≤ 11 gives numbers of placements that agree with A099152 and sets of occupied diagonals
that agree with the given inequalities, and the criterion gives the same answer as the solver on all **2400
instances** of the row "one diagonal, excluded diagonals, whole board" (n = 12: 900, of them 218 without a
solution; n = 16: 900, of them 170; n = 20: 600, all with a solution), with no discrepancies **[O; the script
`check_binary_xray_conjecture.py` was rerun when the report was prepared, the result reproduced]**. For n ≤ 20 this
must be so, since the conjecture is checked up to size 20. So the difficulty of this row of Table 7.2 is a
difficulty for search and CDCL, not a difficulty of the problem, and NP-completeness should not be expected here.

The distinction "a multiset is hard, a set is presumably easy" repeats three times: in RNMTS, in X-rays and in
Skolem sequences. For the paper this means that on the whole board the boundary is drawn not by the number of
diagonal directions but by whether multiplicities are allowed **[O]**. There is a mirror gap for queens too: for
excluded diagonals of both directions on the whole board, NP-completeness is not claimed in the work of 2017
(Section 2), and the literature looked through has no other source for it.

### The torus with bans: not a single complexity result

The complexity of completion on the torus was not found for queens or for semi-queens. Brunner and coauthors
directly call the hardness on the n × n torus an open question **[FT]**
([Brunner et al., 2025](https://erikdemaine.org/papers/Queens_IWOCA2025/paper.pdf)). The only complexity result for
the torus concerns counting with n written in binary and says nothing about recognition **[FT]**
([Hsiang, Hsu, Shieh, 2004](https://scholars.lib.ntu.edu.tw/bitstream/123456789/119456/1/04.pdf)). On the torus with
n pieces the condition "at most one piece on each diagonal" is equivalent to "exactly one", so toroidal semi-queens
with blocked squares are the question of a transversal of a cyclic Latin square inside a given set of squares
**[O]**. Eleven queries about the complexity of such problems gave nothing, and no survey that was read calls even
the question "does a given Latin square have a transversal" NP-complete, polynomial or open.

Only neighbouring facts are known. On the cylinder the reconstruction of a sum of k permutation matrices from the
diagonal sums is solved in O(kn²) via a generalisation of Hall's theorem, while in the plane it is NP-complete
**[A]** ([Del Lungo, 2002](https://www.sciencedirect.com/science/article/pii/S0304397502000154)). The combinatorial
analogue of the result of Glock and coauthors for the torus is the conjecture of Grüttmüller: a partial transversal
of length k in the addition table modulo n can be completed if and only if n is odd and either n ∈ {k, k + 1} or
n ≥ 3k − 1; Kuhl, McGinn and Schroeder proved it for k = 2 and k = 3 **[A; the sign of the inequality was checked in
a separate pass, because the notes disagreed]**
([Kuhl et al., 2021](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v28i3p60)). It follows that on a
torus of odd side n ≥ 9 completion with three or fewer placed semi-queens is trivial: the answer is always "yes"
**[O: a conclusion from the abstract]**.

The planar reduction of the paper does not transfer to the torus directly: the forced filler pieces fix the set of
occupied diagonals, while in the construction with pairs of edges it changes from solution to solution **[O]**. A
possible way is the result of Müyesser and Pokrovskiy on when subsets of a large group are covered by a partial
transversal, together with the strong hardness of numerical matching with distinct numbers; but the theorem is
non-constructive and works for sufficiently large n, so this is a guess, not a found fact **[FT partly; O]**
([Müyesser, Pokrovskiy](https://arxiv.org/html/2204.09666)).

## 5. A099152: 23 terms and seven names, but the method is described only up to n = 18

The sequence A099152 counts the n × n permutation matrices whose sum along each diagonal of one direction is 0 or 1;
these are the placements of semi-queens on the ordinary board, the permutations with pairwise distinct p(i) − i,
and the transversals of the matrix with entries i + j. 23 terms are known, from n = 0 to n = 22: 1, 1, 1, 3, 7, 23,
83, 405, 2113, 12657, 82297, 596483, 4698655, 40071743, 367854835, 3622508685, 38027715185, 424060091065,
5006620130753, 62395131973755, 818456924866815, 11271715349614463, 162620408199641115; the entry is marked as
waiting for more terms **[FT of the entry]** ([OEIS A099152](https://oeis.org/A099152)).

**Table 4. Who obtained the terms of A099152, when and how (from the OEIS entry)**

| date | who | what was added | method from open sources |
|---|---|---|---|
| 16 Nov 2004 | Cecilia Bebeacua, Simone Severini | sequence created | not stated |
| 23 Nov 2004 | Ivica Kolar | more terms | not stated |
| 30 Jul 2010 | Ian Wanless | a(14)–a(18) | enumeration of transversals grouped by "types" (the paper of Cavenagh and Wanless) |
| 27 May 2011 | W. Schubert | a(19), a(20) | not stated; the author's archived page is not accessible |
| 26 Feb 2012 | W. Schubert | a(21) | not stated |
| 16 Sep 2018 | Joerg Arndt | a(0) = 1 | — |
| 5 Dec 2026 | Vladeta Jovovic | a(22) | not stated |

No addition in the OEIS names the method, the hardware or the computing time. The only program in the entry is a
recursion with memoisation on the state "row number, set of unused values, set of occupied diagonals"
(Jean-François Alcover, 2018, after a program of Alois P. Heinz); it prints the terms up to n = 12 **[FT of the
entry]**. The only published description of a count is the paper of Cavenagh and Wanless (Discrete Applied
Mathematics 158 (2010), 136–146): Table 2 gives for orders from 1 to 18 the number of transversals, the number of
"types", that is, of sets of used symbols, and the size of the largest type; the transversals were enumerated and
grouped by types, and for orders up to 13 the authors refer to earlier computations. There is no computing time and
no description of the program; the acknowledgements name the computing resources VPAC and Monash Sun Grid **[FT]**
([Cavenagh, Wanless, 2010](https://users.monash.edu.au/~iwanless/papers/bntransDAM.pdf)). By what method a(19)–a(22)
were obtained could not be established from open sources; the b-file and the edit history of the entry were not
looked at.

A closed formula exists but is useless for counting. Pratt wrote the number of placements of semi-queens as an
alternating sum of permanents over all (0,1)-matrices constant along the diagonals, with a time bound O(n·8^n) and
quadratic memory; the author himself calls the formulas impractical, and no new terms were computed with them
**[FT]** ([Pratt, 2016–2017](https://arxiv.org/pdf/1609.09585)). For n = 23 this is about 6·10^20 operations.

For the next term this gives a simple conclusion. The ratios of neighbouring terms grow almost linearly (13.117,
13.772 and 14.427 for n = 20, 21, 22), and a naive extrapolation gives a(23) ≈ 2.45·10^18; this is an
order-of-magnitude estimate **[O; the script `check_a099152.py` was rerun, the first 12 terms agree with the
OEIS]**. Enumerating solutions one by one is impossible at this number, and the symmetries give at most a factor of
four; a method counting classes is needed: a recursion with memoisation, as in the program from the OEIS, or a
count by types, as in Cavenagh and Wanless. A "type" in their sense is the set of occupied diagonals, that is, a
binary X-ray; our own search gives the numbers of such sets 1, 1, 2, 4, 9, 22, 59, 167, 490, 1486, 4639 for n from 1
to 11 **[O]**, and it is worth comparing them with their Table 2. The asymptotics of A099152 is absent from the
sources found: Simkin only names the enumeration of semi-queens as a problem to which his technique may apply
**[FT]** ([Simkin](https://ar5iv.labs.arxiv.org/html/2107.13460)). The toroidal analogue A006717 has its own
history: the terms for orders 27 and 29 were added in 2026, and on the torus there are tricks that the ordinary
board does not have **[FT of the entry]** ([OEIS A006717](https://oeis.org/A006717)).

## 6. List of corrections: 34 in the text of the paper, 35 in the reference list, 36 in the reviews

The line numbers refer to the files `queens_paper/src/queens_ru.md` (RU) and `queens_paper/src/queens_en.md` (EN)
in their version of 18 Dec 2026. Importance: **A**, the correction fixes an inaccuracy or an attribution; **B**, a
refinement or context. After the corrections the docx and pdf files must be rebuilt by the script `build.py`. In the
new wording, the reference to Hulett, Will and Woeginger rests on a secondary source, and the one to Garey and
Johnson on a retelling; both places must be checked against the originals before publication.

The tables of this section gave the wording for both versions of the paper. In this translation only the English
wording (EN) is kept; the Russian wording (RU) of each correction said the same and is in the git history of this
file.

**Table 5. Corrections of the text of the paper**

| No. | place | before | should become | importance and reason |
|---|---|---|---|---|
| P1 | Abstract, RU:9–10, EN:9–10 | "excluded diagonals (Gent, Jefferson, Nightingale, 2017)" | "excluded diagonals on a sub-board (Gent, Jefferson, Nightingale, 2017)" | B; Section 2 of the report |
| P2 | Abstract, RU:17–18, EN:18–19 | "We did not find this result in the literature, but the search was incomplete and the argument is elementary, so we do not claim novelty." | "For the sub-board problem this fact is known in other terms: consistency of binary tomographic data in three directions (Brunetti, Del Lungo, Gritzmann, de Vries, 2008) and numerical 3-dimensional matching with pairwise distinct numbers (Hulett, Will, Woeginger, 2008); the boundary "two line directions — P, three — NP-complete" has been known since 1999 (Gardner, Gritzmann, Prangenberg). We did not find the whole-board statements — blocked squares and completion — in the literature; for these we give a construction and an elementary proof." | A; Section 1 |
| P3 | Abstract, RU:20–21, EN:21 | "with excluded diagonals one diagonal is already hard." | "with excluded diagonals one diagonal is already hard for backtracking and for a CDCL solver, although under the conjecture on binary X-rays of permutations (verified up to n = 20) the whole-board problem itself is polynomial." | A; Section 4 |
| P4 | Table 1.1, row on existence, RU:29, EN:30 | "P: "yes" for n ≥ 4, a placement is given by a formula"; "Hoffman, Loessi, Moore (1969); Bernhardsson (1991)" | "P: "yes" for all n except 2 and 3; a placement is given by a formula"; "Pauls (1874), first proof, see Bell, Stevens (2009), Theorem 3; explicit constructions: Hoffman, Loessi, Moore (1969); Bernhardsson (1991)" | A; Section 2 |
| P5 | Table 1.1, row on the number of placements, RU:30, EN:31 | "no closed formula; asymptotics known"; "Simkin (2021)" | "exact values known only for small n; asymptotics known"; "Simkin (2023)" | A; Section 2 |
| P6 | Table 1.1, row on queens, RU:31, EN:32 | "Queens: completion, blocked squares, excluded diagonals"; "Gent, Jefferson, Nightingale (2017)" | "Queens: completion, blocked squares, excluded diagonals with prescribed sets of rows and columns"; "Gent, Jefferson, Nightingale (2017): Theorem 37, Corollary 38 and the remark after the proof of Theorem 37 (Problem 4)" | A; Section 2 |
| P7 | Table 1.1, a new row after RU:31, EN:32 | — | "Rows, columns and one diagonal direction; all prescribed line sums are 0 or 1"; "NP-complete; with two line directions — P"; "Brunetti, Del Lungo, Gritzmann, de Vries (2008); Gardner, Gritzmann, Prangenberg (1999)" | A; Section 1 |
| P8 | Table 1.2, row "rooks and one diagonal", RU:46, EN:48 | "**NP-complete (Theorems 2 and 3 of this paper)**" | "NP-complete: on a sub-board — Brunetti et al. (2008), Hulett, Will, Woeginger (2008); **on the whole board — Theorems 2 and 3 of this paper**" | A; Section 1 |
| P9 | Section 1.2, after RU:49–50, EN:51–52 | — | "For problems with prescribed line sums the same boundary is known in discrete tomography: two directions — P, three — NP-complete (Gardner, Gritzmann, Prangenberg, 1999; for 0/1 data — Brunetti et al., 2008)." | B; Section 1 |
| P10 | Section 1.3, RU:54–58, EN:56–61 | (a) "some sources were read through a summary, as marked in the review `RESEARCH_2.md`." (b) "We did not find the main result (Theorems 2 and 3) in the literature; the list of queries is in `RESEARCH_2.md`. Gent and co-authors consider queens only, and their constructions use both diagonal directions. Until full texts are read and the search is widened, we do not claim novelty." | (a) "the level of verification of every source (full text, abstract, secondary source) is given in the reviews." (b) "The statement of Theorem 3 about Problem E is known in other terms (Brunetti et al., 2008, Theorem 1; Hulett, Will, Woeginger, 2008). We did not find Theorem 2 and the statement of Theorem 3 about Problem C in the literature (check of 18 December 2026: 73 queries and 66 papers citing Gent and co-authors); this does not prove that no such results exist. Gent and co-authors consider queens only, and their constructions use both diagonal directions. We regard as our contribution the whole-board statements, the filling lemma and the elementary proof through a Sidon set." | A; Section 1 |
| P11 | Section 2, definition, RU:63, EN:66 | "is called a **semi-queen**." | "is called a **semi-queen** (semi-queen or semiqueen in the literature: Eberhard, Manners, Mrazović, 2019; Bowtell, Keevash, 2021). Placements of semi-queens are the permutations σ with pairwise distinct σ(i) − i, the permutation matrices with a binary diagonal X-ray (Bebeacua, Mansour, Postnikov, Severini, 2005) and the transversals of the matrix with entries i + j (Cavenagh, Wanless, 2010); their number is OEIS A099152." | B; Sections 1 and 5 |
| P12 | Section 2, end, RU:77, EN:80 | "All three are in NP: the certificate is the set of squares." | "We take the input size to be at least n (n is written in unary), as Gent and co-authors do (2017, p. 820); then all three problems are in NP: the certificate is the set of squares. Problem E is the analogue of their Problem 4 with one diagonal direction. In their Problem 2 the set P may contain diagonal attacks (the answer is then "no"); in Problem C the set P is admissible by definition." | B; the membership of Problem C in NP depends on the encoding |
| P13 | Section 3, proof of Theorem 1, RU:84, EN:87 | "found by the Hopcroft–Karp algorithm. ∎" | "found by the Hopcroft–Karp algorithm (Hopcroft, Karp, 1973) in O(n^2.5) time. ∎" | B; Section 2 |
| P14 | Section 3, RU:87–88, EN:90–91 | "For rooks the counting check (linear program) is exact: measured on 3300 instances, no discrepancy." | "For rooks the counting check (linear program) is exact: this is a classical fact — all vertices of the bipartite perfect matching polytope are integral (the constraint matrix is totally unimodular). The implementation was checked against this fact on 3300 instances, with no discrepancy." | A; a theorem was presented as a measurement. Only the lecture notes of Goemans were checked in the notes; a reference to a monograph must be chosen and checked |
| P15 | Section 4.1, a new paragraph after RU:100–101, EN:103–104 | — | "**What is known here.** The statement of Theorem 3 about Problem E is not new. When there are as many allowed diagonals as rows in R, it is the consistency problem for binary tomographic data in the directions (1,0), (0,1), (1,1), which is NP-complete by Brunetti, Del Lungo, Gritzmann and de Vries (2008, Theorem 1); it is also numerical 3-dimensional matching with pairwise distinct numbers, strongly NP-hard by Hulett, Will and Woeginger (2008). The published proofs start from three-dimensional binary tables and from problems of the 3-PARTITION type; ours starts from satisfiability and goes through matching with conflicting pairs and a Sidon set. The whole board (Theorem 2 and Problem C) needs in addition Lemma 5 and the excluder pieces; for queens the same device is used by Gent and co-authors (2017, Definition 16, Theorems 19 and 13). Hardness of counting for Problem E also follows from solution-preserving reductions (MIT Hardness Group, 2024, Theorem 3.3). #P-completeness in Corollary 1 is with respect to polynomial-time Turing reductions, as in Valiant (1979)." | A; Sections 1 and 2 |
| P16 | Section 4.2, RU:109 and 111, EN:112 and 114 | "**Lemma 1 (Itai, Rodeh, Tanimoto, 1978).**" and "*Proof (in our wording).*" | "**Lemma 1 (Itai, Rodeh, 1977; Itai, Rodeh, Tanimoto, 1978, Theorems 1 and 2).**" and "*Proof (it repeats their reduction from satisfiability; the pairs of edges in it may overlap).*" | A; Section 2 |
| P17 | Section 4.3, remark after the proof of Lemma 2, after RU:135, EN:138 | — | "**Remark.** NP-completeness of CPM for disjoint pairs is stated in the comment to problem GT55 (MULTIPLE CHOICE MATCHING) of Garey and Johnson (1979) and given without proof by Cameron (1997, Theorem 3); it does not follow from the proof of Itai, Rodeh and Tanimoto, because the pairs overlap there (Rusu, 2008). The published proofs for disjoint pairs concern matchings of a given size (Rusu, 2008, Theorem 1: bipartite graphs of degree at most 3) and maximum matchings (Darmann, Pferschy, Schauer, Woeginger, 2011). Lemmas 1 and 2 give a short proof for perfect matchings. Related results: maximum rainbow matching is hard already on properly coloured paths (Le, Pfender, 2014); deciding whether a partial Latin square with two cells in every row and column has a transversal of a given size is NP-complete (Zaker, 2007); completing a partial Latin square is NP-complete (Colbourn, 1984)." | A; Section 2. The text of GT55 must be checked against p. 203 of the book |
| P18 | Section 4.4, after the statement of Lemma 3, RU:141–142, EN:144–145 | — | "In the 1941 paper the indices run from 1 to p − 1 and the property is stated for sums; we add a_0 = 0 and use the equivalent formulation with differences." | B; Section 2 |
| P19 | Section 4.8, first item, RU:238, EN:246–247 | "The complexity of that variant is open." | "The complexity of that variant is open. With exactly n allowed diagonals it is a known open problem: recognising binary diagonal X-rays of permutations (Brunetti et al., 2008; Nordh, 2017, Problem 14). By the conjecture of Bebeacua, Mansour, Postnikov and Severini (2005), the diagonals numbered a_1 < … < a_n (a diagonal has number a = c − r + n) are occupied by some placement if and only if a_1 + … + a_k ≥ k² for all k and a_1 + … + a_n = n². The conjecture has been verified by exhaustive search for n ≤ 20 (Nordh, 2008) and is still open (Li, Liu, Yao, 2026). If it holds, the whole-board problem is solved by dynamic programming in O(n⁴) steps. The variant with multiplicities, where the number of pieces on every diagonal is prescribed, is NP-complete (Brunetti et al., 2008, Theorem 2)." | A; Section 4 |
| P20 | Section 4.8, second item, RU:239, EN:248 | "Nor about the toroidal board where every diagonal must be occupied exactly once." | "Nor about the toroidal board where every diagonal must be occupied exactly once. We found no complexity results for that variant in the literature; for queens on the torus the hardness of completion is listed as an open question (Brunner et al., 2025)." | B; Section 4 |
| P21 | Section 5, the whole paragraph, RU:244–247, EN:253–256 | "From the literature (Gent, Jefferson, Nightingale, 2017; read through a summary): queens completion is NP-complete and #P-complete; the reduction goes from restricted 1-in-3-SAT through a problem with excluded diagonals of both directions, and every step preserves the number of solutions. The gadgets use both diagonal directions. Theorems 2 and 3 show that one is enough for hardness." | "From the literature (Gent, Jefferson, Nightingale, 2017; checked against the full text): queens completion is NP-complete and #P-complete (Theorem 37), and so is the blocked-squares problem (Corollary 38). The reduction goes from restricted 1-in-3-SAT through a problem with excluded diagonals of both directions and prescribed sets of rows and columns (their Problem 4); the four steps of the chain (Theorems 36, 23, 19, 13) preserve the number of solutions. The gadgets use both diagonal directions: sum-diagonals link the gadgets, difference-diagonals are excluded inside the clause gadget. The authors do not ask whether the second direction is needed and do not consider pieces weaker than a queen. One direction is enough for hardness: on a sub-board this follows from results of discrete tomography (Brunetti et al., 2008), on the whole board from Theorems 2 and 3." | A; Section 2 |
| P22 | Section 6, last line, RU:266, EN:275 | "Part (1) is known. Checked by code for even n from 2 to 40." | "Part (1) goes back to Euler (1782): the cyclic Latin square of even order has no transversal (Wanless, 2011, Theorem 2.2, with generalisations). Placements of semi-queens on the torus are the transversals of the cyclic Latin square and the orthomorphisms of the integers modulo n (Eberhard, Manners, Mrazović, 2019). Part (3) is an elementary observation: we did not find it stated explicitly; it follows from the description of the dependencies between the lines of a 3-net by characters (Moorhouse, 1991, Theorem 4.2 and Corollary 4.3). More precisely, the system modulo m is inconsistent if and only if m is divisible by the largest power of two dividing n; a certificate modulo that power is contained in the proof of Hall and Paige (1955, Theorem 5). Checked by code for even n from 2 to 40." | A; Section 2 |
| P23 | Section 7.1, at the end of the paragraph, after RU:277, EN:286 | — | "Unlike the generators of Gent and co-authors (2017, Section 5), which keep at least four free squares in every row and column, ours do not reject empty or nearly empty lines: these are caught by the local check. CaDiCaL conflict counts depend on the encoding of the at-most-one constraints; the encoding used is [name it]." | B; Section 3 |
| P24 | Table 7.2, row "one diagonal, excluded diagonals, whole board", RU:287, EN:296 | "open" | "open; in P if the binary X-ray conjecture holds (Section 4.8)" | A; Section 4 |
| P25 | Table 7.2, row "queens, excluded diagonals, whole board", RU:288, EN:297 | "NP-complete (Gent et al.)" | "NP-complete with prescribed sets of rows and columns (Gent et al.); the whole board is not addressed there" | A; Section 2 |
| P26 | Table 7.2, row "torus, queens", RU:290, EN:299 | "not found" | "open (Brunner et al., 2025)" | B; Section 4 |
| P27 | Section 7.3, item 1, at the end, after RU:297, EN:307 | — | "The position of the threshold for queens is known: in Gent et al. (2017, Section 5.2) the transition lies at κ ≈ 0.97, that is, at about 6.5·n^0.03 free squares per row (n up to 60)." | B; Section 3 |
| P28 | Section 7.3, item 2, RU:298–301, EN:308–311 | the heading "**With excluded diagonals one diagonal is already hard.**"; the end "so for a solver with counting they may be easy." | the heading "**With excluded diagonals one diagonal is already hard for backtracking and CDCL.**"; instead of the end: "This is the known gap between resolution and counting arguments: the pigeonhole principle needs exponential resolution refutations, while cutting planes refute it in polynomial time (Buss, Nordström, 2021). The measurements do not show hardness of the problem itself: the criterion derived from the binary X-ray conjecture (Section 4.8) gave the correct answer on all 2400 instances of this row (n = 12, 16, 20)." | A; Sections 3 and 4 |
| P29 | Section 7.3, item 3, RU:302–303, EN:312–313 | "backtracking grows on average 2.3 times per four squares of side (n from 24 to 56)." | "backtracking grows on average 2.3 times per four squares of side (n from 24 to 56), i.e. roughly as 1.23^n; this is consistent with the 2^Ω(n) lower bound under ETH for boards with blocked squares and with the O\*(8^n) upper bound (Brunner et al., 2025)." | B; Section 3 |
| P30 | Section 8, item 1, RU:307–308, EN:317–318 | "Excluded diagonals of one direction on the whole board: is the problem NP-complete? Measurements indicate hardness for backtracking, but counting sees most instances." | "Excluded diagonals of one direction on the whole board. This is the known open problem on binary X-rays of permutations (Brunetti et al., 2008; Nordh, 2017, Problem 14); the conjecture of Bebeacua, Mansour, Postnikov and Severini (2005) implies a polynomial algorithm (Section 4.8), so NP-completeness should not be expected here. The question is to prove the conjecture or to find an algorithm that does not depend on it. The measurements indicate hardness for backtracking, not for the problem." | A; Section 4 |
| P31 | Section 8, item 2, at the end, RU:310, EN:320 | — | "We found no complexity results; only combinatorial theorems on completing short partial transversals are known (Kuhl, McGinn, Schroeder, 2021)." | B; Section 4 |
| P32 | Section 8, item 3, RU:312, EN:322 | "(for queens, n/60 pieces can always be completed)" | "(for queens, for all sufficiently large n any n/60 mutually non-attacking pieces can be completed, while some sets of about n/4 pieces cannot: Glock, Munhá Correia, Sudakov, 2022)" | A; Section 2 |
| P33 | Section 8, item 5, RU:315, EN:325–326 | "Whether the main result is known: a search through the literature on rainbow matchings and Latin arrays." | "Whether the whole-board statements (blocked squares, completion) are in the literature: the sub-board problem is known (Section 4.1); sources behind paywalls have not been examined, first of all the original of Hulett, Will, Woeginger (2008)." | A; Section 1 |
| P34 | Section 8, a new item | — | "Excluded diagonals of both directions on the whole board (queens): Gent and co-authors prove NP-completeness only with prescribed sets of rows and columns; for the whole board, which their generator of hard instances uses, we do not know the complexity." | B; Sections 2 and 4 |

The reference lists of both versions (RU:326–339, EN:337–350) are corrected in the same way: eleven entries are
replaced according to the column "what it should be" of Table 2, three stay unchanged, and the 24 entries of
Table 6 are added.

**Table 6. Entries to be added to the reference list**

| entry | level of checking of the bibliographic data | needed for the corrections |
|---|---|---|
| Bebeacua C., Mansour T., Postnikov A., Severini S. On the X-rays of permutations. Electronic Notes in Discrete Mathematics 20, 2005, 193–203. arXiv:math/0506334 | FT (the arXiv version); the journal data from the notes | P11, P19, P30 |
| Brunetti S., Del Lungo A., Gritzmann P., de Vries S. On the reconstruction of binary and permutation matrices under (binary) tomographic constraints. Theoretical Computer Science 406(1–2), 2008, 63–71 | FT; the bibliographic data confirmed by a control pass | P2, P7–P10, P15, P19, P21, P30 |
| Brunner J., Demaine E. D., Gomez T., Hecher M., Zhang M. (MIT Hardness Group). ETH lower bounds for n-queens: time waits for nobody. IWOCA 2025, LNCS 15885, 287–301. doi:10.1007/978-3-031-98740-3_21 | A (the page of the work); the text: FT | P20, P26, P29 |
| Buss S., Nordström J. Proof complexity and SAT solving. In: Handbook of Satisfiability, 2nd ed., 2021 | FT of the authors' preprint; the chapter number and pages of the edition not checked | P28 |
| Cameron K. Coloured matchings in bipartite graphs. Discrete Mathematics 169, 1997, 205–209. doi:10.1016/S0012-365X(96)00115-X | FT | P17 |
| Cavenagh N. J., Wanless I. M. On the number of transversals in Cayley tables of cyclic groups. Discrete Applied Mathematics 158, 2010, 136–146. doi:10.1016/j.dam.2009.09.006 | FT (the authors' copy) | P11 |
| Darmann A., Pferschy U., Schauer J., Woeginger G. J. Paths, trees and matchings under disjunctive constraints. Discrete Applied Mathematics 159(16), 2011, 1726–1735. doi:10.1016/j.dam.2010.12.016 | the journal data: S; the content: FT-direct from the preprint of 2009; the title to be checked on the journal page | P17 |
| Eberhard S., Manners F., Mrazović R. Additive triples of bijections, or the toroidal semiqueens problem. Journal of the European Mathematical Society 21(2), 2019, 441–463. doi:10.4171/JEMS/841 | A (the journal record); the text: FT | P11, P22 |
| Euler L. Recherches sur une nouvelle espèce de quarrés magiques. Verhandelingen Zeeuwsch Genootschap der Wetenschappen te Vlissingen 9, 1782, 85–239 (E530) | A (Euler Archive); the original was not read, cite through Wanless (2011) | P22 |
| Gardner R. J., Gritzmann P., Prangenberg D. On the computational complexity of reconstructing lattice sets from their X-rays. Discrete Mathematics 202, 1999, 45–71 | A | P2, P7, P9 |
| Garey M. R., Johnson D. S. Computers and Intractability: A Guide to the Theory of NP-Completeness. 1979 (problem GT55) | S; the text of the problem and p. 203 to be checked in the book | P17 |
| Hall M., Paige L. J. Complete mappings of finite groups. Pacific Journal of Mathematics 5(4), 1955, 541–549 | FT | P22 |
| Hopcroft J. E., Karp R. M. An n^(5/2) algorithm for maximum matchings in bipartite graphs. SIAM Journal on Computing 2(4), 1973, 225–231 | FT; the DOI 10.1137/0202019 is given in the notes from memory and not checked | P13 |
| Hulett H., Will T. G., Woeginger G. J. Multigraph realizations of degree sequences: Maximization is easy, minimization is hard. Operations Research Letters 36(5), 2008, 594–596. doi:10.1016/j.orl.2008.05.004 | S (Wikipedia); the DOI: A (MaRDI); the original not opened | P2, P8, P10, P15, P33 |
| Itai A., Rodeh M. Some matching problems. In: Automata, Languages and Programming (ICALP 1977), LNCS 52, 1977, 258–268. doi:10.1007/3-540-08342-1_20 | FT-direct; the entry: S | P16 |
| Kuhl, McGinn, Schroeder. Completing partial transversals of Cayley tables of Abelian groups. Electronic Journal of Combinatorics 28(3), 2021, #P3.60 | A; take the initials from the page of the paper | P31 |
| Li B., Liu Y., Yao Y. Binary X-rays of doubly stochastic matrices. arXiv:2608.01442, 2026 | FT | P19 |
| MIT Hardness Group and coauthors. Tetris with few piece types. arXiv:2404.10712, 2024 | FT partly; take the list of authors from the arXiv record | P15 |
| Moorhouse G. E. Bruck nets, codes, and characters of loops. Designs, Codes and Cryptography 1, 1991, 7–29 | FT; the bibliographic data from the author's page | P22 |
| Nordh G. Perfect Skolem sets. Discrete Mathematics 308, 2008, 1653–1664. arXiv:math/0506155 | FT (the arXiv version); the journal data from the notes | P19 |
| Nordh G. A note on X-rays of permutations and a problem of Brualdi and Fritscher. arXiv:1707.03928, 2017 | FT | P19, P30 |
| Pauls. Das Maximalproblem der Damen auf dem Schachbrete. Deutsche Schachzeitung 29, 1874, 129–134, 257–267 | S; the initial is not established, cite through Bell and Stevens (2009) | P4 |
| Rusu I. Maximum weight edge-constrained matchings. Discrete Applied Mathematics 156(5), 2008, 662–672. doi:10.1016/j.dam.2007.08.021 | FT-direct | P17 |
| Wanless I. M. Transversals in latin squares: a survey. In: Surveys in Combinatorics 2011, Cambridge University Press, 2011, 403–437. doi:10.1017/CBO9781139004114.010 | A (the publisher's record); the text: FT | P22 |

The line numbers in Tables 7 and 8 refer to the review files as they were on 18 Dec 2026 (without the note
about the corrections that was later added at their top).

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

**Table 8. Corrections of the review `RESEARCH_2.md`**

| No. | lines | before | should become |
|---|---|---|---|
| R2.1 | 3–5 | three statuses | the same two new statuses as in R1.1 |
| R2.2 | 11 | "A placement exists for all n ≥ 4, explicit constructions in linear time"; status "abstract" | "A placement exists for all n except 2 and 3 (the first proof is Pauls, 1874); explicit constructions; "linear time" is our remark"; for Bell, Stevens add "Discrete Math. 309(1) (2009), 1–31, Theorem 3"; status "abstract and secondary sources; the survey: text, partly" |
| R2.3 | 12, 20, 21, 22 | status "text" | status "in person"; pages: p. 816 (line 12), pp. 836–837 (Theorem 37), p. 837 (Corollary 38) |
| R2.4 | 13–14 | "Simkin (arXiv 2107.13460)"; "Luria, Simkin (arXiv 2105.11431)"; status "abstract" | "Simkin, Adv. Math. 427 (2023), 109127, Theorem 1.1"; "Luria, Simkin, SODA 2022, 2185–2197; Bowtell and Keevash obtained the same bound independently"; status "text; abstracts in person" |
| R2.5 | 20 | "…all steps preserve the number of solutions" | "…four steps of the chain preserve the number of solutions; for the step from completion to blocked squares the authors speak only of #P-hardness" |
| R2.6 | 23 | "Random instances: blocked squares and excluded diagonals have a threshold with hard instances; for completion the natural generator gives no hard ones" | add numbers and caveats: "blocked squares: κ ≈ 0.97, n up to 60; excluded diagonals: d/n ≈ 1 only for n ≤ 21, the authors do not know whether this persists for large n; completion: by a SAT solver, the results are called preliminary"; status "in person" |
| R2.7 | 24 | "Up to n/60 placed queens can always be completed; …"; "arXiv 2111.11402"; status "abstract" | as in R1.7 |
| R2.8 | 25 | status "abstract" | as in R1.8 |
| R2.9 | 26 | "The largest number of queens on a polyomino is NP-complete; domination problems for rooks and queens on polycubes" | "The largest number of non-attacking queens on a polyomino is NP-complete, counting is #P-complete (2026); for rooks on a polyomino recognition is polynomial, counting is #P-complete; on polycubes of dimension three and higher the problem is NP-complete for queens and for rooks (Res. Math. Sci. 12 (2025), article 14)". Add the row: "Queens completion needs 2^Ω(√n) under ETH, with blocked squares 2^Ω(n); an algorithm O\*(8^n); the hardness on the torus is an open question; Brunner, Demaine, Gomez, Hecher, Zhang (IWOCA 2025); text" |
| R2.10 | 32 | "Bowtell, Keevash (arXiv 2109.08083); Vardi"; status "abstract" | "Bowtell, Keevash (arXiv 2109.08083), Section 1.3, as a known definition; Eberhard, Manners, Mrazović (2019)"; status "in person (Section 1.3)" |
| R2.11 | 33 | "Wanless, survey (2007)"; status "abstract" | "Euler (1782); Wanless (2011), Theorem 2.2; in the 2007 survey a consequence of Maillet's theorem"; status "text" |
| R2.12 | 34–35 | "The numbers of placements on the torus: 1, 3, 15, …"; "The asymptotics of the number of placements on the torus: Eberhard, Manners, Mrazović: abstract" | add "for the sides 1, 3, 5, …"; "(e^(−1/2) + o(1))·n!²/n^(n−1) for odd n: J. Eur. Math. Soc. 21 (2019), 441–463, Theorem 1.2: text" |
| R2.13 | 36 | "**Complexity with blocked squares, completion, excluded diagonals**: **not found**" | the same three rows as in R1.12, and the row: "The number of placements on the ordinary board: OEIS A099152, 23 terms up to n = 22; binary X-rays of permutations (Bebeacua et al., 2005)" |
| R2.14 | 42 | "…(Theorems 1, 2); the construction uses sets of two edges, r = 1; with one constraint, polynomial (Theorem 5)"; status "text" | "…(Theorems 1, 2, p. 519); the construction uses sets of two edges, r = 1, the sets intersect; with one constraint, polynomial, O(ne) (Section 3; Theorem 5 is the time bound of the procedure); the first publication is Itai, Rodeh, ICALP 1977"; status "in person". Add rows: the comment to GT55 in Garey and Johnson (secondary); Rusu (2008), Theorem 1 (in person); Cameron (1997), Theorem 3 (text); Darmann et al. (2011), maximum matching (in person, preprint) |
| R2.15 | 43–45 | Le, Pfender; Zaker; Colbourn: status "abstract", without bibliographic data | add the data: Theoret. Comput. Sci. 524 (2014), 27–33 (no theorems on perfect rainbow matchings); Discrete Appl. Math. 155(4) (2007), 558–565, Theorem 2; Discrete Appl. Math. 8(1) (1984), 25–30, Theorem 3.5; status "text" |
| R2.16 | 46 | "Valiant (1979)"; status "from memory" | "Valiant, Theoret. Comput. Sci. 8(2) (1979), 189–201, Theorem 1 (p. 194); completeness with respect to Turing reductions"; status "in person" |
| R2.17 | 47 | "Erdős, Turán (1941)"; status "from memory; the proof is given in the paper" | "Erdős, Turán, J. London Math. Soc. 16 (1941), 212–215: in the original k = 1, …, p − 1, the property via sums"; status "text (scan)" |
| R2.18 | 51–53 | "The statement "rooks with one diagonal and blocked squares (or with completion) are NP-complete" was not found in the literature. This is not a proof of novelty: the search went by abstracts, and the argument is elementary and may be known as folklore about rainbow matchings." | "For a subboard with excluded diagonals the statement was found in an equivalent form (Brunetti et al., 2008; Hulett, Will, Woeginger, 2008). Statements for the full board (blocked squares, completion) were not found: 73 queries and 66 works citing Gent and coauthors. This is not a proof of novelty: closed journals and theses may have been missed, and the passage from a subboard to the full board is a standard padding." |
| R2.19 | 64–69 | the list "what remains to be checked in the full texts" | mark as done: Gent et al., Itai–Rodeh–Tanimoto, Valiant (in person); Erdős–Turán, Zaker, Wanless (text). Remaining: Hulett–Will–Woeginger (2008), p. 203 of the book of Garey and Johnson, Hoffman–Loessi–Moore, Bernhardsson, Del Lungo (2002), Nordh (2010), Brualdi–Fritscher (2014), Irving–Jerrum (1994), reading the PDF of Brunetti et al. by eye |

Outside the paper and the reviews there remain three places with a wrong sentence about the modulus 4:
`queens/LADDER.md` (line 178), `queens/PREDICTIONS2.md` (line 26) and `MILESTONES.md` (line 262). The correct
replacement: "for n ≡ 0 (mod 4) a contradiction appears only modulo 2^(v₂(n)) and its multiples (4 for
n ≡ 4 (mod 8), 8 for n ≡ 8 (mod 16) and so on); the certificate is the weights q·r for rows, −q·c for columns and
q·d for diagonals, where q is the odd part of n" **[O]**. The sentence about novelty in `queens_paper/README.md`
("the result was not found in the literature…") must be brought in line with correction P2, and the row of the
table of rungs in `queens/LADDER.md` ("the complexity of this family is not known to us") with correction P8.

## Conclusion

The check changes not the content of the paper but its place in the literature. The most valuable and defensible
contribution is not the theorem about the first diagonal but the connection of two unconnected lines of work: the
completion of queens (2017) and binary tomography (1999, 2008). A paper that says openly "the boundary is known,
here is its chess form for the full board, here is a half-page proof from satisfiability and here is what is
visible on random instances" will survive a review; a paper with the former abstract will not. The setting of the
open question shifts too: on the whole board the difficulty is created by multiplicities, not by the diagonal, so
the meaningful goal now is the conjecture on binary X-rays, which after the work of 2026 has been reduced to one
statement about doubly stochastic matrices. The mirror question for queens (excluded diagonals of both directions
on the whole board) remained unanswered in the work of 2017 itself, and it is worth posing next to it.

Before submission four places that were checked less well than the rest must be closed: read the PDF of Brunetti
and coauthors by eye, open the original of Hulett–Will–Woeginger, check the comment to GT55 against page 203 of the
book of Garey and Johnson, and get the texts of Hoffman–Loessi–Moore and Bernhardsson. For the count of a(23) of
the sequence A099152 there is no published method, so a description of the method and the computing time will
itself be a contribution to the OEIS entry; the first check will be the comparison of the number of "types" from
the table of Cavenagh and Wanless with the number of binary X-rays.
