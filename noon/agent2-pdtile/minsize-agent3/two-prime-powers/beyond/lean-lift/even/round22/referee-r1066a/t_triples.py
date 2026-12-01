# Referee's test of Lemma F, Lemma III1066 and Remark F' on triples (X, Y, Z), from the definition of the set T.
# usage: t_triples.py seed seconds family modulus [modulus ...]
#   family: rand (random trees), built (built 3-adic shapes, every order of the levels), five (built, X with two in each class mod 5)
import sys, time, random
from collections import Counter
from core22 import *

def build3(spec, a, rng):
    """spec: int m (m elements with one residue) or (level, [specs]) (children differ at the digit level-1)."""
    out = []
    def rec(sp, base):
        if isinstance(sp, int):
            out.extend([base] * sp)
            return
        L, ch = sp
        dg = rng.sample([0, 1, 2], len(ch))
        for c, g in zip(ch, dg):
            rec(c, base + g * 3 ** (L - 1))
    rec(spec, 0)
    return [x % 3 ** a for x in out]

def lv(rng, lo, a):
    return rng.randint(lo, a) if lo <= a else None

def spec_six(rng, a, lo=1):
    # a class of six with O not empty where possible
    kind = rng.choice(['222', '222', '222', '33', '411', '42', '222d'])
    L = rng.randint(lo, a)
    if kind == '222' or L == a:
        return (L, [2, 2, 2])
    if kind == '222d':
        return (L, [2, (rng.randint(L + 1, a), [1, 1]), 2])
    if kind == '33':
        L3 = rng.randint(L + 1, a)
        return (L, [(L3, [1, 1, 1]), (L3 if rng.random() < 0.8 else rng.randint(L + 1, a), [1, 1, 1])])
    if kind == '411':
        return (L, [4, 1, 1])
    return (L, [4, 2])

def spec_ten(rng, a):
    kind = rng.choice(['622'] * 6 + ['442', '442', '73', '433', '55', '82', '64', '532', '811', '631', '541', '10'])
    if kind == '10':
        return 10
    L = rng.randint(1, max(1, a - 1))
    def three(lo):
        return (rng.randint(lo, a), [1, 1, 1]) if lo <= a else 3
    def four(lo):
        return 4 if (rng.random() < 0.5 or lo > a) else (rng.randint(lo, a), [2, 2])
    def five(lo):
        if lo > a:
            return 5
        return rng.choice([5, (rng.randint(lo, a), [3, 2]), (rng.randint(lo, a), [three(lo + 1) if lo < a else 3, 2])])
    if kind == '622':
        return (L, [spec_six(rng, a, L + 1) if L < a else 6, 2, 2])
    if kind == '442':
        return (L, [four(L + 1), four(L + 1), 2])
    if kind == '73':
        L3 = rng.randint(L + 1, a) if L < a else None
        if L3 is None:
            return (L, [7, 3])
        seven = rng.choice([7, (L3, [3, 2, 2]), (L3, [5, 1, 1]), (L3, [(L3 + 1, [1, 1, 1]) if L3 < a else 3, 2, 2]), (L3, [4, 3]), (L3, [3, 3, 1])])
        return (L, [seven, (L3, [1, 1, 1])])
    if kind == '433':
        L3 = rng.randint(L + 1, a) if L < a else None
        if L3 is None:
            return (L, [4, 3, 3])
        return (L, [four(L + 1), (L3, [1, 1, 1]), (L3, [1, 1, 1])])
    if kind == '55':
        return (L, [five(L + 1), five(L + 1)])
    if kind == '82':
        return (L, [rng.choice([8, (rng.randint(L + 1, a), [4, 2, 2]) if L < a else 8, (rng.randint(L + 1, a), [spec_six(rng, a, L + 1), 2]) if L < a else 8]), 2])
    if kind == '64':
        return (L, [spec_six(rng, a, L + 1) if L < a else 6, four(L + 1)])
    if kind == '532':
        return (L, [five(L + 1), three(L + 1), 2])
    if kind == '811':
        return (L, [8, 1, 1])
    if kind == '631':
        return (L, [spec_six(rng, a, L + 1) if L < a else 6, three(L + 1), 1])
    return (L, [five(L + 1), four(L + 1), 1])

