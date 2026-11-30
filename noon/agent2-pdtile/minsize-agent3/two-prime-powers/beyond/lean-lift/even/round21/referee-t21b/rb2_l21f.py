# Second look: Remark L21' (the third referee's): Lemma L21 for every cofactor prime to 21; 256, 384, 384, 256 attained.
# Four families built for the four structures of Lemma L21, with a further live level of 7; the set L' is computed
# exactly as the union of the signings bad at 7^(l')*e'' over (1) e'' a power of 5, (2) every e'' prime to 21 that
# divides the modulus.  usage: rb2_l21.py SEED SECONDS      (referee's own)
import sys, time, random
from math import prod
import numpy as np
import rb_cnt as C

seed = int(sys.argv[1])
limit = float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
M = 21
BOUND = {'A': 384, 'B': 384, 'C': 256, 'D': 256}
NAME = {'A': '((9,2^6); 0)', 'B': '((7,4,2^5); 0)', 'C': '((7,2^6); 2)', 'D': '((2^7); 7)'}


def digits(kind):
    """7-adic digits (d1, d2, d3) of the 21 elements; returns residues modulo 7^levels and levels"""
    idx = list(range(M))
    rng.shuffle(idx)
    cls = list(range(7))
    rng.shuffle(cls)
    dg = list(range(7))
    r = [0] * M
    if kind == 'A':    # level 1: (9, 2^6); level 2: the nine as (3, 1^6), each pair in one class
        K = idx[:9]
        pairs = [idx[9 + 2 * i: 11 + 2 * i] for i in range(6)]
        rng.shuffle(dg)
        d2K = [dg[0]] * 3 + dg[1:]
        for i, d in zip(K, d2K):
            r[i] = cls[0] + 7 * d
        for c, p in zip(cls[1:], pairs):
            d = rng.randrange(7)
            for i in p:
                r[i] = c + 7 * d
        return r, 2
    if kind == 'B':    # level 1: (7, 4, 2^5); level 2: the seven as (1^7), the four in one class, each pair in one class
        K = idx[:7]
        F = idx[7:11]
        pairs = [idx[11 + 2 * i: 13 + 2 * i] for i in range(5)]
        rng.shuffle(dg)
        for i, d in zip(K, dg):
            r[i] = cls[0] + 7 * d
        d = rng.randrange(7)
        for i in F:
            r[i] = cls[1] + 7 * d
        for c, p in zip(cls[2:], pairs):
            d = rng.randrange(7)
            for i in p:
                r[i] = c + 7 * d
        return r, 2
    if kind == 'C':    # level 1: (19, 2) not live; level 2 inside the nineteen: (7, 2^6); level 3: the seven as (1^7)
        out = idx[:2]
        K = idx[2:9]
        pairs = [idx[9 + 2 * i: 11 + 2 * i] for i in range(6)]
        a, b = rng.sample(range(7), 2)
        d2 = rng.randrange(7)
        d3 = rng.randrange(7)
        for i in out:
            r[i] = b + 7 * d2 + 49 * d3
        rng.shuffle(dg)
        for i, d in zip(K, dg):
            r[i] = a + 7 * cls[0] + 49 * d
        for c, p in zip(cls[1:], pairs):
            d = rng.randrange(7)
            for i in p:
                r[i] = a + 7 * c + 49 * d
        return r, 3
    if kind == 'D':    # level 1: (14, 7) not live; level 2: the fourteen as (2^7), the seven in one class; level 3: the seven as (1^7)
        K = idx[:7]
        pairs = [idx[7 + 2 * i: 9 + 2 * i] for i in range(7)]
        a, b = rng.sample(range(7), 2)
        d2 = rng.randrange(7)
        rng.shuffle(dg)
        for i, d in zip(K, dg):
            r[i] = b + 7 * d2 + 49 * d
        for c, p in zip(cls, pairs):
            d = rng.randrange(7)
            for i in p:
                r[i] = a + 7 * c + 49 * d
        return r, 3


def crt(resid, mods):
    n = prod(mods)
    out = [0] * M
    for r, mo in zip(resid, mods):
        c = n // mo
        inv = pow(c, -1, mo)
        for i in range(M):
            out[i] = (out[i] + r[i] * c * inv) % n
    return out, n


stat = {k: dict(n=0, max5=0, maxg=0, hit5=0, hitg=0, plain=0, cof=0) for k in 'ABCD'}
it = 0
while time.time() - t0 < limit:
    kind = 'ABCD'[it % 4]
    variant = (it // 4) % 3   # 0: nothing but the powers of 7; 1, 2: random residues at 25, 11, 13 in few classes
    it += 1
    r7, lv = digits(kind)
    others = [25, 11, 13]
    res = [r7]
    for mo in others:
        if variant == 0:
            res.append([0] * M)
        else:
            k = rng.choice([1, 2, 2, 3])
            cl = rng.sample(range(mo), k)
            res.append([rng.choice(cl) for _ in range(M)])
    B, n = crt(res, [7 ** lv] + others)
    live = C.live_levels(B, 7, n)
    assert len(live) == 2 and live[1] == lv, (kind, live)
    a, singles, T, U = C.q_structure(B, 7, n)
    sizes = (sorted((len(t) for t in T), reverse=True), sorted(len(u) for u in U), len(singles))
    want = {'A': ([9, 2, 2, 2, 2, 2, 2], [], 0), 'B': ([7, 4, 2, 2, 2, 2, 2], [], 0), 'C': ([7, 2, 2, 2, 2, 2, 2], [2], 0), 'D': ([2] * 7, [7], 0)}[kind]
    assert sizes == want and a == lv - 1, (kind, sizes, a)
    half = 1 << (M - 1)
    L5 = np.zeros(half, dtype=bool)
    Lg = np.zeros(half, dtype=bool)
    withcof = False
    for d in C.divisors(n):
        f = C.factor(d)
        if f.get(7, 0) != lv:
            continue
        mk = C.mask_float(B, d)
        if not mk.any():
            continue
        Lg |= mk
        if all(p in (5, 7) for p in f):
            L5 |= mk
        if d != 7 ** lv:
            withcof = True
    c5 = 2 * int(L5.sum())
    cg = 2 * int(Lg.sum())
    assert c5 <= cg <= BOUND[kind], ("REFUTATION of Remark L21' (a) or of Lemma L21", kind, c5, cg, B, n)
    if variant == 0:
        assert c5 == cg == BOUND[kind], ("the bound is not attained in the plain build", kind, c5, cg)
        stat[kind]['plain'] += 1
    s = stat[kind]
    s['n'] += 1
    s['max5'] = max(s['max5'], c5)
    s['maxg'] = max(s['maxg'], cg)
    s['hit5'] += c5 == BOUND[kind]
    s['hitg'] += cg == BOUND[kind]
    s['cof'] += withcof
for k in 'ABCD':
    s = stat[k]
    print("structure %s, bound %d: %d multisets (%d with the powers of 7 alone: |L'| == bound asserted); in every one |L'| <= bound, for cofactors 5^k and for every cofactor prime to 21 in the modulus (asserted); largest |L'| met %d (cofactor a power of 5), %d (any cofactor); bound met %d times; a signing bad at 7^(l')*e'' with e'' > 1 occurred in %d multisets"
          % (NAME[k], BOUND[k], s['n'], s['plain'], s['max5'], s['maxg'], s['hitg'], s['cof']))
print("in this run every set of signings was computed by the FLOATING-POINT evaluation of the sum"); print("seed %d; seconds %.0f" % (seed, time.time() - t0))
