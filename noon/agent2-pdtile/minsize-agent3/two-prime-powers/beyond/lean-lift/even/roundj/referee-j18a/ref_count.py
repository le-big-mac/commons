# Referee j18a: an exact counter from the definition, written without looking at the author's counter's method
# beyond its description (the author divides by cyclotomic polynomials; I do not).
# A signing eps is bad at d iff c = sum_b eps_b [b mod d] in the group ring Z[Z_d] goes to 0 in Z[zeta_d].
# Z[Z_d] = tensor of Z[Z_(p^a)] over the prime powers of d (CRT); Z[zeta_d] = tensor of Z[zeta_(p^a)];
# the kernel of Z[Z_(p^a)] -> Z[zeta_(p^a)] is the functions that are constant on the cosets of p^(a-1) Z_(p^a)
# (the multiples of Phi_(p^a)(x) = 1 + y + ... + y^(p-1), y = x^(p^(a-1))).  So with r = low + t p^(a-1):
#   D(e_r) = e_(low,t) for t < p-1,  D(e_(low,p-1)) = - sum_(t<p-1) e_(low,t)
# is an isomorphism of the quotient with Z^(phi(p^a)), and eps is bad at d iff the tensor of the D's kills c.
# All 2^m signings: meet of two halves (every pair of half-signings is one signing; all are looked at).
import sys, itertools, cmath, random
from math import comb

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def divisors(n):
    ds = [1]
    for p, a in factor(n).items(): ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)
def image(b, d):
    # the image of the group element b mod d in Z^(phi(d)), as a dict index-tuple -> coefficient, then flattened
    vec = {(): 1}
    for p, a in sorted(factor(d).items()):
        q = p ** a; r = b % q; low = r % (q // p); t = r // (q // p)
        new = {}
        if t < p - 1:
            for k, c in vec.items(): new[k + ((low, t),)] = c
        else:
            for k, c in vec.items():
                for tt in range(p - 1): new[k + ((low, tt),)] = -c
        vec = new
    return vec
def bad_sets(B, n):
    m = len(B); h = m // 2
    L = B[:h]; R = B[h:]
    bad = bytearray(1 << m)          # bad[l * 2^(m-h) + r]
    per = {}
    for d in divisors(n):
        imgs = [image(b, d) for b in B]
        keys = sorted({k for v in imgs for k in v}); idx = {k: i for i, k in enumerate(keys)}
        dim = len(keys)
        vecs = []
        for v in imgs:
            x = [0] * dim
            for k, c in v.items(): x[idx[k]] = c
            vecs.append(x)
        def sums(vs):
            S = [tuple([0] * dim)]
            for v in vs:          # sign +1 then -1; index bit set = sign -1
                S = [tuple(a + c for a, c in zip(s, v)) for s in S] + [tuple(a - c for a, c in zip(s, v)) for s in S]
            return S
        SL = sums(vecs[:h]); SR = sums(vecs[h:])
        table = {}
        for r, s in enumerate(SR): table.setdefault(s, []).append(r)
        cnt = 0
        for l, s in enumerate(SL):
            neg = tuple(-a for a in s)
            for r in table.get(neg, ()):
                bad[(l << (m - h)) | r] = 1; cnt += 1
        if cnt: per[d] = cnt
    return bad, per
def first_split(B, n):
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for b in B: cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1: return tuple(sorted(cl.values(), reverse=True)), j
        j += 1
    return (len(B),), None
def sum0_count(B, bad):
    # sum of the signs is 0: counted from the index bits (bit set = sign -1) -- order of bits as built in sums()
    m = len(B)
    return sum(1 for i in range(1 << m) if bad[i] and bin(i).count("1") * 2 == m)

# ---- self-test against floating evaluation at every n-th root of unity (small cases; the definition itself) ----
random.seed(5)
fails = 0; tests = 0
for n in (9, 15, 21, 27, 45, 63, 105, 135, 225, 315):
    for _ in range(12):
        m = random.choice([6, 7, 8, 9, 10])
        B = [random.randrange(n) for _ in range(m)]
        if random.random() < 0.6:      # make bad signings likely: pairs and structured elements
            B = [random.choice([0, n // 3, 2 * n // 3, n // 5 if n % 5 == 0 else 1, 1, 2]) for _ in range(m)]
        bad, per = bad_sets(B, n)
        h = m // 2
        # brute: sign of element i is -1 iff its bit is set; element order in index: left half bits high.
        # In sums(): the element added LAST takes the highest bit of the half-index.
        cntb = 0
        for idx in range(1 << m):
            l = idx >> (m - h); r = idx & ((1 << (m - h)) - 1)
            eps = [(-1 if (l >> i) & 1 else 1) for i in range(h)] + [(-1 if (r >> i) & 1 else 1) for i in range(m - h)]
            isbad = False
            for k in range(n):
                z = sum(e * cmath.exp(2j * cmath.pi * k * b / n) for e, b in zip(eps, B))
                if abs(z) < 1e-9: isbad = True; break
            if isbad != bool(bad[idx]): fails += 1
            cntb += isbad
        tests += 1
print("self-test: %d multisets of 6 to 10 elements on ten moduli, every signing compared with evaluation at all n-th roots (floating, 1e-9): signings that differ: %d" % (tests, fails))
assert fails == 0

cases = [
 ("R14a Theorem R / T18 part 0: (14,2,2), said 57594", 2835, [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691], 57594, (14, 2, 2)),
 ("J18 table (T18): (10,4,4), said 57558", 2835, [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468], 57558, (10, 4, 4)),
 ("J18 table (R8): (8,6,4) on Z_4725, said 57528", 4725, [235, 235, 955, 955, 1595, 1595, 1675, 1675, 1701, 1701, 2703, 2703, 3354, 3354, 3402, 3402, 3890, 3890], 57528, (8, 6, 4)),
]
# the lists are held against the J18 text (typed here from it): each must stand there character for character
J = " ".join(open("/home/agent3/lean/lift-check/even/roundj/j18/result.as-returned.md", encoding="utf-8").read().split())
for name, n, B, said, sp in cases:
    assert str(B) in J, name
    assert len(B) == 18
    bad, per = bad_sets(B, n)
    tot = sum(bad); s0 = sum0_count(B, bad)
    fs, lvl = first_split(B, n)
    print("CASE", name)
    print("   n = %d ; first split from the definition: %s at level %s ; bad signings: %d of %d ; of sum 0: %d ; outside: %d ; said: %d ; %s"
          % (n, fs, lvl, tot, 1 << 18, s0, tot - s0, said, "AGREES" if tot == said and fs == sp else "DIFFERENT"))
    print("   bad at d (every divisor of n with a bad signing):", per)
    assert s0 == comb(18, 9)
print("RESULT ref_count done")
