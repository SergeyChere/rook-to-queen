# Check of the book of Kotesovec "Non-attacking chess pieces" (6th ed., 2013)

19 Dec 2026, paper version 3.2. The book was sent by the author of the paper (PDF, 795 pages, 14 MB; the file of
the author of the book with a 2016 revision). Earlier it could not be opened, and in the versions up to 3.1 the
paper cited it from its description and from secondary sources.

## How it was checked

- The table of contents (pp. 6–10) and Sections 12.1 (the rook and leapers), 13.1 (general asymptotics of
  leapers), 13.2 (compound leapers) and 14 (the largest number of pieces) were read.
- The text was extracted from all pages and searched by a program: words about range and distance, names of
  pieces with short moves, the OEIS numbers that the paper mentions, key numbers of the tables of the paper and
  words about complexity, completion and random placements.
- 67 pages have almost no text. They were looked through by eye at reduced size: the cover, pages of formulas
  and tables of generating functions, roots of polynomials in the complex plane, plots for Sections 12–13 and a
  picture of the cylindrical board.

## What was found for the paper

1. **Proposition 3.** Section 12.1 (pp. 622–624) gives a table of the limits a_n/n! for a rook with added
   leapers. Among the rows: a rook with a semi-leaper [d, d] gives 1/e; a rook with semi-leapers [d1, d1] and
   [d2, d2] gives 1/e² (an example is the rook with a semi-fers and a semi-alfil, that is, our piece with one
   diagonal of range 2); a rook with a leaper [d, d] gives 1/e². The general rule: e^(−m/2) for a constant
   number of squares m. The rule is derived from the Poisson approximation and checked by the Monte Carlo method
   for the rook with a knight for n up to 1000. Proposition 3 of the paper (the limits e^(−h) and e^(−2h)) is a
   special case of this rule; in Appendix C of the paper it is proved in full. Earlier the paper said that we
   had not found in the literature the statement for all distances from 1 to h at once; this was corrected.
2. **The row T(n, 2) for one diagonal** is in the book on p. 647 for n from 1 to 16 (rook + semi-fers +
   semi-alfil): 1, 1, 3, 8, 30, 157, 1048, 7929, 68251, 660232, 7069407, 82948157, 1058074881, 14574813942,
   215575225911, 3407132220806. All 16 numbers agree with the file `range_counts/range_all.txt`. Only the terms
   for n from 17 to 23 are new in this row. The rows for two diagonals at h = 2 (rook + fers + alfil) and the
   rows h = 3 and 4 are not in the book.
3. **Semi-queens (Section S4.4).** Page 672 gives the terms of A099152 up to n = 21 (n = 19–21 were computed by
   W. Schubert) and the constants b = 1.55013, q = 0.65588 of the approximation a(n) ≈ b·n!·q^n. The constants
   were fitted by least squares to the five largest known terms (the method is described on p. 621). On p. 713
   the same q = 0.655… is marked as a conjecture. Our a(23) and a(24) are not in the book.
4. **Table S16.** For h = 1 and b = 8 the army consists of eight fers (bishops of range 1) or eight semi-fers.
   Our numbers 1,015,335,608 and 2,096,106,904 agree with the tables of the book (pp. 423 and 422; OEIS A201861
   and A244288).
5. **Armies (Section S7).** The book places only pieces of one kind; a compound piece also counts as one kind.
   The book has no placements of different pieces on one board.
6. **What the book does not have.** Results on complexity (NP-completeness, problems with blocked squares and
   completion), random boards with blocked squares, and the observation about the range at which 90% of the
   effect of the diagonal is reached.

## Source

Kotesovec V. Non-attacking chess pieces (chess and mathematics), 6th ed., 2013 (the file with the 2016
revision), 795 pp. An e-book of the author, www.kotesovec.cz.
