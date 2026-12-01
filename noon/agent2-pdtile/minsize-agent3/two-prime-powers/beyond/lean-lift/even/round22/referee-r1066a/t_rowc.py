# Referee's attack on his own statement (E1): multisets of the row with N'(X) not empty, X of 3-split (6,2,2),
# O(Y) not empty with v_Y below j_X, and v_Z at or above j_X (or below, at random); Y laid out at random modulo each prime.
# III° from the definition against 16992 and against 16832 in the order "exactly one below".
# usage: t_rowc.py (t_rowb.py with another class of ten: N-prime(X) from a signing bad at 35) seed seconds prime [prime ...]      (primes besides 5)
import sys, time, random
from collections import Counter
from core22 import *
from sparse22 import Engine, row_counts
from t_triples import Cl, Tcount, bounds

def crtd(res):
    n = 1
    b = 0
    for q, r in res.items():
        while b % q != r % q:
            b += n
        n *= q
    return b

def main():
    seed = int(sys.argv[1])
    secs = float(sys.argv[2])
    primes = [int(x) for x in sys.argv[3:]]
    rng = random.Random(seed)
    a = 5
    n2 = 3 ** a * 5
    for p in primes:
        n2 *= p
    t0 = time.time()
    st = Counter()
    best = {}
    fails = []
    while time.time() - t0 < secs and len(fails) < 5:
        # levels (of the multiset: all above j_0 = 1): v_Y < j_X < j_6, v_Z anywhere
        lv = rng.sample([2, 3, 4, 5], 3)
        lv.sort()
        vY, jX, j6 = lv
        vZ = rng.choice([2, 3, 4, 5])
        cX, cY, cZ = rng.sample([0, 1, 2], 3)
        def r3(level, k, cls):       # class cls modulo 3, digit k at the place of `level`
            return cls + k * 3 ** (level - 1)
        X = []
        x3 = [r3(j6, 0, cX), r3(j6, 1, cX), r3(j6, 2, cX), cX + 3 ** (jX - 1), cX + 2 * 3 ** (jX - 1)]
        if rng.random() < 0.3:
            x3[0:3] = [cX, cX, cX]      # the class of six of X without a split level
        # t_rowc.py: the second kind of a signing of N'(X) (bad at 35): six elements 1..6 modulo 7 and 0 modulo 5,
        # four elements 0 modulo 7 and 1..4 modulo 5 (+ on the six, - on the four); the primes must contain 7
        assert 7 in primes
        kinds = [(i, 0) for i in range(1, 7)] + [(0, jj) for jj in range(1, 5)]
        rng.shuffle(kinds)
        slots = [x3[t] for t in range(5) for _ in (0, 1)]
        for sl, (r7, r5) in zip(slots, kinds):
            res = {3 ** a: sl, 5: r5}
            for p in primes:
                res[p] = r7 if p == 7 else 0
            X.append(crtd(res))
        def six(level, cls, mode):
            out = []
            lay = {}
            for p in [5] + primes:
                kind = rng.choice(['const', 'const', 'orient', 'orient', 'free']) if mode == 'lay' else rng.choice(['const', 'const', 'const', 'orient'])
                c = rng.randrange(p)
                s = rng.randrange(1, p)
                lay[p] = []
                for t in range(3):
                    if kind == 'const':
                        lay[p].append((c, c))
                    elif kind == 'orient':
                        lay[p].append((c, (c + s) % p) if rng.random() < 0.6 else ((c + s) % p, c))
                    else:
                        lay[p].append((rng.randrange(p), rng.randrange(p)))
            for t in range(3):
                for second in (0, 1):
                    res = {3 ** a: r3(level, t, cls)}
                    for p in [5] + primes:
                        res[p] = lay[p][t][second]
                    out.append(crtd(res))
            return out
        Y = six(vY, cY, 'lay')
        Z = six(vZ, cZ, rng.choice(['lay', 'const', 'const']))
        B = X + Y + Z
        j0, sizes, _ = split(B, n2)
        assert j0 == 1 and sizes == (10, 6, 6)
        eng = Engine(n2, B)
        mX, mY, mZ = eng.masks(X), eng.masks(Y), eng.masks(Z)
        clX, clY, clZ = Cl(X, n2, mX), Cl(Y, n2, mY), Cl(Z, n2, mZ)
        divs = divisors(n2)
        idx = {d: i for i, d in enumerate(divs)}
        wit = [(1 << idx[d], 1 << idx[epart(d)]) for d in divs if v3(d) >= 1]
        tA, tB, tC = Tcount(clX, clY, clZ, n2, wit)
        T = tA + tB + tC
        bS = bounds(clX, clY, clZ, True)
        if tA > bS[0] or tB > bS[1] or tC > bS[2]:
            fails.append(('Lemma F with Remark F\'', B, n2, (tA, tB, tC), bS))
        n3, n3f, n3o, notparts, _ = row_counts(X, Y, Z, n2, eng, mX, mY, mZ, j0)
        st['multisets counted'] += 1
        npr = len(clX.Np)
        bY = bool(clY.O) and clY.vK < clX.j
        bZ = bool(clZ.O) and clZ.vK < clX.j
        case = 'both below' if (bY and bZ) else ('one below' if (bY or bZ) else 'none below')
        st[case] += 1
        st['|T| > 16832'] += T > 16832
        st['|T| > 16992'] += T > 16992
        st['III° < |T|'] += n3o < T
        if npr != 2:
            fails.append(('N\'(X)', B, n2, npr))
        if notparts or n3o > T or n3o > 16992 or (case == 'one below' and n3o > 16832) or (case == 'both below' and n3o > 16976) or T > 17072:
            fails.append(('row', B, n2, n3o, T, notparts, case))
        k = case
        if (n3o, T) > best.get(k, ((-1, -1),))[0]:
            best[k] = ((n3o, T), n3f, B, n2)
    print('seed', seed, 'modulus', n2, 'seconds', round(time.time() - t0))
    for k in st:
        print('  ', k, st[k])
    print('largest (III°, |T|), then |III \\ F_0|, by the order of the levels:')
    for k in sorted(best):
        print('  ', k, best[k][:2], best[k][2:])
    print('FAILURES:', len(fails))
    for f in fails:
        print(f)

main()
