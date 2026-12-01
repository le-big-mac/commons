# Eighteen elements with 3-split (14,2,2) or (10,4,4): the STEPS of the proof of Lemma Z18 against exact counts:
#   (14,2,2): |Y| <= |N'(C_14 u Q)|, |Y| <= |N'(C_14 u Q')|;  (signings of Z(C) with a witness above j_1) <= 4 |Z(C_14)|;
#             |Z(C_14)| <= 580, <= 570 unless C_14 has 3-split (10,2,2)
#   (10,4,4): (signings of Z(C) with a witness above j_1) <= 36 |O*(C_10)|, |O*(C_10)| <= 38, <= 36 unless (6,2,2)
# and the referee's finer numbers (E): 8426 for (10,4,4) unless C_10 has 3-split (6,2,2); 8422 for (14,2,2) unless
# C_14 has 3-split (10,2,2), 8430 unless moreover its class of ten has 3-split (6,2,2).
# usage: t18fine.py SEED SECONDS
import sys, time, random
import numpy as np
import reflib as L
import refgen as G

seed, budget = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
NAMED = [
    (2835, [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]),
    (2835, [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]),
]

def zwit(C, n, pc):
    tab = pc['tab']; j1 = pc['j0']; m = len(C)
    es = [d for d in tab if d % 3]
    Zeq = np.zeros(1 << m, dtype=bool); Zhi = Zeq.copy()
    for e in es:
        low = np.zeros(1 << m, dtype=bool)
        for g in es:
            if e % g == 0:
                low |= tab[g]
        for d, a in tab.items():
            j = L.v3(d)
            if j >= 1 and d // 3 ** j == e:
                if j == j1:
                    Zeq |= a & ~low
                elif j > j1:
                    Zhi |= a & ~low
    return Zeq, Zhi

def nprime(A, n):
    tab = L.bad_table(A, n)
    N = np.zeros(1 << len(A), dtype=bool)
    for d, a in tab.items():
        if d % 3:
            N |= a
    return int((N & ~tab[1]).sum())

cnt = {(14, 2, 2): 0, (10, 4, 4): 0}
mx = {}
def note(k, v):
    if v > mx.get(k, -1):
        mx[k] = v
