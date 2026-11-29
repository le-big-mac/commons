"""Tests of Lemma S (stripping), Lemma M (squarefree part), the criterion against floating point, and
Proposition R (the recursion through the first layer) against exact counts over all signings.
usage: tests.py which seed count"""
import sys, random, cmath, itertools
from fractions import Fraction as Fr
import numpy as np
from kev import analyse, constraints, states, divisors, factor, crt

which, seed, count = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
random.seed(seed)


def vals_sub(d, bs, T, cols, signs=None):
    """exists-mask and value at d of the sub-decoration made of the slots in cols (with optional sign factors)."""
    n = len(bs)
    r0, cons = constraints(d, [bs[i] % d for i in cols])
    S = T[:, cols].astype(np.int64)
    if signs is not None:
        S = S * np.array(signs, dtype=np.int64)
    ex = np.ones(T.shape[0], dtype=bool)
    for c in cons:
        ex &= (S @ np.array(c, dtype=np.int64)) == 0
    v = -(S @ np.array(r0, dtype=np.int64)) if cols else np.zeros(T.shape[0], dtype=np.int64)
    return ex, v


def rand_dec(L, nmax, mmax=2, zero_bias=0.0):
    n = random.randint(2, nmax)
    sl = {}
    for _ in range(n):
        b = random.randrange(L)
        if random.random() < zero_bias:
            b = (b * random.choice([p for p in factor(L)])) % L
        sl[b] = min(mmax, sl.get(b, 0) + random.randint(1, mmax))
    return sorted(sl.items())


if which == 'crit':
    # the criterion of the evaluator against floating point: every signing, every divisor
    nd = ns = 0
    for _ in range(count):
        L = random.choice([9, 15, 21, 27, 45, 63, 75, 105, 135, 225])
        sl = rand_dec(L, 7, 2, 0.5)
        bs = [b for b, m in sl]
        T, W = states([m for b, m in sl])
        for d in divisors(L):
            ex, v = vals_sub(d, bs, T, list(range(len(bs))))
            z = cmath.exp(2j * cmath.pi / d)
            q = sum(T[:, i].astype(np.float64) * (z ** (bs[i] % d)) for i in range(len(bs)))
            isint = (np.abs(q.imag) < 1e-7) & (np.abs(q.real - np.round(q.real)) < 1e-7)
            assert (isint == ex).all(), (L, sl, d)
            assert (np.round(q.real[ex]) == -v[ex]).all(), (L, sl, d)
            ns += T.shape[0]
        nd += 1
    print(f"crit: {nd} decorations, {ns} (signing, divisor) pairs, criterion = floating point everywhere")

if which == 'S':
    # Lemma S: p^2 | d.  v_d(D) exists iff every top class of p is flat at d and v_d(D^0) exists; the values agree.
    nd = ns = npos = 0
    for _ in range(count):
        L = random.choice([9, 27, 45, 75, 135, 225, 81, 63, 147, 675])
        sl = rand_dec(L, 8, 2, 0.6)
        bs = [b for b, m in sl]
        T, W = states([m for b, m in sl])
        allc = list(range(len(bs)))
        for d in divisors(L):
            for p in factor(d):
                if d % (p * p):
                    continue
                ex, v = vals_sub(d, bs, T, allc)
                cols0 = [i for i in allc if bs[i] % p == 0]
                ex0, v0 = vals_sub(d, bs, T, cols0)
                flat = np.ones(T.shape[0], dtype=bool)
                for t in range(1, p):
                    ct = [i for i in allc if bs[i] % p == t]
                    e1, v1 = vals_sub(d, bs, T, ct)
                    flat &= e1 & (v1 == 0)
                rhs = flat & ex0
                assert (rhs == ex).all(), (L, sl, d, p)
                assert (v[ex] == v0[ex]).all(), (L, sl, d, p)
                ns += T.shape[0]
                npos += int(ex.sum())
        nd += 1
    print(f"S: {nd} decorations, {ns} (signing, d, p) triples, {npos} with a value; no failure")

