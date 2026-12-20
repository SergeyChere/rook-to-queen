# Shared modules

| file | what it is | used by |
|---|---|---|
| `cform.py` | placement problems in the common candidate–element form: construction, SAT encoding, cheap checks | `worst_case/`, `random_boards/` |
| `army.py` | armies of rooks and bishops: constraints, the encoding for the SAT solver, cheap checks, the algorithm of Proposition 4 | `worst_case/army_reduction.py`, `armies/random/` |
| `xc.c` | backtracking for the exact cover problem; `cform.py` compiles it itself on first use | via `cform.py` |
