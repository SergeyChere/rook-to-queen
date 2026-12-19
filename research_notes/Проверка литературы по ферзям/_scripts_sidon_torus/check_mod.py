# Independent check of the modular claims for the toroidal semi-queens system
# (one piece in every row, column and broken diagonal (c-r) mod n of the n x n torus).
import sys
from itertools import combinations

def val2(x, j):
    """2-adic valuation of x modulo 2^j (j if x == 0 mod 2^j)."""
    x %= (1 << j)
    if x == 0:
        return j
    v = 0
    while x % 2 == 0:
        x //= 2; v += 1
    return v

def solvable_mod_2j(n, j):
    """Is the system 'sum over each row / column / diagonal = 1' solvable over Z/2^j ?"""
    M = 1 << j
    rows = 3 * n
    cols = n * n
    A = [[0] * cols for _ in range(rows)]
    for r in range(n):
        for c in range(n):
            k = r * n + c
            A[r][k] = 1
            A[n + c][k] = 1
            A[2 * n + ((c - r) % n)][k] = 1
    b = [1] * rows
    piv = 0
    while piv < min(rows, cols):
        # find entry of minimal valuation in the remaining submatrix
        best = None; bv = j
        for i in range(piv, rows):
            Ai = A[i]
            for k in range(piv, cols):
                if Ai[k]:
                    v = val2(Ai[k], j)
                    if v < bv:
                        bv = v; best = (i, k)
                        if v == 0: break
            if bv == 0: break
        if best is None:
            break
        i0, k0 = best
        A[piv], A[i0] = A[i0], A[piv]
        b[piv], b[i0] = b[i0], b[piv]
        if k0 != piv:
            for row in A:
                row[piv], row[k0] = row[k0], row[piv]
        p = A[piv][piv]
        pu = p >> bv                      # unit part
        inv = pow(pu, -1, M)
        # row elimination (tracked on b)
        for i in range(piv + 1, rows):
            a = A[i][piv]
            if a:
                q = ((a >> bv) * inv) % M   # a = q * p  (mod M) since val(a) >= bv
                Ai = A[i]; Ap = A[piv]
                for k in range(piv, cols):
                    if Ap[k]:
                        Ai[k] = (Ai[k] - q * Ap[k]) % M
                b[i] = (b[i] - q * b[piv]) % M
        # column elimination (not tracked: change of variables)
        Ap = A[piv]
        for k in range(piv + 1, cols):
            Ap[k] = 0
        piv += 1
    for i in range(rows):
        d = A[i][i] if i < cols else 0
        if val2(d, j) > val2(b[i], j):
            return False
    return True

def theory(n, j):
    """Predicted: inconsistent over Z/2^j  iff  1 <= v2(n) <= j."""
    v = 0; m = n
    while m % 2 == 0:
        m //= 2; v += 1
    return not (1 <= v <= j)

def solvable_mod_p(n, p):
    """Gaussian elimination over GF(p), p prime."""
    rows = 3 * n; cols = n * n
    A = [[0] * (cols + 1) for _ in range(rows)]
    for r in range(n):
        for c in range(n):
            k = r * n + c
            A[r][k] = 1; A[n + c][k] = 1; A[2 * n + ((c - r) % n)][k] = 1
    for i in range(rows): A[i][cols] = 1
    rank = 0
    for k in range(cols):
        pr = None
        for i in range(rank, rows):
            if A[i][k] % p:
                pr = i; break
        if pr is None: continue
        A[rank], A[pr] = A[pr], A[rank]
        inv = pow(A[rank][k], -1, p)
        A[rank] = [(x * inv) % p for x in A[rank]]
        for i in range(rows):
            if i != rank and A[i][k] % p:
                f = A[i][k]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[rank])]
        rank += 1
        if rank == rows: break
    for i in range(rank, rows):
        if A[i][cols] % p: return False, rank
    return True, rank

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    print("n | solvable over Z/2, Z/4, Z/8, Z/16, Z/32 | matches theory (inconsistent iff 1<=v2(n)<=j)")
    ok = True
    for n in range(2, N + 1):
        res = [solvable_mod_2j(n, j) for j in range(1, 6)]
        th = [theory(n, j) for j in range(1, 6)]
        ok &= (res == th)
        print(n, ["S" if x else "-" for x in res], "OK" if res == th else "MISMATCH")
    print("all match:", ok)
    print("GF(p) checks (p = 2, 3, 5, 7): solvable?, rank; expected rank = 3n-2-[p | n]")
    for n in range(2, min(N, 16) + 1):
        out = []
        for p in (2, 3, 5, 7):
            s, rk = solvable_mod_p(n, p)
            exp_rank = 3 * n - 2 - (1 if n % p == 0 else 0)
            out.append((p, "S" if s else "-", rk, "rank ok" if rk == exp_rank else "RANK?"))
        print(n, out)
