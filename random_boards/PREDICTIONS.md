> Translated into English on 20 Dec 2026. The Russian original, written before the run, is kept in the git
> history of this file (commit 3c20c68, 17 Dec 2026, 23:17 UTC−7). The translation changes no number.

# The queens ladder: predictions before the run

The author's idea: go from simple to complex. We take an n × n board and one and the same problem "place n
pieces, one in each row and each column", and make it harder along two axes.

**Axis 1, the number of coordinates (d).** Some squares are blocked (each square is allowed with probability p).

- d = 2, rooks: a candidate = {row, column};
- d = 3, rooks and one diagonal: a candidate = {row, column, diagonal r − c};
- d = 4, queens: a candidate = {row, column, diagonal r − c, diagonal r + c}.

**Axis 2, completion.** k pieces that do not attack each other already stand on the empty board; the rest have
to be added.

For each instance we record: whether there is a solution (CaDiCaL), what the local check L1 says at its fixed
point, what counting (a linear program) says, and how many steps the search `xc` makes.

Written before the run of `ladder.py`:

1. (A theorem, not a prediction.) For d = 2 counting is exact: the linear program is feasible if and only if a
   solution exists. There must be 0 discrepancies.
2. For d = 2 almost all instances without a solution are rejected already by L1; there are no instances "seen
   by neither L1 nor counting" at all.
3. For d = 3 and d = 4 a layer of instances without a solution appears that neither L1 nor counting sees
   ("search only"). At the threshold, where half of the instances have a solution, its share among the
   unsolvable ones is larger for d = 4 than for d = 3.
4. The threshold in p grows with d: rooks need fewer free squares, queens more.
5. The search is most expensive at the threshold. As n grows, the largest number of steps grows faster for
   d = 4 than for d = 3; for d = 2 it stays small.
6. Completion (d = 4): for k/n ≤ 0.1 all instances can be completed; the share of instances that cannot be
   completed grows with k/n. The search makes fewer steps on completion than on boards with blocked squares of
   the same size (according to the literature, the natural generator of completion instances does not give
   consistently hard instances).

A refutation is: a discrepancy in item 1; a "search only" layer for d = 2; its absence for d = 4; a threshold for
d = 4 lower than for d = 2.
