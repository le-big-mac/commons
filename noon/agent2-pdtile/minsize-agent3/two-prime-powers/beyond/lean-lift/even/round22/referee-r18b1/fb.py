# Referee: Fact K20, the sentences on Exc of Lemma F22 (F.3) and Remark U, against exact counts on TWENTY elements.
# usage: fb.py SEED SECONDS
import sys, time, random
import numpy as np
from rl import *
from consts import pure

seed = int(sys.argv[1]); secs = float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
stat = {}; mx = {}; fails = 0
def cnt(k, v=1): stat[k] = stat.get(k, 0) + v
def big(k, v):
    if k not in mx or v > mx[k]: mx[k] = v
def chk(name, cond, info):
    global fails
    cnt("asserted " + name)
    if not cond:
        fails += 1
        print("FAIL", name, info, flush=True)

Z1001 = [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]
Z455 = [0, 196, 392, 133, 329, 70, 266, 7, 203, 399, 140, 336, 77, 273, 169, 65, 416, 312, 208, 104]
lists5 = [(4,4,4,4,4),(6,4,4,4,2),(6,6,4,2,2),(8,4,4,2,2),(8,6,2,2,2)]

def kind_build(q, big_sum):
    """residues modulo q and modulo 7 of twenty elements with a signing of kind q (11 or 13)"""
    rho = rng.randrange(7)
    others = [x for x in range(7) if x != rho]
    t0c = rng.randrange(q)
    rq = []; r7 = []
    singles = [c for c in range(q) if c != t0c]
    for c in singles: rq.append(c); r7.append(rho)
    if not big_sum:
        for x in others: rq.append(t0c); r7.append(x)          # the subclass of six, sign -v
    else:
        for x in others + [rho, rho]: rq.append(t0c); r7.append(x)   # the subclass of eight, sign v
    while len(rq) < 20:                                          # twins on a single subclass (sum 0 beside v)
        c = rng.choice(singles); rq += [c, c]; r7 += [rho, rho]
    return rq[:20], r7[:20]

