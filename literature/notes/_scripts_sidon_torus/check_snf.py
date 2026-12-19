# Smith normal form (invariant factors) of the 3n x n^2 line-cell incidence matrix of the torus (cyclic Latin square).
from math import gcd
def snf_diag(A):
    A = [row[:] for row in A]
    R, C = len(A), len(A[0])
    diag = []
    t = 0
    while t < min(R, C):
        # find nonzero entry with minimal absolute value in submatrix
        best = None
        for i in range(t, R):
            for j in range(t, C):
                if A[i][j] != 0 and (best is None or abs(A[i][j]) < abs(A[best[0]][best[1]])):
                    best = (i, j)
        if best is None: break
        i, j = best
        A[t], A[i] = A[i], A[t]
        for row in A: row[t], row[j] = row[j], row[t]
        while True:
            p = A[t][t]
            changed = False
            for i in range(t + 1, R):
                if A[i][t] != 0:
                    q = A[i][t] // p
                    if q:
                        A[i] = [a - q * b for a, b in zip(A[i], A[t])]
                    if A[i][t] != 0:
                        A[t], A[i] = A[i], A[t]; changed = True; break
            if changed: continue
            for j in range(t + 1, C):
                if A[t][j] != 0:
                    q = A[t][j] // p
                    if q:
                        for row in A: row[j] -= q * row[t]
                    if A[t][j] != 0:
                        for row in A: row[t], row[j] = row[j], row[t]
                        changed = True; break
            if changed: continue
            # ensure divisibility of the rest by p
            bad = None
            for i in range(t + 1, R):
                for j in range(t + 1, C):
                    if A[i][j] % p != 0: bad = (i, j); break
                if bad: break
            if bad:
                A[t] = [a + b for a, b in zip(A[t], A[bad[0]])]
                continue
            break
        diag.append(abs(A[t][t])); t += 1
    return diag
for n in range(2, 11):
    A = [[0] * (n * n) for _ in range(3 * n)]
    for r in range(n):
        for c in range(n):
            k = r * n + c
            A[r][k] = 1; A[n + c][k] = 1; A[2 * n + ((c - r) % n)][k] = 1
    d = snf_diag(A)
    from collections import Counter
    print(n, "rank", len(d), "invariant factors:", dict(Counter(d)), "expected: {1: %d, %d: 1}" % (3 * n - 3, n))
