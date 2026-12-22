#!/usr/bin/env python3
"""Why does the mutation PATH1 stop on an assertion?

With PATH1 the layout of Theorem 4 uses the path of Lemma 2 instead of the path twice as long of Lemma 6.
This script counts, over the same random instances as `indep_reductions.py T4 <instances> <seed>`, how often
 (a) the layout stops on its own assertion (the number of free rows is not g), and
 (b) edges of different conflict pairs share a row or a column in the normal form of Lemma 2,
and checks that every instance of kind (a) is of kind (b).
Usage: explain_path1.py [instances] [seed]
"""
import importlib.util
import os
import random
import sys

os.environ['INDEP_MUT'] = 'PATH1'
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('indep_reductions', os.path.join(here, 'indep_reductions.py'))
ir = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ir)

count = int(sys.argv[1]) if len(sys.argv) > 1 else 400
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
rng = random.Random(seed)
stopped = shared_n = stopped_and_shared = 0
for _ in range(count):
    k = rng.choice([2, 3, 3, 4])                   # the same draws as run_t4 in indep_reductions.py
    k, edges, pairs = ir.random_cpm(k, rng)
    s, E2, P2 = ir.normal_form(k, edges, pairs, 1)          # the path of Lemma 2
    rows = [e[0] for pr in P2 for e in pr]
    cols = [e[1] for pr in P2 for e in pr]
    shared = len(rows) != len(set(rows)) or len(cols) != len(set(cols))
    try:
        ir.board_t4(k, edges, pairs, 1)
        failed = False
    except AssertionError:
        failed = True
    stopped += failed
    shared_n += shared
    stopped_and_shared += failed and shared
print('%d instances, seed %d: the layout stops on its assertion in %d; edges of different pairs share a row or '
      'a column in %d; %d of the %d stopped instances are among them'
      % (count, seed, stopped, shared_n, stopped_and_shared, stopped))
sys.exit(0 if stopped == stopped_and_shared else 1)
