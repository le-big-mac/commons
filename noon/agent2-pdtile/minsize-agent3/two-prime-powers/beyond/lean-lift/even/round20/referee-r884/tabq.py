# referee's tables: Lemma Q (the 742 triples: the description (2) counted by class sums; S' counted exactly on Z_15),
# Lemma G884 (F_X, F_Y exactly), the arithmetic of Theorem R884 and Remark V.
import sys, time
from itertools import product, combinations_with_replacement
from math import comb
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r884')
from reflib import *
t0 = time.time()
# --- arithmetic
E = 2 * comb(8, 5)**2 * comb(4, 3) + 2 * comb(8, 6)**2 * comb(4, 4)
Z20 = comb(20, 10); goal = 219190 - Z20
print('E', E, 'sum 0', Z20, 'to reach', goal)
rows = {'R884 (ii)': E + 6*752 + 800 + 2076, 'R884 (i)': E + 6*752 + 72 + 2178, 'V1': E + 6*752 + 976 + 2076, 'V2': E + 6*752 + 976 + 2178,
        'V2 with 800': E + 6*752 + 800 + 2178, 'V3 outside': E + 6*752 + 1120 + 2076, 'V4 outside': E + 6*816 + 800 + 2076, 'V4 under': E + 6*816 + 72 + 2178,
        'T20 row': E + 6*816 + 1120 + 2178, 't20b under H': E + 6*752 + 1056 + 2178,
        'P88+ alone': E + 6*752 + 1120 + 2178, 'Q alone, outside': E + 6*816 + 1120 + 2076, 'G884(ii) alone, under': E + 6*816 + 800 + 2178,
        'V4 without N16prime': E + 6*816 + 976 + 2076, 'with t20a R1 (2048 outside)': E + 6*752 + 800 + 2048}
