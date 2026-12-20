"""A Monte Carlo check of Proposition 3 of the paper on large boards.

    python3 mc_limit.py        (about a minute; the output is mc_limit.txt)

We take random permutations and count the share of those with no pair of pieces attacking each other along a
diagonal at distance at most h. We compare it with the limit exp(-d*h) and with exp(-lam(n, h)), where
lam(n, h) = d * sum_{t<=h} (n-t)^2 / (n(n-1)) is the mean number of such pairs. The seed is fixed.
"""
import numpy as np, math, sys
rng = np.random.default_rng(20261219)
def lam(n,h,d): return d*sum((n-t)**2 for t in range(1,h+1))/(n*(n-1))
def run(n, h, d, samples, chunk=20000):
    ok = 0
    for _ in range(samples//chunk):
        p = np.argsort(rng.random((chunk, n)), axis=1)
        good = np.ones(chunk, dtype=bool)
        for t in range(1, h+1):
            diff = p[:, t:] - p[:, :-t]
            good &= ~(diff == t).any(axis=1)
            if d == 2:
                good &= ~(diff == -t).any(axis=1)
        ok += int(good.sum())
    return ok/ (samples//chunk*chunk)
for (n,h,d) in [(100,2,1),(100,3,1),(100,2,2),(400,2,1),(400,3,2)]:
    S = 400000
    est = run(n,h,d,S)
    se = math.sqrt(est*(1-est)/S)
    print("n=%d h=%d dirs=%d: MC %.4f +- %.4f; exp(-d h)=%.4f; exp(-lam(n,h))=%.4f" % (n,h,d,est,se,math.exp(-d*h),math.exp(-lam(n,h,d))))