class Cl:
    """a class with its exact data"""
    def __init__(self, A, n, mk=None):
        self.A = tuple(A)
        m = len(A)
        self.m = m
        divs = divisors(n)
        self.a = a = v3(n)
        lev = [v3(d) for d in divs]
        self.levmask = [0] * (a + 1)
        for i, d in enumerate(divs):
            self.levmask[lev[i]] |= 1 << i
        if mk is None:
            mk = masks(A, n)
        sm = sums(m)
        self.mk = mk
        self.j, self.sizes, self.cls = split(A, n)
        self.grp = Counter((mk[s], int(sm[s]) == 0) for s in mk)
        self.O = [s for s in mk if sm[s] != 0]
        self.Np = [s for s in self.O if mk[s] & self.levmask[0]]
        self.alpha = [sum(c for (m_, z), c in self.grp.items() if m_ & self.levmask[v]) for v in range(a + 1)]
        self.vK = None
        if self.O and m == 6:
            lvs = {v for s in self.O for v in range(a + 1) if mk[s] & self.levmask[v]}
            assert len(lvs) == 1, ('(K1) fails', A, n)
            self.vK = min(lvs)
        # mu for O*
        self.mu = {}
        if self.j is not None:
            for s in self.O:
                for v in range(self.j, a + 1):
                    if mk[s] & self.levmask[v]:
                        self.mu[s] = v
                        break
    def qb(self, v):
        return 8 if (self.O and self.j is not None and v >= self.j) else 20

def Tcount(X, Y, Z, n, wit):
    """|T_A|, |T_B|, |T_C| from the definition; and the number of triples of T whose sums do not add up to 0 is not needed here"""
    tA = tB = tC = 0
    cache = {}
    for (mx, zx), cx in X.grp.items():
        for (my, zy), cy in Y.grp.items():
            c1 = mx & my
            if not c1:
                continue
            for (mz, zz), cz in Z.grp.items():
                if zx and zy and zz:
                    continue
                c = c1 & mz
                if not c:
                    continue
                w = cache.get(c)
                if w is None:
                    w = any((c & bd) and not (c & be) for bd, be in wit)
                    cache[c] = w
                if w:
                    t = cx * cy * cz
                    if not zy:
                        tA += t
                    elif not zz:
                        tB += t
                    else:
                        tC += t
    return tA, tB, tC

def bounds(X, Y, Z, sharp):
    npr = len(X.Np)
    OY, OZ = bool(Y.O), bool(Z.O)
    vY, vZ = Y.vK, Z.vK
    bA = 2 * X.alpha[vY] * (Z.qb(vY) + (2 if (OZ and vY == vZ) else 0)) if OY else 0
    bB = 2 * X.alpha[vZ] * Y.qb(vZ) if OZ else 0
    bC = sum(Y.qb(mu) * Z.qb(mu) for mu in X.mu.values())
    tY = 8 * Z.qb(vY) if (OY and (X.j is None or vY < X.j)) else 0
    tZ = 8 * Y.qb(vZ) if (OZ and (X.j is None or vZ < X.j)) else 0
    if sharp and OY and OZ:
        last = tY if vY < vZ else (tZ if vZ < vY else min(tY, tZ))
    else:
        last = tY + tZ
    return bA, bB, bC + npr * last

