# Referee's own list for Lemma S1266 (c): all triples of vectors (k_X, k_Y, k_Z) over five classes with
# |k_X| = 12, |k_Y| = |k_Z| = 6 and both k_X + k_Y, k_X + k_Z an order of one of the five lists.
from math import comb
from itertools import product
LIST5 = {(4,4,4,4,2): (544, 32, 512), (6,4,4,2,2): (512, 32, 480), (6,6,2,2,2): (482, 32, 450),
         (8,4,2,2,2): (480, 32, 448), (10,2,2,2,2): (484, 64, 420)}
NB = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936,
      (12,4,4,2,2): 28552, (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (16,2,2,2,2): 26984, (8,6,6,2,2): 27256,
      (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (10,8,2,2,2): 26696}
NB_OLD = dict(NB); NB_OLD.update({(12,4,4,2,2): 28584, (14,4,2,2,2): 27904, (16,2,2,2,2): 27368, (12,6,2,2,2): 27126})
NOTHEAVY = 17440
assert len(NB) == 13 and all(sum(s) == 24 for s in NB)
# the thirteen lists are all lists of five even positive sizes with sum 24
def parts(n, k, mx):
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(min(n, mx), 0, -1):
        for r in parts(n - a, k - 1, a): yield (a,) + r
assert sorted(tuple(2 * a for a in p) for p in parts(12, 5, 12)) == sorted(NB)
assert sorted(tuple(2 * a for a in p) for p in parts(9, 5, 9)) == sorted(LIST5)
for s, (nA, x, pure) in LIST5.items():
    pr = 2
    for a in s: pr *= comb(a, (a + 2) // 2)
    assert pr == pure, (s, pr)
    assert nA == pure + x, (s, nA, pure, x)   # 544 = 512 + 32, ..., 484 = 420 + 64
def comps(n, k):
    if k == 1:
        yield (n,); return
    for a in range(n + 1):
        for r in comps(n - a, k - 1): yield (a,) + r
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return comb(k, (k + s) // 2)
def FFterm(kX, kY, kZ, u, u2):
    t = 1
    for c in range(5):
        t *= sum(p(kX[c], s) * p(kY[c], s - 2 * u) * p(kZ[c], s - 2 * u2) for s in range(-12, 13))
    return t
c6 = list(comps(6, 5)); c12 = list(comps(12, 5))
ntrip = 0; orbits = set(); slists = {}
best = dict(FF=(-1,), S=(-1,), T=(-1,), Told=(-1,))
byS = {}
cross = 0
for kX in c12:
    okY = []
    for kY in c6:
        l = tuple(sorted((a + b for a, b in zip(kX, kY)), reverse=True))
        if l in LIST5: okY.append((kY, l))
    for kY, lY in okY:
        for kZ, lZ in okY:
            ntrip += 1
            orbits.add(tuple(sorted(zip(kX, kY, kZ))))
            ff = FFterm(kX, kY, kZ, 1, 1) + FFterm(kX, kY, kZ, -1, -1)
            cr = FFterm(kX, kY, kZ, 1, -1) + FFterm(kX, kY, kZ, -1, 1)
            cross = max(cross, cr)
            nY, xY, _ = LIST5[lY]; nZ, xZ, _ = LIST5[lZ]
            bS = ff + 20 * (xY + xZ) + 4 * (nY + nZ)
            s = tuple(sorted((a + b + c for a, b, c in zip(kX, kY, kZ)), reverse=True))
            heavy = s in NB
            nb = NB[s] if heavy else NOTHEAVY
            nbo = NB_OLD[s] if heavy else NOTHEAVY
            key = (kX, kY, kZ, lY, lZ, s)
            if (ff,) > best['FF'][:1]: best['FF'] = (ff, key)
            if (bS,) > best['S'][:1]: best['S'] = (bS, ff, key)
            if (bS + nb,) > best['T'][:1]: best['T'] = (bS + nb, bS, ff, nb, key)
            if (bS + nbo,) > best['Told'][:1]: best['Told'] = (bS + nbo, bS, ff, nbo, key)
            d = byS.setdefault(s, dict(n=0, ff=0, bS=0, tot=0, at=None))
            d['n'] += 1; d['ff'] = max(d['ff'], ff); d['bS'] = max(d['bS'], bS)
            if bS + nb > d['tot']: d['tot'] = bS + nb; d['at'] = (kX, kY, kZ, ff, bS)
print("triples (k_X, k_Y, k_Z), ordered vectors, both unions an order of one of the five lists:", ntrip)
print("the same up to the order of the five classes:", len(orbits))
print("lists s that occur:", len(byS), " of them heavy (five even sizes):", sum(1 for s in byS if s in NB))
print("largest cross term (u != u'):", cross)
print("largest FF:", best['FF'])
print("largest bound for |S'| alone:", best['S'])
print("largest bound for |S'| + NB(s):", best['T'])
print("the same with N24's four numbers without Propositions T24, P24:", best['Told'])
print("largest total among lists that are not heavy:", max(d['tot'] for s, d in byS.items() if s not in NB))
print("heavy lists: s, triples, largest FF, largest bound for S', largest total, where (k_X,k_Y,k_Z,FF,bound S')")
for s in sorted(NB, key=lambda s: -byS[s]['tot'] if s in byS else 0):
    if s in byS:
        d = byS[s]; print("  ", s, d['n'], d['ff'], d['bS'], d['tot'], d['at'])
    else: print("  ", s, "does not occur")
# what the two tight lists need
for s in ((6,6,4,4,4), (8,4,4,4,4)):
    print(s, "room for S' beside NB(s):", 501954 - 392480 - 64096 - NB[s], " largest bound of (c):", byS[s]['bS'])
