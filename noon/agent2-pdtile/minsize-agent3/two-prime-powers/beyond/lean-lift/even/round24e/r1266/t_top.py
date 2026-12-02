"""R1266, after the reports: Lemma S1266+ (referee r1266b's) against exact counts.
usage: t_top.py n COUNT SEED     (n prime to 3, divisible by 25)
B: twenty-four elements, one full group (6,6,4,4,4) or (8,4,4,4,4) at a level i of 5 (i = 1; i = 2 in three of ten
multisets when 125 divides n); the digits of 5 above i are structured class by class (five different digits and one
more, (3,1,1,1,1) and one more, pairs, one subclass, free), the residues modulo the other primes from the whole range or
from a pool, half of the time in pairs.  A = B without six of its elements (any six; half of the time chosen so that both
classes of six, or the class of eight, lose an odd number).  For every A that is not large, exactly over all 2^18
signings: p5 = the number of signings outside F_0 that are bad at some power of 5, and |N'(A)|.
ASSERTS: p5 <= 72 under (6,6,4,4,4) and p5 = 0 under (8,4,4,4,4); |N'(A)| <= 360, respectively 288;
and for a large A: |N'(A)| at most the number of its list."""
import sys, random
import numpy as np
import lib1266 as L
n, cnt, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
assert n % 3 != 0 and n % 25 == 0
rng = random.Random(seed)
LARGE = {(4, 4, 4, 4, 2): 544, (6, 4, 4, 2, 2): 512, (6, 6, 2, 2, 2): 482, (8, 4, 2, 2, 2): 480, (10, 2, 2, 2, 2): 484}
S18 = L.exactn.Signings(18); AR = np.arange(1 << 18, dtype=np.int32)
TOT = np.zeros(1 << 18, dtype=np.int8)
for i in range(18): TOT += (1 - 2 * ((AR >> i) & 1)).astype(np.int8)
DS = [d for d in L.divisors(n) if d > 1]
P5 = [d for d in DS if all(d % q for q in (7, 11, 13))]          # the powers of 5
f = L.exactn.factor(n); e5 = f[5]; rest = n // 5 ** e5
def digits(size):
    """digits of 5 above the level of the list, for one class of B: a list of `size` numbers below 5"""
    r = rng.random()
    if size >= 6 and r < 0.35:      # five different digits, the others anywhere
        d = list(range(5)); rng.shuffle(d); return d + [rng.randrange(5) for _ in range(size - 5)]
    if size == 8 and r < 0.55:      # (3,1,1,1,1) and one more
        d = list(range(5)); rng.shuffle(d); return d + [d[0], d[0], rng.randrange(5)]
    if r < 0.7:                     # pairs
        d = [rng.randrange(5) for _ in range(size // 2)]; return [x for x in d for _ in (0, 1)]
    if r < 0.8: return [rng.randrange(5)] * size
    return [rng.randrange(5) for _ in range(size)]
st = dict(N=0, large=0, m66=0, m84=0, n66=0, n84=0, c66=0, c84=0, hit72=0, pos84=0)
for it in range(cnt):
    lst = rng.choice([(6, 6, 4, 4, 4), (8, 4, 4, 4, 4)])
    lev2 = (e5 >= 3 and rng.random() < 0.3)          # the list at the second level of 5
    perm = list(range(5)); rng.shuffle(perm)
    B = []; cls = []
    base = rng.randrange(5)
    for q, size in zip(perm, lst):
        d2 = digits(size); d3 = digits(size) if rng.random() < 0.5 else [rng.randrange(5)] * size
        for t in range(size):
            if lev2: r5 = base + 5 * q + 25 * d2[t]
            else: r5 = q + 5 * d2[t] + (25 * d3[t] if e5 >= 3 else 0)
            B.append(r5 % 5 ** e5); cls.append(q)
    # the other primes
    if rest > 1:
        pool = list(range(rest)) if rng.random() < 0.5 else rng.sample(range(rest), rng.choice([1, 2, 3]))
        o = [rng.choice(pool) for _ in range(24)]
        if rng.random() < 0.5:
            for t in range(0, 24, 2): o[t + 1] = o[t]
        B = [L.crt(b, x, 5 ** e5, rest) for b, x in zip(B, o)]
    # six elements out
    idx = list(range(24))
    if rng.random() < 0.5:
        out = []
        big = [q for q, size in zip(perm, lst) if size >= 6]
        for q in big:
            members = [t for t in idx if cls[t] == q]; k = rng.choice([1, 1, 1, 3]) if len(members) == 8 else 1
            out += members[-k:] if rng.random() < 0.7 else rng.sample(members, k)
        others = [t for t in idx if t not in out and cls[t] not in big]
        small = [q for q in perm if q not in big]
        if rng.random() < 0.6:      # the rest from one class of four, or from two
            q0 = rng.choice(small); m0 = [t for t in others if cls[t] == q0]; need = 6 - len(out)
            out += m0[:min(need, 4)]
            if len(out) < 6: out += rng.sample([t for t in others if t not in out], 6 - len(out))
        else: out += rng.sample(others, 6 - len(out))
    else: out = rng.sample(idx, 6)
    A = [B[t] for t in idx if t not in out]; assert len(A) == 18
    a = np.zeros(1 << 18, dtype=bool); a5 = np.zeros(1 << 18, dtype=bool)
    for d in DS:
        ix = S18.bad_at(A, d)
        if len(ix):
            a[ix] = True
            if d in P5: a5[ix] = True
    a &= (TOT != 0); a5 &= (TOT != 0); npr = int(a.sum()); p5 = int(a5.sum())
    # large?
    i = 1; key = None
    while n % 5 ** i == 0:
        c = {}
        for x in A: c[x % 5 ** i] = c.get(x % 5 ** i, 0) + 1
        if len(c) > 1:
            key = tuple(sorted(c.values(), reverse=True)) if len(c) == 5 else None; break
        i += 1
    st['N'] += 1
    if key in LARGE:
        st['large'] += 1; assert npr <= LARGE[key], (B, out, npr); continue
    if lst == (6, 6, 4, 4, 4):
        assert p5 <= 72 and npr <= 360, (B, out, p5, npr)
        st['c66'] += 1; st['m66'] = max(st['m66'], p5); st['n66'] = max(st['n66'], npr); st['hit72'] += (p5 == 72)
    else:
        assert p5 == 0 and npr <= 288, (B, out, p5, npr)
        st['c84'] += 1; st['n84'] = max(st['n84'], npr)
print("Lemma S1266+ on unions of eighteen elements, Z_%d, seed %d: %d unions; %d large (each at most the number of its list: ASSERTED)" % (n, seed, st['N'], st['large']))
print("   under (6,6,4,4,4), not large: %d unions; p5 <= 72 and |N'| <= 360 ASSERTED for each; largest p5 = %d (p5 = 72 in %d unions); largest |N'| = %d" % (st['c66'], st['m66'], st['hit72'], st['n66']))
print("   under (8,4,4,4,4), not large: %d unions; p5 = 0 and |N'| <= 288 ASSERTED for each; largest |N'| = %d" % (st['c84'], st['n84']))