for k, v in rows.items(): print('  %-28s %6d  all %7d  room %5d' % (k, v, v + Z20, goal - v))
# --- Lemma G884: F_X, F_Y
def sums(k): return range(-k, k + 1, 2)
def cnt(k, s): return comb(k, (k + s) // 2) if (k + s) % 2 == 0 and abs(s) <= k else 0
def Fmax(kfix, kfree):
    # max over sum vectors of the fixed class of the number of signings of the free class with five equal differences +-2
    best = 0; twice = 0
    for s in product(*[sums(k) for k in kfix]):
        tot = 0; pos = 0
        for u in (1, -1):
            p = 1
            for t in range(5): p *= cnt(kfree[t], s[t] - 2 * u)
            tot += p; pos += p > 0
        best = max(best, tot); twice += pos == 2
    return best, twice
allF = 0
for pi in [(4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2)]:
    best = (-1,)
    for kY in product(*[range(p + 1) for p in pi]):
        if sum(kY) != 8: continue
        kX = tuple(p - y for p, y in zip(pi, kY))
        FX, tw1 = Fmax(kX, kY); FY, tw2 = Fmax(kY, kX)
        assert tw1 == 0 and tw2 == 0   # the sign u' is determined by the fixed part
        if FX + FY > best[0]: best = (FX + FY, FX, FY, kX, kY)
    allF = max(allF, best[0])
    print('G884', pi, 'largest F_X + F_Y', best, 'so |S\'| <=', 96 + 8 * best[0])
assert allF <= 80
print('G884: largest F_X + F_Y over the three structures', allF)
# --- Lemma Q: triples of vectors
cols = [(a, b, 4 - a - b) for a in range(5) for b in range(5 - a)]
triples = []
for cs in combinations_with_replacement(cols, 5):
    if sum(c[0] for c in cs) == 8 and sum(c[1] for c in cs) == 8: triples.append(cs)
print('triples of vectors up to the order of the classes:', len(triples))
def is_perm(v, w): return sorted(v) == sorted(w)
def describe(cs):
    """number of signings satisfying (2) with at least two differences nonzero, by kind [all, X odd, Y odd, Z odd, three differ]"""
    kX = [c[0] for c in cs]; kY = [c[1] for c in cs]; kZ = [c[2] for c in cs]
    res = [0, 0, 0, 0, 0]
    per = []
    for t in range(5):
        per.append([(sx, sy, sz, cnt(kX[t], sx) * cnt(kY[t], sy) * cnt(kZ[t], sz)) for sx in sums(kX[t]) for sy in sums(kY[t]) for sz in sums(kZ[t])])
    okA = is_perm(kY, (0,2,2,2,2)); okB = is_perm(kX, (0,2,2,2,2)); okG1 = is_perm(kZ, (0,0,0,2,2)); okG2 = is_perm(kZ, (1,1,1,1,0))
    if not (okA or okB or okG1 or okG2): return res
    for combo in product(*per):
        w = 1
        for c in combo: w *= c[3]
        SX = sum(c[0] for c in combo); SY = sum(c[1] for c in combo); SZ = sum(c[2] for c in combo)
        dxz = SX != SZ; dyz = SY != SZ; dxy = SX != SY
        if dxz + dyz + dxy < 2: continue
        if dxz and not (okA and any(all(c[0] - c[2] == 2 * u for c in combo) for u in (1, -1))): continue
        if dyz and not (okB and any(all(c[1] - c[2] == 2 * u for c in combo) for u in (1, -1))): continue
        if dxy:
            g1 = okG1 and any(all(c[0] - c[1] == 2 * u for c in combo) for u in (1, -1))
            g2 = False
            if okG2:
                t0_ = kZ.index(0)
                for ww in (1, -1):
                    if all((combo[t][0] == ww * kX[t] and combo[t][1] == -ww * kY[t]) if t == t0_ else (combo[t][0] == -ww * kX[t] and combo[t][1] == ww * kY[t]) for t in range(5)): g2 = True
            if not (g1 or g2): continue
        res[0] += w
        if dxz and dyz and dxy: res[4] += w
        elif not dyz: res[1] += w      # sigma(Y) = sigma(Z) != sigma(X)
        elif not dxz: res[2] += w
        else: res[3] += w
    return res
def multiset15(cs):
    B = []
    for t, c in enumerate(cs):
        for cl in range(3):
            x = [z for z in range(15) if z % 3 == cl and z % 5 == t][0]
            B += [x] * c[cl]
    return sorted(B)
mx = [0] * 5; neq = 0; nonempty = []; hist = {}; results = {}
for cs in triples:
    d = describe(cs)
    kX = [c[0] for c in cs]; kY = [c[1] for c in cs]; kZ = [c[2] for c in cs]
    B = multiset15(cs)
    r = pieces(B, 15, want=True)
    assert r['split'] == (8, 8, 4) and r['E'] == E and r['cover'] == 0
    st = r['_sets']; bycls = {B[c[0]] % 3: s_ for c, s_ in zip(st['cls'], st['sums'])}
    sX_, sY_, sZ_ = bycls[0], bycls[1], bycls[2]; Sp = st['S']
    ex = [int(Sp.sum()), int((Sp & (sY_ == sZ_)).sum()), int((Sp & (sX_ == sZ_)).sum()), int((Sp & (sX_ == sY_)).sum()),
          int((Sp & (sX_ != sY_) & (sY_ != sZ_) & (sX_ != sZ_)).sum())]
    results[cs] = ex
    if ex != d: neq += 1; print('DIFFERENT', cs, 'exact', ex, 'description', d)
    for i in range(5): mx[i] = max(mx[i], ex[i])
    hist[ex[0]] = hist.get(ex[0], 0) + 1
    # the clauses of (3)
    assert ex[0] <= 72 and ex[1] <= 32 and ex[2] <= 32 and ex[3] <= 8 and ex[4] == 0
    if ex[1]: assert is_perm(kY, (0,2,2,2,2)) and is_perm(kZ, (0,0,0,2,2))
    if ex[2]: assert is_perm(kX, (0,2,2,2,2)) and is_perm(kZ, (0,0,0,2,2))
    if ex[3]: assert is_perm(kX, (0,2,2,2,2)) and is_perm(kY, (0,2,2,2,2))
    if ex[0] > 32: assert is_perm(kX, (0,2,2,2,2)) and is_perm(kY, (0,2,2,2,2)) and kX.index(0) != kY.index(0)
    assert r['S'] + r['Np'] <= 2250 and r['SuN'] <= 2250
    if ex[0]: nonempty.append((cs, ex, r['Np']))
print('Lemma Q on Z_15: triples', len(triples), 'with exact S\' different from the description:', neq, '; largest by kind [all, X odd, Y odd, Z odd, three differ]', mx)
print('values of |S\'| with numbers of triples', sorted(hist.items()))
for x in nonempty: print('  ', x)
print('seconds', round(time.time() - t0))

# the author's enumeration: k_Z in decreasing order, k_X any vector below 4 - k_Z with sum 8
def vecs(total, caps):
    if not caps:
        if total == 0: yield ()
        return
    for a in range(min(total, caps[0]) + 1):
        for rest in vecs(total - a, caps[1:]): yield (a,) + rest
n742 = 0; h2 = {}
for kZ in [(4,0,0,0,0), (3,1,0,0,0), (2,2,0,0,0), (2,1,1,0,0), (1,1,1,1,0)]:
    for kX in vecs(8, tuple(4 - z for z in kZ)):
        kY = tuple(4 - z - x for z, x in zip(kZ, kX))
        cs = tuple(sorted(zip(kX, kY, kZ)))
        ex = results[cs]; n742 += 1; h2[ex[0]] = h2.get(ex[0], 0) + 1
print('the author\'s list (k_Z in decreasing order, every k_X):', n742, 'triples; values of |S\'| with numbers of triples', sorted(h2.items()))
print('seconds', round(time.time() - t0))
