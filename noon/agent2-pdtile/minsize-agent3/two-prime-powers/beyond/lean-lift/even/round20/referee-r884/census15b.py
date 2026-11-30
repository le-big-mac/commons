# referee's census on Z_15: every multiset of twenty elements of Z_15 with classes (8,8,4) modulo 3, up to the order of the five
# classes modulo 5 (a triple of vectors kX, kY, kZ).  On Z_15 a signing is bad at 15 exactly if its 3x5 matrix of sums s(c,t) is
# a_c + b_t; so S' = {s_Y(t) - s_X(t) = d1, s_Z(t) - s_X(t) = d2 for all t; d1, d2 in {0, 2, -2}, not both 0; total not 0}.
# N' = five equal column sums, not 0.  Checked against the exact library on a sample.
import sys, time, random
from math import comb
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r884')
t0 = time.time(); SX, SY, SZ = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
def partitions5(z, parts=5, cap=None):
    cap = z if cap is None else cap
    if parts == 1:
        if z <= cap: yield (z,)
        return
    for a in range(min(z, cap), -1, -1):
        for rest in partitions5(z - a, parts - 1, a): yield (a,) + rest
def compositions(total, parts, cap):
    if parts == 1:
        if total <= cap: yield (total,)
        return
    for a in range(min(total, cap) + 1):
        for rest in compositions(total - a, parts - 1, cap): yield (a,) + rest
def c2(k, s):
    return comb(k, (k + s) // 2) if abs(s) <= k and (k + s) % 2 == 0 else 0
KINDS = [(d1, d2) for d1 in (0, 2, -2) for d2 in (0, 2, -2) if (d1, d2) != (0, 0)]
def sprime(cols):
    """|S'| by kind: [all, X odd (Y=Z), Y odd (X=Z), Z odd (X=Y), three differ], and |S' n N'|"""
    res = [0, 0, 0, 0, 0]; inter = 0
    for d1, d2 in KINDS:
        # dp over classes: R_X -> weight
        dp = {0: 1}
        for (kx, ky, kz) in cols:
            opts = []
            for s in range(-kx, kx + 1, 2):
                w = c2(kx, s) * c2(ky, s + d1) * c2(kz, s + d2)
                if w: opts.append((s, w))
            if not opts: dp = {}; break
            nd = {}
            for R, W in dp.items():
                for s, w in opts: nd[R + s] = nd.get(R + s, 0) + W * w
            dp = nd
        cnt = sum(W for R, W in dp.items() if 3 * R + 5 * (d1 + d2) != 0)
        if not cnt: continue
        res[0] += cnt
        # sums: X = R, Y = R + 5 d1, Z = R + 5 d2
        if d1 == d2: res[1] += cnt            # Y = Z != X
        elif d2 == 0: res[2] += cnt           # X = Z != Y
        elif d1 == 0: res[3] += cnt           # X = Y != Z
        else: res[4] += cnt
        for a in range(-20, 21):
            if 15 * a + 5 * (d1 + d2) == 0: continue
            w = 1
            for (kx, ky, kz) in cols: w *= c2(kx, a) * c2(ky, a + d1) * c2(kz, a + d2)
            inter += w
    return res, inter
def nprime(L):
    tot = 0
    for c in range(-20, 21):
        if c == 0: continue
        w = 1
        for l in L: w *= c2(l, c)
        tot += w
    return tot
orbits = set()
for kZ in partitions5(SZ):
    for kX in compositions(SX, 5, SX):
        for kY in compositions(SY, 5, SY):
            orbits.add(tuple(sorted(zip(kX, kY, kZ), key=lambda c: (-(c[0] + c[1] + c[2]), c))))
print('triples of vectors (kX, kY, kZ) up to the order of the five classes:', len(orbits), 'seconds', round(time.time() - t0), flush=True)
byL = {}; best = []
for cols in orbits:
    L = tuple(c[0] + c[1] + c[2] for c in cols)
    r, inter = sprime(cols)
    NP = nprime(L)
    u = r[0] + NP - inter
    e = byL.setdefault(L, dict(n=0, maxS=(-1, None), maxU=(-1, None), NP=NP, nonempty=0, maxAll=0))
    e['n'] += 1
    if r[0]: e['nonempty'] += 1
    if r[0] > e['maxS'][0]: e['maxS'] = (r[0], cols, r)
    if u > e['maxU'][0]: e['maxU'] = (u, cols, r, inter)
    e['maxAll'] = max(e['maxAll'], r[4])
print('seconds', round(time.time() - t0))
HEAVY = [(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), (10,4,2,2,2), (12,2,2,2,2)]
print('the seven heavy lists (all five classes of even size): list, triples, with S\' not empty, |N\'| on Z_15, largest |S\'| (by kind) and where, largest |S\' u N\'|')
for L in HEAVY:
    e = byL[L]
    print('  ', L, e['n'], e['nonempty'], e['NP'], '| S\'', e['maxS'][0], e['maxS'][2], e['maxS'][1], '| union', e['maxU'][0], e['maxU'][1], 'S\'', e['maxU'][2][0], 'common', e['maxU'][3])
allS = sorted(((e['maxS'][0], L) for L, e in byL.items()), reverse=True)
print('lists of sizes modulo 5:', len(byL), '; the largest |S\'| on Z_15 over all triples:', allS[0], '; the twelve lists with the largest |S\'|:')
for v, L in allS[:12]:
    e = byL[L]; print('  ', L, 'S\'', v, e['maxS'][2], e['maxS'][1], 'N\'', e['NP'])
print('largest number of signings of S\' with three different sums:', max(e['maxAll'] for e in byL.values()))
print('largest |S\' u N\'| over all triples:', max((e['maxU'][0], L) for L, e in byL.items()))
print('largest |S\' u N\'| over the triples whose list is not (4,4,4,4,4):', max((e['maxU'][0], L) for L, e in byL.items() if L != (4,4,4,4,4)))
# check against the exact library on a sample
from reflib import pieces
random.seed(5)
sample = random.sample(sorted(orbits), 150) + [byL[L]['maxS'][1] for L in HEAVY] + [byL[L]['maxU'][1] for L in HEAVY] + [byL[L]['maxS'][1] for v, L in allS[:12]]
bad = 0
for cols in sample:
    B = []
    for t, c in enumerate(cols):
        for cl in range(3):
            x = [z for z in range(15) if z % 3 == cl and z % 5 == t][0]; B += [x] * c[cl]
    B.sort()
    r = pieces(B, 15, want=True); st = r['_sets']
    bycls = {B[c[0]] % 3: s_ for c, s_ in zip(st['cls'], st['sums'])}
    sX, sY, sZ = bycls[0], bycls[1], bycls[2]; Sp = st['S']
    ex = [int(Sp.sum()), int((Sp & (sY == sZ)).sum()), int((Sp & (sX == sZ)).sum()), int((Sp & (sX == sY)).sum()), int((Sp & (sX != sY) & (sY != sZ) & (sX != sZ)).sum())]
    mine, inter = sprime(cols)
    L = tuple(c[0] + c[1] + c[2] for c in cols)
    if ex != mine or r['Np'] != nprime(L) or r['SuN'] != mine[0] + nprime(L) - inter: bad += 1; print('DIFFERENT', cols, ex, mine, r['Np'], nprime(L), r['SuN'])
print('checked against the exact count from the definition:', len(sample), 'triples; different:', bad, '; seconds', round(time.time() - t0))
