# Referee's test on multisets of twenty-two elements with first split (10,6,6): III° from the definition
# (sparse exact engine) against |T| of the three classes, against 16992, and (P) of Lemma T.
# usage: t_row.py seed seconds modulus_of_the_triple [more]     (the multiset lives on 3 * modulus)
import sys, time, random
from collections import Counter
from core22 import *
from sparse22 import Engine, row_counts
from t_triples import Cl, Tcount, bounds, build3, spec_ten, spec_six

def lay(m, q, rng, kind):
    if q == 1:
        return [0] * m
    if kind == 'const':
        c = rng.randrange(q)
        return [c] * m
    if kind == 'lay':
        # pairs (c, c + step) with one orientation or mixed orientations: signings of sum 0 bad at 3^v e, not at e
        c = rng.randrange(q)
        st = rng.choice([q // p for p in factor(q)])
        st = st * rng.randrange(1, q // st) % q
        out = []
        for t in range(0, m, 2):
            o = rng.random() < 0.7
            out += [c, (c + st) % q] if o else [(c + st) % q, c]
        return out[:m]
    return randq(m, q, rng, kind)

def main():
    seed = int(sys.argv[1])
    secs = float(sys.argv[2])
    mods = [int(x) for x in sys.argv[3:]]
    rng = random.Random(seed)
    t0 = time.time()
    st = Counter()
    best = {}
    fails = []
    while time.time() - t0 < secs and len(fails) < 5:
        n = rng.choice(mods)
        a = v3(n)
        q = n // 3 ** a
        r3 = build3(spec_ten(rng, a), a, rng)
        fam = rng.choice(['five', 'five', 'five', 'few', 'const']) if q % 5 == 0 else rng.choice(['few', 'const', 'pairs'])
        rq = lay(10, q, rng, fam)
        cls3 = [r3]
        cq = [rq]
        for _ in range(2):
            cls3.append(build3(spec_six(rng, a), a, rng))
            cq.append(lay(6, q, rng, rng.choice(['const', 'const', 'lay', 'lay', 'few', 'pairs'])))
        n2 = 3 * n
        order = [0, 1, 2]
        rng.shuffle(order)
        C = []
        for c, (r, rr) in zip(order, zip(cls3, cq)):
            C.append([crt(3 * r[i] + c, 3 ** (a + 1), rr[i], q) for i in range(len(r))])
        X, Y, Z = C
        B = X + Y + Z
        j0, sizes, _ = split(B, n2)
        if j0 != 1 or sizes != (10, 6, 6):
            fails.append(('first split', B, n2, j0, sizes))
            continue
        eng = Engine(n2, B)
        mX, mY, mZ = eng.masks(X), eng.masks(Y), eng.masks(Z)
        cX, cY, cZ = Cl(X, n2, mX), Cl(Y, n2, mY), Cl(Z, n2, mZ)
        divs = divisors(n2)
        idx = {d: i for i, d in enumerate(divs)}
        wit = [(1 << idx[d], 1 << idx[epart(d)]) for d in divs if v3(d) >= 1]
        T = sum(Tcount(cX, cY, cZ, n2, wit))
        if T < 12000 and rng.random() < 0.8:
            st['skipped (T < 12000)'] += 1
            continue
        n3, n3f, n3o, notparts, _ = row_counts(X, Y, Z, n2, eng, mX, mY, mZ, j0)
        st['multisets counted'] += 1
        npr = len(cX.Np)
        st['with N\'(X) not empty'] += npr > 0
        bY = bool(cY.O) and (cX.j is None or cY.vK < cX.j)
        bZ = bool(cZ.O) and (cX.j is None or cZ.vK < cX.j)
        case = 'both below' if (bY and bZ) else ('one below' if (bY or bZ) else 'none below')
        st['III° = |T|'] += n3o == T
        st['III° < |T|'] += n3o < T
        if notparts:
            fails.append(('(P): a signing of III with a part not bad at the divisor', B, n2, notparts))
        if n3o > T:
            fails.append(('III° > |T|', B, n2, n3o, T))
        if n3o > 16992:
            fails.append(('III° > 16992', B, n2, n3o, T))
        k = (cX.sizes, npr > 0, case)
        if n3o > best.get(k, (-1,))[0]:
            best[k] = (n3o, T, n3f, B, n2)
    print('seed', seed, 'moduli of the triples', mods, 'seconds', round(time.time() - t0))
    for k in st:
        print('  ', k, st[k])
    print('largest III° by (3-split of X, N\'(X) not empty, levels of O(Y), O(Z) below j_X): III°, |T|, |III \\ F_0|')
    for k in sorted(best, key=str):
        print('  ', k, best[k][:3], best[k][3:] if best[k][0] >= 16700 else '')
    print('FAILURES:', len(fails))
    for f in fails:
        print(f)

main()
