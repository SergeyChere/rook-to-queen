# Queens between P and NP-completeness: literature review, step 2 (18 Dec 2026)

> **Corrections of 18 Dec 2026.** This review was written before the full literature check. Part of its wording
> was refined or corrected: the list is at the end of this file (the section "Corrections after the full
> literature check"), the reasons are in the report `literature_check.md`. The main text below is left as it
> was, so that the history of the check is kept; where they differ, the correction is right.
>
> Translated into English on 20 Dec 2026; the Russian original is in the git history of this file.


A continuation of `RESEARCH_1.md`. Statuses: "text": an open paper read as retold by the reading tool, not checked
word for word; "abstract": only the abstract or an excerpt from a search; "from memory": not checked by a search in
this work.

## 1. The ordinary queens problem

| what | source | status |
|---|---|---|
| A placement exists for all n ≥ 4, explicit constructions in linear time | Hoffman, Loessi, Moore (1969); Bernhardsson (1991); survey Bell, Stevens (2009) | abstract |
| The question "is there a placement" is NP-hard only if P = NP; the problem is often wrongly called NP-hard | Gent, Jefferson, Nightingale (2017), introduction | text |
| The number of placements: Q(n)^(1/n)/n → e^(−α), 1.94 < α < 1.9449 | Simkin (arXiv 2107.13460) | abstract |
| The lower bound ((1 − o(1))·n·e^(−3))^n | Luria, Simkin (arXiv 2105.11431) | abstract |

## 2. Complexity of the variants with additional input

| what | source | status |
|---|---|---|
| Queens completion is NP-complete and #P-complete (Theorem 37). The chain: restricted 1-in-3-SAT → Problem 5 → Problem 4 (excluded diagonals ⟨n, C, R, D−, D+⟩) → Problem 3 → completion (Theorems 36, 23, 19, 13); all steps preserve the number of solutions | Gent et al. (2017) | text |
| The gadgets of the same work involve both directions of diagonals: exclusions along the difference diagonals inside the clause gadget, the interaction of the gadgets through the sum diagonals. The work says nothing about pieces weaker than the queen (rooks, one diagonal) or about which constraint creates the hardness | ibid. | text |
| Blocked squares: NP-complete and #P-complete (Corollary 38) | ibid. | text |
| Random instances: blocked squares and excluded diagonals have a threshold with hard instances; for completion the natural generator gives no hard ones | ibid. | text |
| Up to n/60 placed queens can always be completed; there are sets of about n/4 that cannot be completed | Glock, Munhá Correia, Sudakov (arXiv 2111.11402) | abstract |
| The variant with squares that stop attacks is NP-complete (another problem) | Martin (arXiv cs/0701049) | abstract |
| The largest number of queens on a polyomino is NP-complete; domination problems for rooks and queens on polycubes | Langlois-Rémillard, Müßig (arXiv 2607.24668); Langlois-Rémillard, Müßig, Roldán (arXiv 2211.05651) | abstract |

## 3. One diagonal (semi-queens)

| what | source | status |
|---|---|---|
| Definition: the piece attacks along its row, its column and one direction of diagonals | Bowtell, Keevash (arXiv 2109.08083); Vardi | abstract |
| On the torus the placements are transversals of a cyclic Latin square; for even n there are none | Wanless, survey (2007) | abstract |
| The numbers of placements on the torus: 1, 3, 15, 133, 2025, 37851, … (OEIS A006717); for queens on the torus, A007705 | OEIS | compared with our own search |
| The asymptotics of the number of placements on the torus | Eberhard, Manners, Mrazović | abstract |
| **Complexity with blocked squares, completion, excluded diagonals** | **not found** | — |

## 4. Matchings with constraints and Latin squares

| what | source | status |
|---|---|---|
| A perfect matching in a bipartite graph with constraints "at most r edges from a given set" is NP-complete (Theorems 1, 2); the construction uses sets of two edges, r = 1; with one constraint, polynomial (Theorem 5) | Itai, Rodeh, Tanimoto, JACM 25 (1978) | text |
| The largest rainbow matching is hard to approximate already on paths with a proper colouring | Le, Pfender (arXiv 1312.7253) | abstract |
| A transversal of size k in a partial Latin square with two squares in each row and column is NP-complete | Zaker (2007) | abstract |
| The completion of a partial Latin square is NP-complete | Colbourn (1984) | abstract |
| The number of perfect matchings of a bipartite graph (the permanent) is #P-complete | Valiant (1979) | from memory |
| The set {2pi + (i² mod p)} is a Sidon set | Erdős, Turán (1941) | from memory; the proof is given in the paper |

## 5. What was not found

The statement "rooks with one diagonal and blocked squares (or with completion) are NP-complete" was not found in
the literature. This is not a proof of novelty: the search went by abstracts, and the argument is elementary and
may be known as folklore about rainbow matchings.

Queries (besides those listed in `RESEARCH_1.md` and `chains/AUDIT.md`):

1. `NP-complete "distinct differences" permutation forbidden positions OR "partial orthomorphism" OR "complete mapping" extension complexity`
2. `"Latin square" transversal existence NP-complete decide whether has a transversal Colbourn`
3. `"n-queens completion" NP-complete variant "semi-queens" OR "one diagonal" OR "rooks" OR "superqueens" complexity` (extended search)
4. The text of Gent et al. (2017) with questions about the chain of reductions, the role of the two directions of
   diagonals and weak pieces.

## 6. What remains to be checked in the full texts

- Gent et al. (2017): the definitions of Problems 3–5 and the statements of Theorems 13, 19, 23, 36, 37.
- Itai, Rodeh, Tanimoto (1978): the statements of Theorems 1 and 2 (the paper gives its own proof of the needed
  special case, so the result does not depend on the exact statement).
- Valiant (1979); Erdős, Turán (1941); Zaker (2007); Wanless (2007).
- A search for a possible original source of the main theorem: the literature on rainbow matchings and on Latin
  arrays, surveys on n-queens after 2017.

## Corrections after the full literature check (18 Dec 2026)

The source is Section 6 of the report `literature_check.md`. The column "before" has the wording of this review,
the column "should become" the corrected one. The line numbers refer to the Russian original of this file without
the note at the top.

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