def build():
    r = rng.random()
    if r < 0.02: return 1001, list(Z1001), "named Z_1001"
    if r < 0.04: return 455, list(Z455), "named Z_455"
    kind = rng.choice(["k11", "k11b", "k13", "k13b", "k7", "both", "rand5", "u20"])
    if kind == "u20":
        # variants of Remark U20's multiset: (4,4,4,4,4) at 5, the kind 13 with sum 20
        rq, r7 = kind_build(13, True)
        perm = list(range(20)); rng.shuffle(perm)
        r5 = [0] * 20
        ls = list(rng.choice(lists5 + [(4,4,4,4,4)] * 3))
        pos = 0
        for t, sz in enumerate(ls):
            for j in perm[pos:pos + sz]: r5[j] = t
            pos += sz
        n = 455
        B = [crt([r5[j], r7[j], rq[j]], [5, 7, 13]) for j in range(20)]
        return n, B, "u20 " + str(tuple(ls))
    if kind in ("k11", "k11b", "k13", "k13b"):
        q = 11 if kind.startswith("k11") else 13
        rq, r7 = kind_build(q, kind.endswith("b"))
        extra = rng.choice([1, 1, 5, 5, 13 if q == 11 else 11, 49])
        if extra == 49:
            mods = [49, q]; res = [[x + 7 * (rng.randrange(7) if rng.random() < 0.3 else 0) for x in r7], rq]
        elif extra == 1:
            mods = [7, q]; res = [r7, rq]
        else:
            ro = [rng.randrange(extra) for _ in range(20)]
            if extra == 5 and rng.random() < 0.6:
                ls = list(rng.choice(lists5)); perm = list(range(20)); rng.shuffle(perm); pos = 0
                for t, sz in enumerate(ls):
                    for j in perm[pos:pos + sz]: ro[j] = t
                    pos += sz
            if extra in (11, 13) and rng.random() < 0.5:
                x = rng.randrange(extra); ro = [x] * 20
            mods = [7, q, extra]; res = [r7, rq, ro]
        n = 1
        for mm in mods: n *= mm
        B = [crt([rs[j] for rs in res], mods) for j in range(20)]
        if rng.random() < 0.3:       # perturb one element at one prime
            j = rng.randrange(20); B[j] = rng.randrange(n)
        return n, B, kind
    if kind == "both":
        n = 1001
        B = list(Z1001)
        for _ in range(rng.randint(0, 2)):
            j = rng.randrange(20); p = rng.choice([7, 11, 13])
            B[j] = crt([B[j] % (1001 // p), rng.randrange(p)], [1001 // p, p])
        return n, B, "both"
    if kind == "k7":
        # even sizes at 7 (sum +-14) with a structure of 5 and sometimes 11 or 13
        ls7 = rng.choice([(4,4,4,2,2,2,2), (6,4,2,2,2,2,2), (4,4,4,2,2,2,2), (8,2,2,2,2,2,2), (6,6,2,2,2,2,0), (4,4,4,4,2,2,0)])
        r7 = []
        for t, sz in enumerate(ls7): r7 += [t] * sz
        rng.shuffle(r7)
        ls = list(rng.choice(lists5)); r5 = []
        for t, sz in enumerate(ls): r5 += [t] * sz
        if rng.random() < 0.5: rng.shuffle(r5)
        extra = rng.choice([1, 1, 11, 13])
        mods = [5, 7] + ([extra] if extra > 1 else [])
        res = [r5, r7] + ([[rng.randrange(extra) for _ in range(20)]] if extra > 1 else [])
        n = 35 * extra
        B = [crt([rs[j] for rs in res], mods) for j in range(20)]
        return n, B, "k7"
    n = rng.choice([385, 455, 77, 91, 1001, 595, 665, 119, 133])
    ls = list(rng.choice(lists5)); r5 = []
    for t, sz in enumerate(ls): r5 += [t] * sz
    B = []
    for j in range(20):
        x = rng.randrange(n)
        if n % 5 == 0: x = crt([r5[j], x % (n // 5)], [5, n // 5])
        B.append(x)
    # pairs of equal elements, to have signings at all
    if rng.random() < 0.7:
        for j in range(0, 20, 2):
            if rng.random() < 0.7:
                B[j + 1] = crt([B[j + 1] % 5, B[j] % (n // 5)], [5, n // 5]) if n % 5 == 0 else B[j]
    return n, B, "rand"

nms = 0
while time.time() - t0 < secs:
    n, A, kind = build()
    nms += 1
    cnt("multisets"); cnt("multisets by builder: " + kind.split(" ")[0]); cnt("multisets on Z_%d" % n)
    m = 20
    bad = bad_all(A, n)
    sig = sums(m)
    F0 = sig == 0
    ds = [d for d in bad if d > 1]
    tl = {d: toplive(A, d) for d in ds}
    Np = np.zeros(1 << m, dtype=bool); E = np.zeros(1 << m, dtype=bool)
    for d in ds:
        Np |= bad[d]
        if d % 5: E |= bad[d]
    Np &= ~F0; E &= ~F0
    info = (n, A)
    chk("R16b E20: |E| <= 128", int(E.sum()) <= 128, info)
    chk("T20 N20: |N'| <= 2178", int(Np.sum()) <= 2178, info)
    big("|E(A)|", int(E.sum())); big("|N'(A)|", int(Np.sum()))
    # Fact K20: the form and the sum, for every e' > 1 prime to 15 with its top levels live
    p15 = [d for d in ds if d % 5 and tl[d]]
    for d in p15:
        idx = np.nonzero(bad[d] & ~F0)[0]
        if len(idx) == 0: continue
        f = factor(d); q = max(f)
        s = np.abs(sig[idx])
        chk("K20: q is 7, 11 or 13", q in (7, 11, 13), info + (d,))
        if q == 7:
            chk("K20 q=7: a power of 7, sum +-14", len(f) == 1 and bool(np.all(s == 14)), info + (d,))
            cnt("multisets with a signing of kind 7")
        elif q == 11:
            chk("K20 q=11: 11^c 7^m, m >= 1, sum +-4 or +-18", set(f) == {7, 11} and bool(np.all((s == 4) | (s == 18))), info + (d,))
            if np.any(s == 4): cnt("multisets with kind 11, sum +-4")
            if np.any(s == 18): cnt("multisets with kind 11, sum +-18")
        elif q == 13:
            chk("K20 q=13: 13^c 7^a, a >= 1, sum +-6 or +-20", set(f) == {7, 13} and bool(np.all((s == 6) | (s == 20))), info + (d,))
            if np.any(s == 6): cnt("multisets with kind 13, sum +-6")
            if np.any(s == 20): cnt("multisets with kind 13, sum +-20")
    # the chain: no signing outside F_0 bad at two such divisors, neither dividing the other
    for a in range(len(p15)):
        for b in range(a + 1, len(p15)):
            d1, d2 = p15[a], p15[b]
            if d1 % d2 == 0 or d2 % d1 == 0: continue
            chk("K20 chain", not bool(np.any(bad[d1] & bad[d2] & ~F0)), info + (d1, d2))
    # minimal members of D(eta)
    nmin = np.zeros(1 << m, dtype=np.int8); nmin15 = np.zeros(1 << m, dtype=np.int8)
    minmult5live = np.zeros(1 << m, dtype=bool)
    ismin = {}
    for d in ds:
        mn = bad[d].copy()
        for d2 in ds:
            if d2 != d and d % d2 == 0: mn &= ~bad[d2]
        mn &= Np
        ismin[d] = mn
        nmin += mn
        if d % 5: nmin15 += mn
        if d % 5 == 0 and tl[d]: minmult5live |= mn
        if mn.any(): chk("a minimal member has its top levels live", tl[d], info + (d,))
    chk("K20: at most one member of M(eta) prime to 15", int(nmin15.max()) <= 1, info)
    Exc = Np & (nmin >= 2)
    nexc = int(Exc.sum())
    big("|Exc(A)|", nexc)
    if nexc:
        cnt("multisets with Exc not empty")
        chk("K20 consequence: Exc is bad at a multiple of 5 with its top levels live", bool(np.all(minmult5live[Exc])), info)
    if n % 5:
        chk("K20 consequence: no 5 in the modulus: Exc empty, N' = E", nexc == 0 and bool(np.all(Np == E)), info)
    # the structure of 5 (level 1 only in these moduli)
    if n % 5 == 0:
        sizes = [sum(1 for b in A if b % 5 == t) for t in range(5)]
        us = tuple(sorted(sizes, reverse=True))
        Pure = bad[5]
        key = "|Exc| by the sizes at 5: %s" % (us,)
        big(key, nexc)
        if all(x % 2 == 0 and 0 < x <= 8 for x in sizes):
            cnt("multisets that are one full group %s at 5" % (us,))
            chk("(F.3) N' = (Pure minus F_0) u E", bool(np.all(Np == ((Pure & ~F0) | E))), info)
            chk("(F.3) number of Pure minus F_0", int((Pure & ~F0).sum()) == pure(us), info)
            chk("(F.3) Exc inside Pure and E", bool(np.all((Pure & E)[Exc])), info)
            pe = int((Pure & E & ~F0).sum())
            if min(sizes) == 2:
                chk("(F.3)/Remark U: Pure and E empty, Exc empty, with a class of two", pe == 0 and nexc == 0, info)
            else:
                chk("(F.3)/Remark U: under (4,4,4,4,4) Pure and E within twenty equal signs", bool(np.all(np.abs(sig[Pure & E & ~F0]) == 20)), info)
                chk("Remark U: |Exc| <= 2 under (4,4,4,4,4)", nexc <= 2, info)
                big("|Exc| under (4,4,4,4,4)", nexc)
                if nexc:
                    # bad at 5 and at 13^c 7^a and at no common divisor
                    for idx in np.nonzero(Exc)[0]:
                        mins = sorted(d for d in ds if ismin[d][idx])
                        chk("Remark U: M = {5^i, 13^c 7^a}", len(mins) == 2 and mins[0] == 5 and set(factor(mins[1])) == {7, 13}, info + (mins,))

print("SUMMARY seed", seed, "seconds", int(time.time() - t0), "multisets", nms, "failures", fails)
for k in sorted(stat): print("STAT", k, stat[k])
for k in sorted(mx): print("MAX", k, mx[k])
