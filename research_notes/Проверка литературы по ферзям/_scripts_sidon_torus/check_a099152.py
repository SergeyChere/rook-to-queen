# Non-toroidal semi-queens: permutations p of {0..n-1} with all p(i)+i distinct (OEIS A099152).
import sys, time
def count(n):
    full = (1 << n) - 1
    cnt = 0
    def rec(r, cols, diag):
        nonlocal cnt
        if r == n:
            cnt += 1; return
        free = full & ~cols & ~(diag >> r)     # diag bit s = c + r  ->  column c blocked if bit (c+r) set
        while free:
            b = free & -free
            free ^= b
            rec(r + 1, cols | b, diag | (b << r))
    rec(0, 0, 0)
    return cnt
exp = [1, 1, 1, 3, 7, 23, 83, 405, 2113, 12657, 82297, 596483, 4698655]
t0 = time.time()
got = [count(n) for n in range(0, 12)]
print("n = 0..11:", got, "match OEIS:", got == exp[:12], "time %.1f s" % (time.time() - t0))
A = [1, 1, 1, 3, 7, 23, 83, 405, 2113, 12657, 82297, 596483, 4698655, 40071743, 367854835, 3622508685,
     38027715185, 424060091065, 5006620130753, 62395131973755, 818456924866815, 11271715349614463, 162620408199641115]
print("ratios a(n)/a(n-1), n = 16..22:", ["%.3f" % (A[n] / A[n - 1]) for n in range(16, 23)])
r = A[22] / A[21]; d = r - A[21] / A[20]
print("naive extrapolation a(23) ~ %.3e (ratio ~ %.2f)" % (A[22] * (r + d), r + d))
