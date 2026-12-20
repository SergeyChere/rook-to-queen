# Draft of the edit of OEIS A099152 (prepared before the edit was entered in the OEIS on 20 Dec 2026)

The author makes the edit from his own OEIS account. On 20 Dec 2026 the entry had 23 terms, n = 0…22; the
last one, a(22), was added on 5 Dec 2026. The author decided to submit the new terms before the paper is
uploaded to Zenodo, with a link to the repository.

What to say plainly: both terms were computed by two separately written programs of one method, and all
partial sums agree; there is no recount by another method. The OEIS asks how terms were obtained, and a
wrong term in an entry is worse than a missing one. All checks are listed in `README.md` of this folder;
the quick check is `python3 a099152/check.py`.

## What is added

The DATA field: append at the end (the length of the DATA line after the edit is 253 characters; the usual
OEIS limit is about 260):

```
, 2452698322587379741, 38599821607389728249
```

The EXTENSIONS field: add a line (the date is the day of submission):

```
a(23)-a(24) from _Sergii Cherepanov_, Dec 20 2026
```

The LINKS field: a link to the folder of the repository. The repository was renamed on 20 Dec 2026 (it was
`test`, now it is `rook-to-queen`); it is safer to link to a specific commit or tag, so that the link always
leads to the version that was checked:

```
Sergii Cherepanov, <a href="https://github.com/SergeyChere/rook-to-queen/tree/main/a099152">Program, partial sums and checks for a(23)-a(24)</a>, 2026.
```

The keyword `more` stays. The table `b099152.txt` (n = 0…24 in b-file format) is optional: with 25 terms a
b-file is usually not needed.

Asymptotics. On 20 Dec 2026 the entry has neither a formula nor asymptotics. The preprint of Oakwood
(certXiv:2612.00063, 12 Dec 2026) claims the growth rate 0.65545318586834…; it is not refereed. We do not
put it into the edit: it is someone else's result and not yet checked. The note for the editors has one
sentence about it (`growth_check.txt`).

## Note for the editors

```
a(23) and a(24) were computed by a transfer method over the diagonals c - r. The diagonals above the
main one, the main diagonal and the diagonals below it are counted separately and joined on
complementary sets of rows and columns; states with the same sets of occupied rows and columns are
merged. The program reproduces a(1)-a(22).

Checks: (1) partial sums against an exhaustive enumeration for n <= 12; (2) a(n) mod 4 from an
independent count of the placements symmetric under transposition and under the half-turn,
a(n) == fixT + fixR - 1 (mod 4), for all n <= 24; (3) a(23) recomputed without the symmetry reduction,
and a(24) computed twice on different machines, with identical partial sums; (4) a separately written
program of the same method (sorted arrays instead of hash tables, no symmetry reduction) gave the same
290 partial sums for n = 23 and the same 328 for n = 24. A recount by a different method has not been
done. The ratios a(23)/a(22) = 15.08235 and a(24)/a(23) = 15.73770 agree with the growth rate claimed in
J. Oakwood's preprint certXiv:2612.00063 (not refereed).

The program, all partial sums, the logs and a one-command check (python3 a099152/check.py) are in the
repository linked above.
```
