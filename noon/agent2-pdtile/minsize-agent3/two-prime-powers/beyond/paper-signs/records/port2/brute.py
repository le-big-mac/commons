# Sanity test of the statements of the section "Odd moduli" on small odd n, all signings, exact integers.
# Definitions written from the plan: live levels, rank, D*(n), the pattern d-flat, mu.
import sys, random
from fractions import Fraction as Fr
from math import comb

def factor(n):
    f = {}; p = 2
    while p*p <= n:
        while n % p == 0: f[p] = f.get(p, 0)+1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0)+1
    return f
def divisors(n): return [d for d in range(1, n+1) if n % d == 0]
def polydivmod_monic(a, b):
    a = a[:]; q = [0]*(max(len(a)-len(b), 0)+1)
    for i in range(len(a)-len(b), -1, -1):
        c = a[i+len(b)-1]
        if c:
            q[i] = c
            for j, bj in enumerate(b): a[i+j] -= c*bj
    return q, a[:len(b)-1]
CYC = {}
def cyc(d):
    if d not in CYC:
        num = [-1]+[0]*(d-1)+[1]
        for k in divisors(d):
            if k < d:
                num, r = polydivmod_monic(num, cyc(k)); assert not any(r)
        CYC[d] = num
    return CYC[d]
def xpow_mod(e, d):
    phi = cyc(d); deg = len(phi)-1
    e %= d
    v = [0]*(e)+[1]
    if len(v) <= deg: return tuple(v+[0]*(deg-len(v)))
    _, r = polydivmod_monic(v, phi)
    return tuple(r)
def mu(t): return max([(p-1)*v for p, v in factor(t).items()], default=0)

def bad_sets(E, n):
    """for each d | n the set of signings (bitmask, bit k set = sign -1) bad at d"""
    m = len(E); out = {}
    for d in divisors(n):
        R = [xpow_mod(e, d) for e in E]; deg = len(R[0])
        s = [sum(R[k][j] for k in range(m)) for j in range(deg)]
        bad = set(); mask = 0
        if not any(s): bad.add(0)
        for g in range(1, 1 << m):
            k = (g & -g).bit_length()-1      # Gray code: flip sign k
            mask ^= 1 << k
            sgn = -2 if (mask >> k) & 1 else 2
            Rk = R[k]
            for j in range(deg): s[j] += sgn*Rk[j]
            if not any(s): bad.add(mask)
        out[d] = bad
    return out

def levels(E, n):
    live = {}; rank = {}
    for p, a in factor(n).items():
        r = 0
        for i in range(1, a+1):
            occ = set(e % p**i for e in E)
            lv = any(all((c+t*p**(i-1)) in occ for t in range(p)) for c in range(p**(i-1)))
            live[(p, i)] = lv; r += lv; rank[(p, i)] = r
    return live, rank

W = {0: Fr(0), 1: Fr(1,4), 2: Fr(1,2), 3: Fr(21,32), 4: Fr(91,128), 5: Fr(385,512)}
Wup = Fr(84448, 100000); Wlow = Fr(84447, 100000)

def check(E, n, stats):
    m = len(E)
    B = bad_sets(E, n)
    live, rank = levels(E, n)
    Dst = [d for d in divisors(n) if d > 1 and all(live[(p, v)] for p, v in factor(d).items())]
    flat = {}
    for d in Dst:
        f = 1
        for p, v in factor(d).items(): f *= p**rank[(p, v)]
        flat[d] = f
    allbad = set().union(*B.values())
    cover = set(B[1]).union(*[B[d] for d in Dst]) if Dst else set(B[1])
    assert allbad <= cover, ("descent", E, n)
    assert len(B[1]) == (comb(m, m//2) if m % 2 == 0 else 0), ("B1", E, n)
    assert len(set(flat.values())) == len(Dst), ("inj", E, n)
    for d in Dst:
        M = mu(flat[d])
        assert flat[d] % 2 == 1 and flat[d] > 1 and 2 <= M <= m-1, ("frame", E, n, d)
        assert M == max((p-1)*rank[(p, v)] for p, v in factor(d).items())
        assert len(B[d]) * 2**M <= 2**m, ("pivots", E, n, d)
        if flat[d] == 3 and m >= 7: assert len(B[d])*16 <= 3*2**m, ("three", E, n, d)
        assert len(B[d])**2 * m * 4**(M-1) <= (M+1)*4**m, ("onedivisor", E, n, d)
        stats['Dst'] += 1
    share_bad = Fr(len(allbad), 2**m)
    cm = Fr(comb(m, m//2), 2**m)
    T = set(flat.values())
    sT = sum(Fr(1, 2**mu(t)) for t in T)
    if m % 2 == 1:
        assert share_bad <= sT <= Wlow, ("odd", E, n)
        assert 1-share_bad > 1-Wlow
    elif m <= 12:
        assert share_bad <= cm + sT <= cm + W[(m-2)//2], ("even small", E, n)
        assert 1-share_bad >= [Fr(1,2), Fr(3,8), Fr(3,16), Fr(9,128), Fr(11,256), Fr(23,1024)][m//2-1]
    else:
        delta = Fr(1, 16) if 3 in T else 0
        assert share_bad <= cm + sT - delta, ("even big", E, n)
        assert 1-share_bad > Fr(17, 16) - cm - Wlow
    assert len(allbad)**2 * m <= 36*4**m
    stats['n'] += 1
    stats['minshare'][m] = min(stats['minshare'].get(m, Fr(1)), 1-share_bad)
    stats['full'] += (len(Dst) > 0)

def gen(n, m, rng):
    kind = rng.randrange(4)
    if kind == 0: return [rng.randrange(n) for _ in range(m)]
    if kind == 1:   # few residues, repeated
        base = [rng.randrange(n) for _ in range(rng.randrange(1, 5))]
        return [rng.choice(base) for _ in range(m)]
    if kind == 2:   # cosets of a subgroup, with noise
        f = factor(n); p = rng.choice(list(f)); step = n//p
        E = []
        while len(E) < m:
            x = rng.randrange(n); E += [(x+t*step) % n for t in range(p)]
        return E[:m]
    return [(k*rng.choice([1, 1, n//list(factor(n))[0]]) + rng.randrange(2)) % n for k in range(m)]  # near-interval

if __name__ == '__main__':
    rng = random.Random(20261128)
    stats = {'n': 0, 'Dst': 0, 'full': 0, 'minshare': {}}
    plan = [(ns, ms, reps) for ns, ms, reps in [
        ([3, 9, 15, 21, 27, 45, 63, 75, 105, 135, 225, 315], range(1, 11), 12),
        ([9, 15, 27, 45, 105], [11, 12], 6),
        ([9, 27, 45], [14], 4),
        ([9, 15], [16], 2)]]
    for ns, ms, reps in plan:
        for n in ns:
            for m in ms:
                for _ in range(reps):
                    check(gen(n, m, rng), n, stats)
    print("multisets checked:", stats['n'], " with nonempty D*:", stats['full'], " pairs (multiset, d in D*):", stats['Dst'])
    for m in sorted(stats['minshare']): print("m", m, "least share of good signings found", stats['minshare'][m], float(stats['minshare'][m]))
    print("no assertion failed")