it = 0
while time.time() - t0 < budget:
    it += 1
    if it <= 2:
        n, C = NAMED[it - 1]
    elif it % 3 == 0:
        n, C = NAMED[it % 2]
        C = list(C)
        atoms = sorted(set(C))
        a = rng.choice(atoms)
        fac = L.factor(n)
        p = rng.choice([q for q in fac if q != 3])
        q = p ** fac[p]
        a2 = (a + rng.randrange(1, q) * (n // q) * pow(n // q, -1, q)) % n
        C = [a2 if x == a else x for x in C]
    else:
        depth, m = rng.choice([(4, 35), (4, 35), (5, 35), (4, 5), (4, 385), (3, 385), (4, 175)])
        split = rng.choice([(14, 2, 2), (10, 4, 4)])
        if split == (14, 2, 2):
            # the class of fourteen mostly (10,2,2) with its class of ten (6,2,2): built level by level
            gm = [[2] * 7, G.mults(2, rng, 0.2), G.mults(2, rng, 0.2)]
        else:
            gm = [[2] * 5, G.mults(4, rng, 0.2), G.mults(4, rng, 0.2)]
        C = G.build(gm, depth, m, rng, j0=1, pskip=0.15)
        n = 3 ** depth * m
    pc = L.pieces(C, n)
    cls = pc['cls']
    sp = tuple(len(c) for c in cls)
    if sp not in cnt:
        continue
    cnt[sp] += 1
    Z = pc['Z']; nZ = int(Z.sum())
    Zeq, Zhi = zwit(C, n, pc)
    s = [L.sigma(18, c) for c in cls]
    eq = (s[0] == s[1]) & (s[1] == s[2])
    big = [C[i] for i in cls[0]]
    pb = L.pieces(big, n)
    spb = tuple(len(c) for c in pb['cls'])
    if sp == (14, 2, 2):
        Y = Zeq & ~eq
        nY = int(Y.sum())
        Q = [C[i] for i in cls[1]]; Q2 = [C[i] for i in cls[2]]
        nA = nprime(big + Q, n); nA2 = nprime(big + Q2, n)
        assert nA <= 136 and nA2 <= 136
        assert nY <= nA and nY <= nA2, ("Y above N'(C_14 u Q)", n, C, nY, nA, nA2)
        z14 = int(pb['Z'].sum())
        assert z14 <= 580 and (z14 <= 570 or spb == (10, 2, 2)), ("Z14", n, big, z14)
        nhi = int(Zhi.sum())
        assert nhi <= 4 * z14, ("above 4 |Z(C_14)|", n, C, nhi, z14)
        assert nZ <= 6006 + nY + nhi
        fine = 8462
        if spb != (10, 2, 2):
            fine = 8422
        else:
            ten = [big[i] for i in pb['cls'][0]]
            pt = L.pieces(ten, n)
            if tuple(len(c) for c in pt['cls']) != (6, 2, 2):
                fine = 8430
        assert nZ <= fine, ("finer (14,2,2)", n, C, nZ, fine)
        # the referee's lead (outline only): both unions of sixteen one full group (4,4,4,2,2) at a level of 5 => 8430
        def full5(A):
            for q in (5, 25):
                if n % q:
                    break
                if len(set(x % (q // 5) for x in A)) != 1:
                    break
                d = {}
                for x in A:
                    d[x % q] = d.get(x % q, 0) + 1
                if len(d) == 5:
                    return tuple(sorted(d.values(), reverse=True))
                if len(d) > 1:
                    break
            return None
        fa, fa2 = full5(big + Q), full5(big + Q2)
        if fa == (4, 4, 4, 2, 2) and fa2 == (4, 4, 4, 2, 2):
            assert nZ <= 8430, ("lead: both (4,4,4,2,2)", n, C, nZ)
            note('(14,2,2) both unions of sixteen one full group (4,4,4,2,2): multisets', mx.get('(14,2,2) both unions of sixteen one full group (4,4,4,2,2): multisets', 0) + 1)
            note('(14,2,2) both unions of sixteen one full group (4,4,4,2,2): largest |Z|', nZ)
            note('(14,2,2) both (4,4,4,2,2): largest |Y| + (witness above j_1) - 2288', nY + nhi - 2288)
        note('(14,2,2) |Z|', nZ); note('(14,2,2) |Y|', nY); note('(14,2,2) |Z(C_14)|', z14); note('(14,2,2) N\'(C_14 u Q)', nA)
        if nY == nA and nY > 0:
            note('(14,2,2) |Y| = |N\'(C_14 u Q)| > 0, largest', nY)
        if nhi == 4 * z14 and nhi > 0:
            note('(14,2,2) witness above j_1: equal to 4 |Z(C_14)|, largest', nhi)
        note('(14,2,2) cap %d: largest |Z|' % fine, nZ)
    else:
        ost = int(((pb['II'] | pb['III']) & ~pb['F0']).sum())
        assert ost <= 38 and (ost <= 36 or spb == (6, 2, 2)), ("O10+", n, big, ost)
        nhi = int(Zhi.sum())
        assert nhi <= 36 * ost, ("above 36 |O*(C_10)|", n, C, nhi, ost)
        fine = 8498 if spb == (6, 2, 2) else 8426
        assert nZ <= fine, ("finer (10,4,4)", n, C, nZ, fine)
        note('(10,4,4) |Z|', nZ); note('(10,4,4) |O*(C_10)|', ost)
        if nhi == 36 * ost and nhi > 0:
            note('(10,4,4) witness above j_1: equal to 36 |O*(C_10)|, largest', nhi)
        note('(10,4,4) cap %d: largest |Z|' % fine, nZ)
print("done: %s multisets, seed %d; no assertion failed; seconds %.0f" % (cnt, seed, time.time() - t0))
for k in sorted(mx):
    print("  ", k, mx[k])
