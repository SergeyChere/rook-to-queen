#!/usr/bin/env python3
"""Independent check of Theorem 5 (armies of rooks and bishops), written from the text of Appendix D only.
A random small formula is turned into a board exactly as Appendix D describes; whether an army of
v rooks and m + w*K bishops exists is decided by a generic CP-SAT model of the rules of the game
(rook: row and column; bishop: diagonals; nothing of the construction is used by the model).
Usage: indep_army.py <instances> <seed> <ballast squares per clause square: 0..3> <bishop directions: 1|2>
"""
import itertools
import random
import sys

from ortools.sat.python import cp_model


def random_formula(rng):
    v = rng.choice([1, 2, 3])
    m = rng.randint(1, 4)
    clauses = []
    for _ in range(m):
        size = rng.randint(1, min(3, v))
        vs = rng.sample(range(1, v + 1), size)
        clauses.append([(x, rng.random() < 0.5) for x in vs])  # (variable, positive?)
    return v, clauses


def satisfiable(v, clauses):
    for bits in itertools.product([False, True], repeat=v):
        if all(any(bits[x - 1] == pos for (x, pos) in cl) for cl in clauses):
            return True
    return False


def build_board(v, clauses, w_ballast):
    m = len(clauses)
    B = 4 * v
    H = G = B * (m + 2)
    N = 3 * B * (m + 2) + 1
    squares = []
    var_sq = []
    for i in range(1, v + 1):
        var_sq.append((2 * i - 2, i - 1))   # T_i
        var_sq.append((2 * i - 1, i - 1))   # F_i
    clause_sq = []
    for j, cl in enumerate(clauses, start=1):
        for (x, pos) in cl:
            rho = 2 * x - 1 if pos else 2 * x - 2     # row of the literal
            clause_sq.append((rho, rho + B * j))
    ballast = []
    for (rho, kappa) in clause_sq:
        for w in range(w_ballast):
            ballast.append((H + w * G, kappa))
    squares = var_sq + clause_sq + ballast
    assert len(set(squares)) == len(squares)
    assert all(0 <= r < N and 0 <= c < N for r, c in squares)
    K = len(clause_sq)
    return N, squares, K


def army_exists(squares, n_rooks, n_bishops, bishop_dirs):
    model = cp_model.CpModel()
    R = {s: model.NewBoolVar('R%d_%d' % s) for s in squares}
    Bv = {s: model.NewBoolVar('B%d_%d' % s) for s in squares}
    for s in squares:
        model.Add(R[s] + Bv[s] <= 1)
    for s, t in itertools.combinations(squares, 2):
        same_line = s[0] == t[0] or s[1] == t[1]
        diag = (s[1] - s[0] == t[1] - t[0]) or (bishop_dirs == 2 and s[0] + s[1] == t[0] + t[1])
        if same_line:   # a rook attacks everything on its row and column
            model.Add(R[s] + R[t] <= 1)
            model.Add(R[s] + Bv[t] <= 1)
            model.Add(Bv[s] + R[t] <= 1)
        if diag:        # a bishop attacks everything on its diagonals
            model.Add(Bv[s] + Bv[t] <= 1)
            model.Add(Bv[s] + R[t] <= 1)
            model.Add(R[s] + Bv[t] <= 1)
    model.Add(sum(R.values()) == n_rooks)
    model.Add(sum(Bv.values()) == n_bishops)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    st = solver.Solve(model)
    return st in (cp_model.OPTIMAL, cp_model.FEASIBLE)


if __name__ == '__main__':
    count, seed, wb, dirs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(seed)
    # the example of Fig. 3: (x1 v x2) & (~x1 v x2) & (x1 v ~x2): board side must be 121
    fig3 = [[(1, True), (2, True)], [(1, False), (2, True)], [(1, True), (2, False)]]
    N, sq, K = build_board(2, fig3, 3)
    assert N == 121, N
    stats = {'sat': 0, 'unsat': 0}
    false_yes = false_no = 0
    biggest = 0
    for it in range(count):
        v, cls = random_formula(rng)
        truth = satisfiable(v, cls)
        N, squares, K = build_board(v, cls, wb)
        ans = army_exists(squares, v, len(cls) + wb * K, dirs)
        biggest = max(biggest, N)
        stats['sat' if truth else 'unsat'] += 1
        if ans and not truth:
            false_yes += 1
        if truth and not ans:
            false_no += 1
    print('Theorem 5, ballast %d per clause square, bishops with %d direction(s): %d formulas (%d satisfiable, %d not); '
          'false "yes": %d, false "no": %d; largest board side %d'
          % (wb, dirs, count, stats['sat'], stats['unsat'], false_yes, false_no, biggest))
