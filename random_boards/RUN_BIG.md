# Two runs that did not fit into the cloud session (18 Dec 2026)

Both take hours of computing on two cores. They need python-sat, scipy, numpy, ortools and the solver `lib/xc`
(it is built automatically on first use; by hand: `gcc -O3 -march=native -o lib/xc lib/xc.c`).

```
cd random_boards
python3 ladder2.py exdiag exdiag_n20_d3.csv 20 3      # one diagonal, excluded diagonals, n = 20
python3 ladder2.py scaling4 scaling4_n64.csv 64       # queens, blocked squares, n = 64
```

The results are written line by line; a run can be interrupted. Send both files; the predictions for them are
already recorded in `PREDICTIONS2.md` (E3, S1, S2).
