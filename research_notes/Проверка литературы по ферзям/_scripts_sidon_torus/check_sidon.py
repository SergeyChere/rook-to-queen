# Check Lemma 3 (Erdős–Turán type set) for small primes, in both forms:
#  (a) paper's form:    a_i = 2 p i + (i^2 mod p), i = 0..p-1
#  (b) original 1941:   a_k = 2 p k + (k^2 mod p), k = 1..p-1  (residue in [1, p-1])
#  (c) what fails: multiplier p instead of 2p
def primes(n):
    s = [True] * (n + 1); s[0] = s[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            for k in range(i * i, n + 1, i): s[k] = False
    return [i for i, x in enumerate(s) if x]

def is_sidon(a):
    seen = set()
    for i in range(len(a)):
        for j in range(i, len(a)):
            s = a[i] + a[j]
            if s in seen: return False
            seen.add(s)
    return True

bad_a = []; bad_b = []; bad_c = []
for p in primes(400):
    A = [2 * p * i + (i * i) % p for i in range(p)]
    B = A[1:]
    C = [p * i + (i * i) % p for i in range(p)]
    if not is_sidon(A): bad_a.append(p)
    if not is_sidon(B): bad_b.append(p)
    if not is_sidon(C): bad_c.append(p)
    assert max(A) < 2 * p * p
print("primes up to 400; failures of form (a):", bad_a, " form (b):", bad_b)
print("multiplier p instead of 2p fails for:", bad_c[:15], "...")
# composite moduli: does the same formula work?
badm = [m for m in range(2, 120) if not is_sidon([2 * m * i + (i * i) % m for i in range(m)])]
print("moduli m<120 (any integer) where {2mi + (i^2 mod m)} is NOT Sidon:", badm)