def main():
    seed = int(sys.argv[1])
    secs = float(sys.argv[2])
    fam = sys.argv[3]
    mods = [int(x) for x in sys.argv[4:]]
    rng = random.Random(seed)
    t0 = time.time()
    fails = []
    st = Counter()
    bestT = {}
    top = []
    ntr = 0
    while time.time() - t0 < secs and len(fails) < 10:
        n = rng.choice(mods)
        a = v3(n)
        q = n // 3 ** a
        divs = divisors(n)
        idx = {d: i for i, d in enumerate(divs)}
        wit = [(1 << idx[d], 1 << idx[epart(d)]) for d in divs if v3(d) >= 1]
        Xs, Ks = [], []
        for _ in range(6):
            if fam == 'rand':
                r3 = rand3(10, a, rng, pstay=rng.choice([0.15, 0.35]), ppair=rng.choice([0.0, 0.5, 0.95]))
            else:
                r3 = build3(spec_ten(rng, a), a, rng)
            if fam == 'five' and q % 5 == 0:
                rq = randq(10, q, rng, 'five')
            else:
                rq = randq(10, q, rng, rng.choice(['few', 'pairs', 'few', 'free'])) if q > 1 else [0] * 10
            Xs.append(Cl([crt(r3[i], 3 ** a, rq[i], q) for i in range(10)], n))
        for _ in range(8):
            if fam == 'rand':
                r3 = rand3(6, a, rng, pstay=rng.choice([0.15, 0.35]), ppair=rng.choice([0.5, 0.95]))
            else:
                r3 = build3(spec_six(rng, a), a, rng)
            rq = randq(6, q, rng, rng.choice(['few', 'few', 'pairs', 'free'])) if q > 1 else [0] * 6
            Ks.append(Cl([crt(r3[i], 3 ** a, rq[i], q) for i in range(6)], n))
        for X in Xs:
            for iy in range(len(Ks)):
                for iz in range(len(Ks)):
                    Y, Z = Ks[iy], Ks[iz]
                    tA, tB, tC = Tcount(X, Y, Z, n, wit)
                    T = tA + tB + tC
                    ntr += 1
                    npr = len(X.Np)
                    st['triples'] += 1
                    st['with N\'(X) not empty'] += npr > 0
                    for sharp in (False, True):
                        bA, bB, bC = bounds(X, Y, Z, sharp)
                        if tA > bA or tB > bB or tC > bC:
                            fails.append(('Lemma F' + (' sharp' if sharp else ''), X.A, Y.A, Z.A, n, (tA, tB, tC), (bA, bB, bC)))
                        if not sharp:
                            st['T_A not empty'] += tA > 0
                            st['T_A at its bound'] += tA > 0 and tA == bA
                            st['T_B not empty'] += tB > 0
                            st['T_B at its bound'] += tB > 0 and tB == bB
                            st['T_C not empty'] += tC > 0
                            st['T_C at its bound'] += tC > 0 and tC == bC
                        else:
                            st['T_C at its sharp bound'] += tC > 0 and tC == bC
                            st['T_C sharp bound below the bound of Lemma F, N\' not empty'] += bC < bounds(X, Y, Z, False)[2]
                    OY, OZ = bool(Y.O), bool(Z.O)
                    below = (OY and (X.j is None or Y.vK < X.j), OZ and (X.j is None or Z.vK < X.j))
                    if T > 17072 or (npr == 0 and T > 16992):
                        fails.append(('III1066/F\' number', X.A, Y.A, Z.A, n, T, npr))
                    if T > 16992 and not (X.sizes == (6, 2, 2) and npr > 0 and OY and OZ and (below[0] != below[1])):
                        fails.append(('only-if clause', X.A, Y.A, Z.A, n, T, npr))
                    k = (X.sizes, npr > 0)
                    if T > bestT.get(k, (-1,))[0]:
                        bestT[k] = (T, X.A, Y.A, Z.A, n)
    print('seed', seed, 'family', fam, 'moduli', mods, 'seconds', round(time.time() - t0))
    for k in st:
        print('  ', k, st[k])
    print('largest |T| by the 3-split of X and whether N\'(X) is not empty:')
    for k in sorted(bestT, key=str):
        print('  ', k, bestT[k][0], bestT[k][1:] if bestT[k][0] >= 16800 else '')
    print('FAILURES:', len(fails))
    for f in fails[:10]:
        print(f)

if __name__ == '__main__':
    main()
