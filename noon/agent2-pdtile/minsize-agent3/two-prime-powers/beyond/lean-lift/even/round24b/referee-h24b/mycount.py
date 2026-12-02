# Referee h24b: an exact counter of my own, from the definition.
# B: 24 residues modulo n (n odd, prime to 3 here).  A signing is bad at d | n if sum eps_b zeta^b = 0 for the primitive
# d-th roots zeta.  Exact test: Z[zeta_d] = tensor over p | d of Z[zeta_(p^a)], and an element sum c(r) x^r of Z[x]/(x^(p^a) - 1)
# vanishes at zeta_(p^a) exactly if c(r0 + t p^(a-1)) does not depend on t (t = 0..p-1) for every r0 < p^(a-1).
# So x^b maps to the tensor of the vectors D_p(b) in Z^(p-1) (unit vector e_t if the top digit t < p-1, minus the all-ones vector if
# t = p-1), placed in the block of the class of b modulo d/rad(d).  The map is linear and its kernel is the ideal: exact, integers only.
# Signings: two halves of twelve elements, 4096 each; a signing is bad at d iff vector(half 1) = -vector(half 2).
import numpy as np
from math import gcd

def factor(n):
    f = {}
    p = 3
    m = n
    assert n % 2 == 1
    while p * p <= m:
        while m % p == 0:
            f[p] = f.get(p, 0) + 1
            m //= p
        p += 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)

BITS = ((np.arange(4096)[:, None] >> np.arange(12)[None, :]) & 1).astype(np.int8) * 2 - 1   # 4096 x 12 signs
SIG = BITS.sum(axis=1).astype(np.int64)                                                     # sum of each half signing
BITSF = BITS.astype(np.float32)

def element_matrix(B, d):
    # rows: the 24 elements; columns: (class modulo d/rad(d)) x tensor of Z^(p-1)
    f = factor(d)
    primes = sorted(f)
    rad = 1
    for p in primes:
        rad *= p
    low = d // rad
    dims = [p - 1 for p in primes]
    blk = 1
    for x in dims:
        blk *= x
    classes = sorted({b % low for b in B})
    cid = {c: j for j, c in enumerate(classes)}
    M = np.zeros((len(B), len(classes) * blk), dtype=np.int8)
    for row, b in enumerate(B):
        v = np.ones(1, dtype=np.int8)
        for p in primes:
            pa = p ** f[p]
            t = (b % pa) // (pa // p)
            if t < p - 1:
                w = np.zeros(p - 1, dtype=np.int8)
                w[t] = 1
            else:
                w = -np.ones(p - 1, dtype=np.int8)
            v = np.kron(v, w)
        j = cid[b % low]
        M[row, j * blk:(j + 1) * blk] = v
    keep = np.any(M != 0, axis=0)
    return M[:, keep]

def bad_pairs(B, d):
    # the signings outside F_0 that are bad at d, as codes i1 * 4096 + i2 (sorted array)
    M = element_matrix(B, d).astype(np.float32)
    V1 = (BITSF @ M[:12]).astype(np.int8)
    V2 = (-(BITSF @ M[12:])).astype(np.int8)
    d1 = {}
    for i in range(4096):
        d1.setdefault(V1[i].tobytes(), []).append(i)
    d2 = {}
    for i in range(4096):
        k = V2[i].tobytes()
        if k in d1:
            d2.setdefault(k, []).append(i)
    out = []
    for k, l2 in d2.items():
        l1 = np.array(d1[k], dtype=np.int64)
        l2 = np.array(l2, dtype=np.int64)
        s1 = SIG[l1]
        s2 = SIG[l2]
        for a in np.unique(s1):
            i1 = l1[s1 == a]
            i2 = l2[s2 != -a]
            if len(i2):
                out.append((i1[:, None] * 4096 + i2[None, :]).ravel())
    if out:
        return np.unique(np.concatenate(out))
    return np.zeros(0, dtype=np.int64)

def count(B, n, detail=False):
    # |N'(B)|: outside F_0, bad at some divisor e > 1 of n prime to 3
    assert len(B) == 24
    per = {}
    for d in divisors(n):
        if d == 1 or d % 3 == 0:
            continue
        per[d] = bad_pairs(B, d)
    allp = np.unique(np.concatenate(list(per.values()))) if per else np.zeros(0, dtype=np.int64)
    if detail:
        return len(allp), per, allp
    return len(allp)

def union(per, ds):
    arrs = [per[d] for d in ds if d in per]
    if not arrs:
        return np.zeros(0, dtype=np.int64)
    return np.unique(np.concatenate(arrs))

# ---- structure of the levels of 5, from the text's definitions ----
def level_structure(B, n, k):
    # groups at level k of 5: classes modulo 5^(k-1); subclasses: classes modulo 5^k
    groups = {}
    for b in B:
        groups.setdefault(b % 5 ** (k - 1), {}).setdefault(b % 5 ** k, []).append(b)
    fulls = []
    outside = []
    g = 0
    for key, subs in groups.items():
        sizes = tuple(sorted((len(v) for v in subs.values()), reverse=True))
        if len(sizes) == 5:
            fulls.append(sizes)
        else:
            outside.extend(sizes)
            g += 1
    return tuple(sorted(fulls, reverse=True)), tuple(sorted(outside, reverse=True)), g

def v5(n):
    a = 0
    while n % 5 == 0:
        n //= 5
        a += 1
    return a

def is_heavy(B, n):
    for k in range(1, v5(n) + 1):
        fulls, outside, g = level_structure(B, n, k)
        if len(fulls) == 1 and not outside and all(x % 2 == 0 for x in fulls[0]):
            return True
    return False

if __name__ == "__main__":
    import sys, itertools, cmath, random
    # self-test against the definition with floating roots on small cases (m = 24 is too many for brute force:
    # test the per-divisor vector criterion on random integer coefficient vectors instead, and the whole on
    # twenty-four elements with many repeats, by brute force over the sign sums per residue)
    rng = random.Random(5)
    for n in (35, 175, 275, 385, 1225):
        for trial in range(40):
            # criterion test: random small-coefficient element of Z[x]/(x^n - 1) given as a multiset with signs
            m = rng.randint(1, 10)
            Bs = [rng.randrange(n) for _ in range(m)]
            if rng.random() < 0.5:
                # make something that vanishes at some d: add a full orbit of a prime
                p = rng.choice([q for q in factor(n)])
                b0 = rng.randrange(n)
                Bs = Bs[:2] + [(b0 + t * (n // p)) % n for t in range(p)]
            eps = [rng.choice([1, -1]) for _ in Bs]
            if rng.random() < 0.5 and len(Bs) >= 5:
                eps = [1] * len(Bs)
            for d in divisors(n):
                if d == 1:
                    continue
                Md = element_matrix(Bs, d).astype(np.int64)
                vec = (np.array(eps)[:, None] * Md).sum(axis=0)
                exact_zero = not vec.any()
                z = cmath.exp(2j * cmath.pi / d)
                val = sum(e * z ** (b % d) for e, b in zip(eps, Bs))
                float_zero = abs(val) < 1e-7
                assert exact_zero == float_zero, (n, d, Bs, eps, val)
    print("criterion self-test passed")
