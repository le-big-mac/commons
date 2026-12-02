# Referee's own table for Theorem R1644, written from the text's Statements 4-9 (not from lists1644.py).
import itertools, sys
from functools import lru_cache
from math import comb
from collections import defaultdict
def C(n,k2):
    # k2 = 2k as numerator: C(n, k2/2), zero unless k2 even and 0<=k<=n
    if k2 % 2: return 0
    k = k2//2
    if k < 0 or k > n: return 0
    return comb(n,k)
def Zr(r): return comb(r, r//2) if r % 2 == 0 else 0
LISTS = [((6,6,4,4,4),30928),((8,4,4,4,4),30784),((10,4,4,4,2),29800),((6,6,6,4,2),29056),((8,6,4,4,2),28936),
         ((12,4,4,2,2),28552),((10,6,4,2,2),28216),((14,4,2,2,2),27616),((8,6,6,2,2),27256),((8,8,4,2,2),27144),
         ((12,6,2,2,2),27096),((16,2,2,2,2),26984),((10,8,2,2,2),26696)]
H20 = {(4,4,4,4,4),(6,4,4,4,2),(6,6,4,2,2),(8,4,4,2,2),(8,6,2,2,2)}
def srt(a): return tuple(sorted(a, reverse=True))
def tt(a):
    a = srt(a)
    if a == (10,4,2,2,2): return 96
    if a == (12,2,2,2,2): return 130
    assert a in H20, a
    return 0
comps = [c for c in itertools.product(range(5), repeat=5) if sum(c) == 4]
assert len(comps) == 70
@lru_cache(maxsize=None)
def nfac(c, yt, zt, u):
    n = 0
    for tau in range(-4,5):
        n += C(c, c+u+tau)*C(yt, yt+tau)*C(zt, zt+tau)
    return n, C(c, c+u)*Zr(yt)*Zr(zt)
@lru_cache(maxsize=None)
def Fval(s,y,z):
    tot = 0
    for u in range(-16,17):
        if u == 0: continue
        p1 = 1; p0 = 1
        for t in range(5):
            c = s[t]-y[t]-z[t]
            n, n0 = nfac(c, y[t], z[t], u)
            p1 *= n
            p0 *= n0
        tot += p1 - p0
    return tot
def sumdist(r):
    # number of signings of r elements by sum, only sums divisible by 5
    return {r-2*k: comb(r,k) for k in range(r+1) if (r-2*k) % 5 == 0}
@lru_cache(maxsize=None)
def K1(a):
    d = {0:1}
    for r in a:
        sd = sumdist(r); nd = defaultdict(int)
        for s0,c0 in d.items():
            for s1,c1 in sd.items(): nd[s0+s1] += c0*c1
        d = nd
    return sum(v for k,v in d.items() if k != 0)
def pp(r):
    def div5(r): return sum(comb(r,k) for k in range(r+1) if (r-2*k) % 5 == 0 and r-2*k != 0)
    base = {5:2,10:2,7:8,12:8,9:26,14:34,16:136}
    if r <= 4 or r in (6,8): return 0
    if r in base: return min(base[r], div5(r))
    assert r in (11,13,15), r
    return div5(r)
def K2(a):
    p = 1; q = 1
    for r in a:
        p *= Zr(r)+pp(r); q *= Zr(r)
    return p-q
@lru_cache(maxsize=None)
def nb(a):
    if srt(a) in ((16,1,1,1,1),(11,6,1,1,1)): return 1052
    return min(1906, min(K1(a),K2(a))+882)
def evp(z,s): return all(z[t] % 2 == 0 and z[t] < s[t] for t in range(5))
def IIIcol(c, always_big=False):
    if always_big: return 36*2226
    if 0 in c and sum(1 for x in c if x > 4) <= 2 and all(x <= 6 for x in c): return 36*2208
    return 36*2226
E = 382096
def run(e_h20=512, always_big=False, verbose=True):
    overall = []
    for s,n24 in LISTS:
        npl = 0; bestF = (-1,None); bestH = (-1,None); bestN = (-1,None); bestS = (-1,None); bestS_other = (-1,None)
        kinds = defaultdict(int); ex = {}
        maxK = (-1,None); maxnb = (-1,None)
        for y in comps:
            for z in comps:
                c = tuple(s[t]-y[t]-z[t] for t in range(5))
                if min(c) < 0: continue
                npl += 1
                a = tuple(s[t]-z[t] for t in range(5)); a2 = tuple(s[t]-y[t] for t in range(5))
                F = Fval(s,y,z)
                if F > bestF[0]: bestF = (F,(y,z))
                ey, ez = evp(y,s), evp(z,s)
                if ey and ez:
                    e = e_h20 if (srt(a) in H20 or srt(a2) in H20) else 768
                    two = 0 if (srt(a) == (4,4,4,4,4) and srt(a2) == (4,4,4,4,4)) else 2
                    bS = F + e + 6*tt(a) + 6*tt(a2) + two
                    heavy = True
                    if bS > bestH[0]: bestH = (bS,(y,z))
                else:
                    cands = []
                    if not ez:
                        cands.append(6*nb(a))
                        k = min(K1(a),K2(a))
                        if k > maxK[0]: maxK = (k, z)
                        if nb(a) > maxnb[0]: maxnb = (nb(a), z)
                    if not ey:
                        cands.append(6*nb(a2))
                    bS = min(cands); heavy = False
                    if bS > bestN[0]: bestN = (bS,(y,z))
                III = IIIcol(c, always_big)
                tot = E + III + bS + n24
                if tot > bestS[0]: bestS = (tot,(y,z),III,bS,heavy)
                main = (s == (8,4,4,4,4) and y == (4,0,0,0,0) and z == (4,0,0,0,0))
                if not main and tot > bestS_other[0]: bestS_other = (tot,(y,z),III,bS,heavy)
                if s == (8,4,4,4,4):
                    key = (F,bS,III,tot,heavy); kinds[key] += 1; ex.setdefault(key,(y,z))
        overall.append((bestS[0], s))
        if verbose:
            print(s, 'N24', n24, '| largest F', bestF, '| both heavy', bestH[0], bestH[1], '| one not heavy', bestN[0], bestN[1],
                  '| largest sum', bestS[0], '=', E, '+', bestS[2], '+', bestS[3], '+', n24, 'at', bestS[1], 'bothheavy' if bestS[4] else 'one not heavy',
                  '| below', 501954-bestS[0], '| placements', npl)
            print('    largest K(a) over z not e&p:', maxK, ' largest nb:', maxnb, ' 6nb', 6*maxnb[0])
            if s == (8,4,4,4,4):
                print('    largest sum outside the main placement:', bestS_other)
                for key in sorted(kinds, reverse=True):
                    print('    kind F=%d bound=%d III=%d sum=%d bothheavy=%s : %d placements, e.g. %s' % (key+(kinds[key], ex[key])))
    overall.sort(reverse=True)
    print('variant e_h20=%d always_big=%s : largest sums' % (e_h20, always_big), overall[:3], ' all <= 501954:', all(v <= 501954 for v,_ in overall))
print('== as the text (E7: 512; III16 (b) used)'); run()
print('== (v): 36*2226 everywhere, with E7'); run(512, True, False)
print('== with (b), without E7 (768)'); run(768, False, False)
print('== neither'); run(768, True, False)
# small checks of arithmetic
print('E check', 2*(comb(16,9)*16 + comb(16,10)*1), 'pure (8,4,4,4,4):', 2*(56*4**4+28))
print('sums:', 382096+13068+80136+17440, 382096+79488+8706+30784, 382096+79488+8194+28728, 498506+2312, 498506+512+2016, 2704156+501074, 2704156+501954)
