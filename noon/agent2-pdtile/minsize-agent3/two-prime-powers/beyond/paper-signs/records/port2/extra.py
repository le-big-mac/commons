# Check of the three items of the added remark (exact arithmetic).
#  (1) for even m >= 8:  |Bad_n|/2^m <= c_m + W_{(m-2)/2} - 1/16  (values for m = 8..18; m >= 20 by c_20 + W - 1/16)
#  (2) hence shares >= 17/128, 27/256, 87/1024 (m = 8, 10, 12) and >= 75/2048 (every even m >= 14)
#  (3) 1 + V < 5.39
# and a test of (1) by all signings: exhaustive on Z_3 and Z_9 (small m), drawn multisets on other odd n.
import sys, random, itertools
sys.path.insert(0, '/home/agent3/paper2/port2')
from fractions import Fraction as Fr
from math import comb
import brute as B

def primes_upto(n):
    s = [True]*(n+1); s[0:2] = [False, False]
    for i in range(2, int(n**0.5)+1):
        if s[i]:
            for j in range(i*i, n+1, i): s[j] = False
    return [i for i in range(n+1) if s[i]]
P = [p for p in primes_upto(20000) if p != 2]
def a(u):
    r = 1
    for p in P:
        if p > 2*u+1: break
        r *= 1 + (2*u)//(p-1)
    return r
Wc = {0: Fr(0)}
def W(U):
    if U not in Wc:
        Wc[U] = W(U-1) + Fr(a(U)-a(U-1), 4**U)
    return Wc[U]
