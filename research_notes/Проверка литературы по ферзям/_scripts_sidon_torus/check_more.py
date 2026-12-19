import sys, math
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_mod import solvable_mod_2j, theory

# 1) modular solvability up to n = 40 for moduli 2, 4, 8, 16, 32, 64
ok = True
rows = []
for n in range(2, 41):
    res = [solvable_mod_2j(n, j) for j in range(1, 7)]
    th = [theory(n, j) for j in range(1, 7)]
    ok &= (res == th)
    if n % 2 == 0:
        rows.append((n, ''.join('S' if x else '-' for x in res)))
print("n even: solvable over Z/2,4,8,16,32,64 (S = solvable, - = inconsistent)")
for r in rows: print("  n=%2d  %s" % r)
print("matches 'inconsistent mod 2^j iff 1 <= v2(n) <= j' for all n = 2..40:", ok)

# 2) explicit certificate check: weights q*r (rows), -q*c (cols), q*d (diags), q = odd part of n, modulus 2^a = 2-part of n
for n in range(2, 41, 2):
    a = 0; q = n
    while q % 2 == 0: q //= 2; a += 1
    M = 1 << a
    assert all((q * r - q * c + q * ((c - r) % n)) % M == 0 for r in range(n) for c in range(n))
    tot = (sum(q * r for r in range(n)) - sum(q * c for c in range(n)) + sum(q * d for d in range(n))) % M
    assert tot == M // 2, (n, tot)
print("certificate with weights q*r, -q*c, q*d modulo 2^v2(n) verified for even n <= 40 (total weight = 2^(v2(n)-1))")

# 3) brute-force counts: toroidal semi-queens (A006717) and toroidal queens (A007705)
def count(n, queens):
    cnt = 0
    usedc = [False] * n; usedd = [False] * n; useds = [False] * n
    def rec(r):
        nonlocal cnt
        if r == n:
            cnt += 1; return
        for c in range(n):
            d = (c - r) % n; s = (c + r) % n
            if usedc[c] or usedd[d] or (queens and useds[s]): continue
            usedc[c] = usedd[d] = True
            if queens: useds[s] = True
            rec(r + 1)
            usedc[c] = usedd[d] = False
            if queens: useds[s] = False
    rec(0)
    return cnt
print("semi-queens on torus, n = 1..11:", [count(n, False) for n in range(1, 12)])
print("queens on torus, n = 1..13:", [count(n, True) for n in range(1, 14)])

# 4) EMM asymptotic vs exact values of A006717
A = [1, 3, 15, 133, 2025, 37851, 1030367, 36362925, 1606008513, 87656896891, 5778121715415,
     452794797220965, 41609568918940625, 4431651025621584195, 541552703138974221087]
for k, z in enumerate(A):
    n = 2 * k + 1
    approx = math.exp(-0.5) * math.factorial(n) ** 2 / n ** (n - 1)
    if n in (5, 9, 13, 17, 21, 25, 29): print("  n=%2d exact/asymptotic = %.4f" % (n, z / approx))
