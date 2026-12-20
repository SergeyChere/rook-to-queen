# Armies of rooks and bishops

Materials for Section 7 and Appendix D of the paper and for Sections S1.2 and S6 of the Supplement. An
army is a set of rooks and bishops on one board in which no piece attacks another. The section was added
in version 3.0 (19 Dec 2026) and has been checked less than the rest of the paper: the second AI system
and the author have not yet recomputed these numbers. The notes, reports and predictions in this folder
are in Russian.

| file or folder | what it is |
|---|---|
| `RESULTS.md` | summary of the results, comparison with all predictions, rows for an OEIS search, what is not done |
| `RESULTS1.md` | detailed report on the first step (counts on the empty board), written right after the counts |
| `LOCAL_RUN.md` | how to recompute everything yourself |
| `recompute.py` | recomputation and comparison with the archive in one command |
| `PREDICTIONS1.md` | predictions about the counts on the empty board, recorded before the counts |
| `PREDICTIONS2.md` | predictions about the rest (random boards, semi-bishops, one bishop, worst case), recorded before the runs |
| `count/` | counting armies on the empty board: programs, tables, checks (with its own `README.md`) |
| `random/` | experiments on random boards: program, data for every board, summaries |
| `../worst_case/army_reduction.py` | the reduction from 3-SAT to the army problem (Theorem 5) and all its checks; log in `../worst_case/army_verify.log` |
| `../lib/army.py` | shared module: army constraints, the encoding for the SAT solver, cheap checks, the algorithm of Proposition 4 |

## How to repeat

Everything is recomputed by one command, which compares every number with the archive:

    python3 armies/recompute.py quick     # about a minute
    python3 armies/recompute.py all       # everything, about 45 minutes on 2 cores

Installation, the stages, the running times, how to read the result and how to run the programs one by
one are in `LOCAL_RUN.md`. The Python packages with versions are in `requirements.txt` at the repository
root.

## Data files

`random/data/n{n}_b{b}.csv` has one line per board: size, composition, phase (coarse or fine grid), share
of open squares p, board number, number of open squares, answer, the matching sizes for rooks and for
bishops, the outcome of the two cheap checks, the number of conflicts and the solver time, and a flag for
an exhausted limit. `summary*.csv` has one line per pair (n, b): the threshold, the number of boards in the
window near the threshold, the numbers of unsolvable and invisible boards, the median and the largest
number of conflicts.