def V(U): return sum((a(u)-a(u-1))*Fr(2*u+5, 2*4**u) for u in range(1, U+1))
c = lambda m: Fr(comb(m, m//2), 2**m)
beta = lambda m: c(m) + W((m-2)//2) - Fr(1, 16)

print("(1) beta_m = c_m + W_{(m-2)/2} - 1/16 and the share 1 - beta_m")
for m in range(8, 20, 2):
    print("   m", m, " c_m", c(m), " W", W((m-2)//2), " beta", beta(m), " share >=", 1-beta(m), float(1-beta(m)))
assert [beta(m) for m in (8, 10, 12)] == [Fr(111, 128), Fr(229, 256), Fr(937, 1024)]
assert [1-beta(m) for m in (8, 10, 12)] == [Fr(17, 128), Fr(27, 256), Fr(87, 1024)]
assert [beta(m) for m in (14, 16, 18)] == [Fr(1973, 2048), Fr(31235, 32768), Fr(62451, 65536)]
assert 1-beta(14) == Fr(75, 2048) and 1-beta(16) > Fr(75, 2048) and 1-beta(18) > Fr(75, 2048)
assert W(7) == Fr(839, 1024) and W(8) == Fr(6799, 8192)
Wupper = W(40) + Fr(5, 2)*Fr(5, 7)**40
assert Wupper < Fr(84448, 10**5)
assert c(20) == Fr(46189, 262144) and c(20) < Fr(1762, 10**4)
bound20 = c(20) + Fr(84448, 10**5) - Fr(1, 16)
print("   c_20 + 0.84448 - 1/16 =", float(bound20), " < 0.9582:", bound20 < Fr(9582, 10**4), "  1 - 0.9582 > 75/2048:", 1-Fr(9582, 10**4) > Fr(75, 2048))
assert bound20 < Fr(9582, 10**4) and 1-Fr(9582, 10**4) > Fr(75, 2048)
worst = max((beta(m), m) for m in range(14, 3002, 2))
print("   largest beta_m for even 14 <= m <= 3000:", worst[0], "at m =", worst[1])
assert worst == (Fr(1973, 2048), 14)
assert all(beta(m) <= bound20 for m in range(20, 3002, 2))
print("(3) 1 + V < 5.39:", 1 + V(40) + 115*Fr(5, 7)**40 < Fr(539, 100), float(1 + V(40) + 115*Fr(5, 7)**40), " 5.39^2 =", float(Fr(539, 100)**2))
assert 1 + V(40) + 115*Fr(5, 7)**40 < Fr(539, 100)
assert V(40) + 115*Fr(5, 7)**40 < Fr(438985, 10**5)

# ---- all signings, meet in the middle -------------------------------------------------------------
def bad_sets_mm(E, n):
    m = len(E); h = m//2; out = {}
    for d in B.divisors(n):
        R = [B.xpow_mod(e, d) for e in E]; deg = len(R[0])
        def half(idx):
            tab = {}
            for signs in range(1 << len(idx)):
                v = [0]*deg
                for b, k in enumerate(idx):
                    s = -1 if (signs >> b) & 1 else 1
                    Rk = R[k]
                    for j in range(deg): v[j] += s*Rk[j]
                tab.setdefault(tuple(v), []).append(signs)
            return tab
        TA = half(list(range(h))); TB = half(list(range(h, m)))
        bad = set()
        for v, lb in TB.items():
            la = TA.get(tuple(-x for x in v))
            if la:
                for sb in lb:
                    for sa in la: bad.add(sa | (sb << h))
        out[d] = bad
    return out

def check(E, n, st):
    m = len(E)
    BS = bad_sets_mm(E, n)
    live, rank = B.levels(E, n)
    Dst = [d for d in B.divisors(n) if d > 1 and all(live[(p, v)] for p, v in B.factor(d).items())]
    flat = {}
    for d in Dst:
        f = 1
        for p, v in B.factor(d).items(): f *= p**rank[(p, v)]
        flat[d] = f
    allbad = set().union(*BS.values())
    assert len(BS[1]) == comb(m, m//2)
    for d in Dst:
        M = B.mu(flat[d])
        assert M <= m-2 and len(BS[d])*2**M <= 2**m
        if flat[d] == 3:
            assert len(BS[d])*16 <= 3*2**m; st['three'] += 1
            st['max3'] = max(st['max3'], Fr(len(BS[d]), 2**m))
    assert len(allbad) <= len(BS[1]) + sum(len(BS[d]) for d in Dst)
    share_bad = Fr(len(allbad), 2**m)
    assert share_bad <= beta(m), ("FAIL", E, n, share_bad, beta(m))
    st['n'] += 1; st['by_m'][m] = st['by_m'].get(m, 0)+1
    st['maxbad'][m] = max(st['maxbad'].get(m, Fr(0)), share_bad)

if __name__ == '__main__':
    st = {'n': 0, 'three': 0, 'by_m': {}, 'maxbad': {}, 'max3': Fr(0)}
    # self-test of the meet-in-the-middle count against the Gray-code count of brute.py
    rng = random.Random(7)
    for _ in range(40):
        n = rng.choice([9, 15, 27, 45]); m = rng.randrange(2, 11)
        E = B.gen(n, m, rng)
        assert {d: s for d, s in bad_sets_mm(E, n).items()} == B.bad_sets(E, n)
    print("self-test of the count: ok")
    # exhaustive: every multiset on Z_3 with m = 8, ..., 16; every multiset containing 0 on Z_9 with m = 8, 10
    for m in range(8, 18, 2):
        for x in range(m+1):
            for y in range(m+1-x):
                check([0]*x + [1]*y + [2]*(m-x-y), 3, st)
    ex3 = st['n']
    for m in (8, 10):
        for rest in itertools.combinations_with_replacement(range(9), m-1):
            check([0] + list(rest), 9, st)
    ex9 = st['n'] - ex3
    # drawn multisets
    rng = random.Random(20261128)
    for n, ms, reps in [(9, (12, 14, 16), 60), (15, (8, 10, 12, 14), 60), (27, (8, 10, 12, 14), 60), (45, (8, 10, 12, 14), 40),
                        (63, (8, 10, 12), 30), (105, (8, 10, 12), 30), (225, (8, 10), 20), (315, (8, 10), 20)]:
        for m in ms:
            for _ in range(reps):
                check(B.gen(n, m, rng), n, st)
    print("cases: Z_3 exhaustive", ex3, " Z_9 exhaustive (containing 0)", ex9, " drawn", st['n']-ex3-ex9, " total", st['n'])
    print("cases with a divisor of flat pattern 3:", st['three'], " largest share bad at it:", st['max3'], float(st['max3']))
    for m in sorted(st['by_m']):
        print("   m", m, "cases", st['by_m'][m], " largest bad share", float(st['maxbad'][m]), " bound beta_m", float(beta(m)))
    print("no assertion failed")
