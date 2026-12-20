# Worst case: the constructions of the theorems, checked by programs

These are the programs for Section 3 and Section 7.2 of the paper (the proofs are in Appendices A, B
and D). Each program builds instances exactly as the proof describes and compares the answer with an
independent solution (exhaustive search or a SAT solver) on thousands of small instances.

| file | for | what it checks |
|---|---|---|
| `reduction.py`, log `verify.log` | Theorems 2 and 3, Corollary 1 (Appendix A) | the chain "formula → matching with conflict pairs → board": 3000 gadgets, 300 boards with blocked squares and with completion, 60 full boards (up to 9501 × 9501), 400 formulas, 300 counting instances; no discrepancies |
| `range_reduction.py`, log `range_verify.log` | Theorem 4 (Appendix B.1) | the strict normal form (2000 instances) and the boards for h = 1…4, one and two diagonals (1800 boards), full boards via CaDiCaL (240), formulas (240); no discrepancies |
| `army_reduction.py`, log `army_verify.log` | Theorem 5 and Proposition 4 (Appendix D) | the reduction from 3-SAT to armies for bishops and semi-bishops (1500 formulas each), the role of the ballast (Table S3 of the Supplement), the algorithm of Proposition 4 (1500 instances); no discrepancies |
| `complete_range.c`, tables `complete_range_h*_d*.txt` | Proposition 2 (Appendix B.2, Section S2) | exhaustive search over all admissible partial placements on small boards: up to which number of free rows a placement that cannot be completed still occurs |

## How to run

From the repository root:

```
python3 worst_case/reduction.py verify | diff - worst_case/verify.log              # Theorems 2 and 3, 10 seconds
python3 worst_case/range_reduction.py verify | diff - worst_case/range_verify.log  # Theorem 4, 2 seconds
python3 worst_case/army_reduction.py verify      # Theorem 5 and Proposition 4, rewrites army_verify.log itself
python3 worst_case/range_reduction.py example    # the smallest example: the formula (x) ∧ (¬x), h = 1
gcc -O3 -march=native -o complete_range worst_case/complete_range.c && ./complete_range 7 1 1
```

Random instances are generated with a fixed seed, so the output agrees with the logs line by line: an
empty output of `diff` means that everything agrees; after `army_reduction.py` the same is shown by
`git diff`. The packages from [`../requirements.txt`](../requirements.txt) are needed (the CaDiCaL solver
from python-sat, scipy). The shared modules are in [`../lib/`](../lib/).

A check on small instances does not replace a proof: it catches errors in a construction but does not
prove it correct for all sizes. The proofs have not been independently refereed. The program output
and the logs are in Russian.