if which == 'M':
    # Lemma M: d = d' * q_1 ... q_r, q_i exactly dividing d.  v_d = v iff for every c in prod {1..q_i-1} the signed
    # sub-decoration of the elements compatible with c, with the sign (-1)^(number of i with b mod q_i != 0), has
    # the value v at d'.
    nd = ns = npos = 0
    for _ in range(count):
        L = random.choice([15, 21, 45, 75, 105, 135, 225, 63, 315])
        sl = rand_dec(L, 7, 2, 0.6)
        bs = [b for b, m in sl]
        T, W = states([m for b, m in sl])
        allc = list(range(len(bs)))
        for d in divisors(L):
            sq = [p for p, a in factor(d).items() if a == 1]
            for r in range(1, len(sq) + 1):
                for qsub in itertools.combinations(sq, r):
                    dp = d
                    for q in qsub:
                        dp //= q
                    ex, v = vals_sub(d, bs, T, allc)
                    rhs = np.ones(T.shape[0], dtype=bool)
                    vv = None
                    for c in itertools.product(*[range(1, q) for q in qsub]):
                        cols, sg = [], []
                        for i in allc:
                            co = [bs[i] % q for q in qsub]
                            if all(x == 0 or x == ci for x, ci in zip(co, c)):
                                cols.append(i)
                                sg.append(-1 if sum(1 for x in co if x) % 2 else 1)
                        e1, v1 = vals_sub(dp, bs, T, cols, sg)
                        rhs &= e1
                        if vv is None:
                            vv = v1
                        else:
                            rhs &= (v1 == vv)
                    assert (rhs == ex).all(), (L, sl, d, qsub)
                    assert (v[ex] == vv[ex]).all(), (L, sl, d, qsub)
                    ns += T.shape[0]
                    npos += int(ex.sum())
        nd += 1
    print(f"M: {nd} decorations, {ns} (signing, d, set of primes) triples, {npos} with a value; no failure")

