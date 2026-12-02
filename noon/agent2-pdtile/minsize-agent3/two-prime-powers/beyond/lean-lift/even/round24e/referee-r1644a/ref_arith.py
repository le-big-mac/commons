# Referee's arithmetic for R1644, part a: written from the text's definitions (Statements 1, 4, 5, 6, 11).
from math import comb
from itertools import product

def C(n, k2):
    # binomial with top k2/2 where k2 = n + sum ; zero unless integer in range
    if k2 % 2: return 0
    k = k2 // 2
    if k < 0 or k > n: return 0
    return comb(n, k)

def Zc(r): return comb(r, r // 2) if r % 2 == 0 else 0

# |E|
E = sum(C(16, 16 + u) * C(4, 4 + u) ** 2 for u in range(-16, 17) if u != 0)
print('|E| =', E, ' C(24,12) =', comb(24, 12), ' 2^24 =', 2 ** 24)
assert E == 382096

LISTS = [(6,6,4,4,4),(8,4,4,4,4),(10,4,4,4,2),(6,6,6,4,2),(8,6,4,4,2),(12,4,4,2,2),(10,6,4,2,2),(14,4,2,2,2),(8,6,6,2,2),(8,8,4,2,2),(12,6,2,2,2),(16,2,2,2,2),(10,8,2,2,2)]
# all partitions of 24 into five positive even parts
allp = set()
for p in product(range(2, 17, 2), repeat=5):
    if sum(p) == 24: allp.add(tuple(sorted(p, reverse=True)))
assert allp == set(LISTS), (len(allp), len(LISTS))
print('heavy lists of twenty-four:', len(allp))
allp20 = set()
for p in product(range(2, 13, 2), repeat=5):
    if sum(p) == 20: allp20.add(tuple(sorted(p, reverse=True)))
print('heavy lists of twenty:', sorted(allp20, reverse=True))
H20 = {(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2)}
assert allp20 == H20 | {(10,4,2,2,2), (12,2,2,2,2)}
# Pure_i numbers of the seven lists
for a in sorted(allp20, reverse=True):
    pn = 0
    for u in range(-12, 13):
        if u == 0: continue
        p = 1
        for at in a: p *= C(at, at + u)
        pn += p
    print('   Pure_i outside F_0 for', a, ':', pn)

def vecs4():
    return [v for v in product(range(5), repeat=5) if sum(v) == 4]
V4 = vecs4()

def nt(c, yt, zt, u):
    tot = 0
    for tau in range(-4, 5):
        tot += C(c, c + u + tau) * C(yt, yt + tau) * C(zt, zt + tau)
    return tot
def n0(c, yt, zt, u):
    return C(c, c + u) * Zc(yt) * Zc(zt)

def F(s, y, z):
    tot = 0
    for u in range(-16, 17):
        if u == 0: continue
        p = 1; p0 = 1
        for t in range(5):
            c = s[t] - y[t] - z[t]
            p *= nt(c, y[t], z[t], u)
            p0 *= n0(c, y[t], z[t], u)
        tot += p - p0
    return tot

# brute force check of n_t and n0 for small classes
import itertools
def brute_nt(c, yt, zt, u):
    cnt = cnt0 = 0
    for sg in itertools.product((1, -1), repeat=c + yt + zt):
        sc = sum(sg[:c]); sy = sum(sg[c:c + yt]); sz = sum(sg[c + yt:])
        if sc - sy == u and sy == sz:
            cnt += 1
            if sy == 0: cnt0 += 1
    return cnt, cnt0
nchk = 0
for c in range(0, 7):
    for yt in range(0, 5):
        for zt in range(0, 5):
            if c + yt + zt > 11: continue
            for u in range(-8, 9):
                b = brute_nt(c, yt, zt, u)
                assert b == (nt(c, yt, zt, u), n0(c, yt, zt, u)), (c, yt, zt, u)
                nchk += 1
print('factors n_t, n0_t checked by brute force:', nchk)

def even_proper(s, z):
    return all(z[t] % 2 == 0 and z[t] < s[t] for t in range(5))

# K_1, K_2
def K1(a):
    # signings of five classes of sizes a with class sums divisible by 5, total not 0
    opts = []
    for at in a:
        o = {}
        for k in range(at + 1):
            sgm = 2 * k - at
            if sgm % 5 == 0: o[sgm] = comb(at, k)
        opts.append(o)
    tot = 0
    for combo in product(*[list(o.items()) for o in opts]):
        ssum = sum(x[0] for x in combo)
        if ssum != 0:
            p = 1
            for x in combo: p *= x[1]
            tot += p
    return tot
def div5(r):
    return sum(comb(r, k) for k in range(r + 1) if (2 * k - r) % 5 == 0 and 2 * k != r)
NPR = {5: 2, 7: 8, 9: 26, 10: 2, 12: 8, 14: 34, 16: 136}
def p_of(r):
    if r <= 4 or r in (6, 8): return 0
    if r in NPR: return min(NPR[r], div5(r))
    return div5(r)   # 11, 13, 15
print('p(r), r = 0..16:', [p_of(r) for r in range(17)])
print('div5(r), r = 0..16:', [div5(r) for r in range(17)])
TEXTP = {0:0,1:0,2:0,3:0,4:0,6:0,8:0,5:2,10:2,7:8,12:8,9:26,14:34,16:136}
for r, v in TEXTP.items(): assert p_of(r) == v, r
def K2(a):
    p = 1; q = 1
    for at in a:
        p *= Zc(at) + p_of(at); q *= Zc(at)
    return p - q
def K(a): return min(K1(a), K2(a))
def nb(a):
    sa = tuple(sorted(a, reverse=True))
    if sa in ((16,1,1,1,1), (11,6,1,1,1)): return 1052
    return min(1906, K(a) + 882)

TEXT_F = {(6,6,4,4,4):4096,(8,4,4,4,4):8194,(10,4,4,4,2):4224,(6,6,6,4,2):3840,(8,6,4,4,2):7680,(12,4,4,2,2):3712,(10,6,4,2,2):3960,(14,4,2,2,2):3456,(8,6,6,2,2):7200,(8,8,4,2,2):7168,(12,6,2,2,2):3480,(16,2,2,2,2):3264,(10,8,2,2,2):6720}
MAP_F = dict(TEXT_F); MAP_F[(6,6,4,4,4)] = 2880; MAP_F[(6,6,6,4,2)] = 2700
TEXT_K = {(6,6,4,4,4):144,(8,4,4,4,4):0,(10,4,4,4,2):144,(6,6,6,4,2):240,(8,6,4,4,2):504,(12,4,4,2,2):288,(10,6,4,2,2):624,(14,4,2,2,2):408,(8,6,6,2,2):560,(8,8,4,2,2):768,(12,6,2,2,2):1320,(16,2,2,2,2):544,(10,8,2,2,2):832}
TEXT_NB = {(6,6,4,4,4):1026,(8,4,4,4,4):882,(10,4,4,4,2):1026,(6,6,6,4,2):1122,(8,6,4,4,2):1386,(12,4,4,2,2):1170,(10,6,4,2,2):1506,(14,4,2,2,2):1290,(8,6,6,2,2):1442,(8,8,4,2,2):1650,(12,6,2,2,2):1906,(16,2,2,2,2):1426,(10,8,2,2,2):1714}
TEXT_PL = {(6,6,4,4,4):4387,(8,4,4,4,4):4240,(10,4,4,4,2):3242,(6,6,6,4,2):3537,(8,6,4,4,2):3394,(12,4,4,2,2):2369,(10,6,4,2,2):2517,(14,4,2,2,2):1621,(8,6,6,2,2):2665,(8,8,4,2,2):2526,(12,6,2,2,2):1765,(16,2,2,2,2):998,(10,8,2,2,2):1774}

def alike(y, z): return tuple(y) == tuple(z)
print()
print('list | placements (all ordered (y,z) with y+z<=s) | largest F, one placement, number of placements with it | largest F with y = z | largest F with (y,z) of the map\'s two kinds | text | map')
for s in LISTS:
    best = -1; where = None; nbest = 0; npl = 0; best_alike = 0; best_map = 0
    bestK = -1; whereK = None; bestnb = -1; wherenb = None
    Fbh = -1  # largest F with both unions heavy
    for y in V4:
        for z in V4:
            if any(y[t] + z[t] > s[t] for t in range(5)): continue
            npl += 1
            f = F(s, y, z)
            if f > best: best = f; where = (y, z); nbest = 1
            elif f == best: nbest += 1
            if alike(y, z): best_alike = max(best_alike, f)
            # the map's two kinds: both inside one class; both two-and-two in the same two classes
            if alike(y, z) and (sorted(y) == [0,0,0,0,4] or sorted(y) == [0,0,0,2,2]): best_map = max(best_map, f)
            if even_proper(s, y) and even_proper(s, z): Fbh = max(Fbh, f)
    for z in V4:
        if any(z[t] > s[t] for t in range(5)): continue
        if even_proper(s, z): continue
        a = tuple(s[t] - z[t] for t in range(5))
        k = K(a)
        if k > bestK: bestK = k; whereK = z
        n_ = nb(a)
        if n_ > bestnb: bestnb = n_; wherenb = z
    flag = '' if best == TEXT_F[s] else '  DIFFERS FROM TEXT'
    flagm = '' if best_map == MAP_F[s] else '  (map kinds differ from map number!)'
    print(s, '|', npl, '|', best, where, nbest, '|', best_alike, '|', best_map, '| text', TEXT_F[s], '| map', MAP_F[s], flag, flagm, '| F largest with both unions heavy:', Fbh)
    fk = '' if bestK == TEXT_K[s] else '  K DIFFERS FROM TEXT %d' % TEXT_K[s]
    fn = '' if bestnb == TEXT_NB[s] else '  nb DIFFERS FROM TEXT %d' % TEXT_NB[s]
    print('      largest K(a) =', bestK, 'z =', whereK, fk, '; largest nb(a) =', bestnb, 'z =', wherenb, fn, '; 6*nb =', 6 * bestnb, '; text placements', TEXT_PL[s])

# the two exceptional lists of Remark R1
for a in ((16,1,1,1,1), (11,6,1,1,1)):
    print('K1, K2 for', a, ':', K1(a), K2(a), ' -> K(a)+882 =', K(a) + 882)
# which (s, z) give them
for s in LISTS:
    for z in V4:
        if any(z[t] > s[t] for t in range(5)): continue
        a = tuple(sorted((s[t] - z[t] for t in range(5)), reverse=True))
        if a in ((16,1,1,1,1), (11,6,1,1,1)): print('   ', s, z, '->', a)
# Remark M arithmetic
print('Remark M: 496808 - 2880 + 4096 =', 496808 - 2880 + 4096, '; 494756 - 2700 + 3840 =', 494756 - 2700 + 3840)
print('382096 + 36*2226 + 8194 + 768 + 30784 =', 382096 + 36*2226 + 8194 + 768 + 30784, '; minus 501954:', 382096 + 36*2226 + 8194 + 768 + 30784 - 501954)
print('382096 + 36*2208 + 8194 + 768 + 30784 =', 382096 + 36*2208 + 8194 + 768 + 30784, '; minus 501954:', 382096 + 36*2208 + 8194 + 768 + 30784 - 501954)
print('382096 + 36*2208 + 8194 + 512 + 30784 =', 382096 + 36*2208 + 8194 + 512 + 30784, '; minus 501954:', 382096 + 36*2208 + 8194 + 512 + 30784 - 501954)
print('36*2226, 36*2208, 36*2218, 6*2178:', 36*2226, 36*2208, 36*2218, 6*2178)
print('382096 + 13068 + 80136 + 17440 =', 382096 + 13068 + 80136 + 17440)