if which == 'R':
    # Proposition R: D = Lambda + D_1, exact K_same, K_other of D against the right side.
    nd = 0
    kinds = {}
    for it in range(count):
        if it % 4 == 3:
            k, qs = random.choice([(1, {5: 1, 7: 1}), (2, {5: 1, 7: 1})])
            n1max, mmax = 3, 2
        else:
            k, qs = random.choice([(2, {5: 1}), (2, {5: 2}), (3, {5: 2}), (3, {5: 1}), (2, {7: 1}), (2, {7: 2}), (1, {5: 2})])
            n1max, mmax = 5, 3
        mods = {3: 3 ** k}
        for q, m in qs.items():
            mods[q] = q ** m
        L = 1
        for m in mods.values():
            L *= m
        M = 3
        for q in qs:
            M *= q
        aq = {q: random.randrange(1, q) for q in qs}
        slots = []
        # the two pairs of the first layer of 3: x_t = t mod 3 (any residue mod 3^k), = a_q' mod q^m (one residue, class a_q)
        aqfull = {q: (aq[q] + q * random.randrange(mods[q] // q)) % mods[q] for q in qs}
        for t in (1, 2):
            res = {mods[3]: (t + 3 * random.randrange(mods[3] // 3)) % mods[3]}
            for q in qs:
                res[mods[q]] = aqfull[q]
            slots.append((crt(res)[1], 2))
        for q in qs:
            for c in range(1, q):
                if c == aq[q]:
                    continue
                res = {mods[p]: 0 for p in mods}
                res[mods[q]] = (c + q * random.randrange(mods[q] // q)) % mods[q]
                slots.append((crt(res)[1], 2))
        # D_1: random slots at multiples of M (also a few at 0)
        d1 = {}
        for _ in range(random.randint(0, n1max)):
            b = (M * random.randrange(L // M)) % L
            d1[b] = min(mmax, d1.get(b, 0) + random.randint(1, mmax))
        d1 = sorted(d1.items())
        D = slots + d1
        ks, ko, per = analyse(L, D)
        rs = Fr(3, 4) + Fr(5, 8) * sum(Fr(1, 4 ** (q - 2)) for q in qs)
        ro = Fr(0)
        plist = list(qs)
        for mask in itertools.product((0, 1), repeat=len(plist)):
            pr = Fr(1)
            LN3 = mods[3]
            LN = 1
            for q, e in zip(plist, mask):
                pi = Fr(1, 2 ** (q - 2))
                pr *= pi if e else 1 - pi
                if e:
                    LN3 *= mods[q]
                    LN *= mods[q]
            a = analyse(LN3, [(b % LN3, m) for b, m in d1]) if d1 else (Fr(1), Fr(0), None)
            b_ = analyse(LN, [(b % LN, m) for b, m in d1]) if d1 else (Fr(1), Fr(0), None)
            rs += pr * (Fr(1, 4) * a[0] + Fr(1, 8) * b_[0])
            ro += pr * (Fr(1, 4) * a[1] + Fr(1, 8) * b_[1])
        assert ks == rs and ko == ro, (L, D, ks, rs, ko, ro)
        if which == 'R' and len(sys.argv) > 4:
            # (R0): the values at the divisors prime to 3
            L0 = L // mods[3]
            k0 = analyse(L0, [(b % L0, m) for b, m in D])
            rs0 = Fr(5, 8) + sum(Fr(1, 4 ** (q - 2)) for q in qs) / 2
            ro0 = Fr(0)
            for mask in itertools.product((0, 1), repeat=len(plist)):
                pr = Fr(1)
                LN = 1
                for q, e in zip(plist, mask):
                    pi = Fr(1, 2 ** (q - 2))
                    pr *= pi if e else 1 - pi
                    if e:
                        LN *= mods[q]
                b_ = analyse(LN, [(b % LN, m) for b, m in d1]) if d1 else (Fr(1), Fr(0), None)
                rs0 += Fr(3, 8) * pr * b_[0]
                ro0 += Fr(3, 8) * pr * b_[1]
            assert k0[0] == rs0 and k0[1] == ro0, ('R0', L, D, k0[0], rs0, k0[1], ro0)
            kinds['(R0) checked'] = kinds.get('(R0) checked', 0) + 1
        nd += 1
        key = (k, tuple(sorted(qs.items())), 'D1 with odd multiplicities' if any(m % 2 for b, m in d1) else ('D1 empty' if not d1 else 'D1 even'))
        kinds[key] = kinds.get(key, 0) + 1
    print(f"R: {nd} decorations, K_same and K_other equal to the right side of Proposition R in all")
    for key in sorted(kinds, key=str):
        print("   ", key, kinds[key])

if which == 'P':
    # Lemma P (side by side): D = Da + Db, Da = 0 modulo Lb, Db = 0 modulo La, gcd(La, Lb) = 1:
    # v_d(D) exists iff v_da(Da) and v_db(Db) exist, and then it is their sum; so V(D) = V(Da) + V(Db), signing by signing.
    nd = ns = npos = 0
    for _ in range(count):
        La, Lb = random.choice([(9, 5), (9, 25), (27, 5), (3, 25), (9, 7), (5, 7), (15, 7), (3, 35), (45, 7)])
        L = La * Lb
        A = [((b * Lb) % L, m) for b, m in rand_dec(La, 4, 2, 0.5)]
        B = [((b * La) % L, m) for b, m in rand_dec(Lb, 4, 2, 0.5)]
        D = A + B
        bs = [b for b, m in D]
        T, W = states([m for b, m in D])
        ca, cb = list(range(len(A))), list(range(len(A), len(D)))
        for d in divisors(L):
            import math
            da, db = math.gcd(d, La), math.gcd(d, Lb)
            ex, v = vals_sub(d, bs, T, ca + cb)
            ea, va = vals_sub(da, bs, T, ca)
            eb, vb = vals_sub(db, bs, T, cb)
            assert (ex == (ea & eb)).all(), (L, D, d)
            assert (v[ex] == (va + vb)[ex]).all(), (L, D, d)
            ns += T.shape[0]
            npos += int(ex.sum())
        nd += 1
    print(f"P: {nd} decorations, {ns} (signing, divisor) pairs, {npos} with a value; no failure")
