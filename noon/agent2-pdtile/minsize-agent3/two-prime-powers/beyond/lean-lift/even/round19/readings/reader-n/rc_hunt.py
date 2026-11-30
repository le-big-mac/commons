"""A hunt on twice an odd modulus, after rc_random.py met lifts above 131008: multisets with (i) to (v) and (vii) of T19's
Theorem 2 whose class of seven of 13 does NOT contain S_3 and S_5 (so 65522 or fewer modulo the odd part).
First pass by formulas (the sets of T19's Propositions M1, M2 for this structure: E_3, E_5, E_7, E_357, F_11(empty),
F_11({3,5}), F_13(empty), F_17(empty)) and the transform; every candidate that is printed is then BUILT on Z_255255 and
counted from the definition (rc_lib, exact), and its lift to Z_510510 is counted from the definition too.
Random draws of (X, T_13, T_17) with a greedy walk over single swaps.   usage: rc_hunt.py SEED SECONDS [WANT]"""
import sys, time, random, json, itertools
import numpy as np
import rc_lib as L
import rc_kinds as K

M = 19
seed, secs = int(sys.argv[1]), float(sys.argv[2])
WANT = int(sys.argv[3]) if len(sys.argv) > 3 else 131040
rng = random.Random(seed)
U, S5, S7, F = K.U, K.S5, K.S7, K.F
REST = list(range(6, 19))


def formula_set(X, T13, T17):
    def E(S):
        s = K.ssum(K.comp(S))
        return (K.const(S, 1) & (s == 1)) | (K.const(S, -1) & (s == -1))
    T11 = U + S5 + list(X)
    S11 = K.comp(T11)
    un = E(U) | E(S5) | E(S7) | E(S11) | E(K.comp(T13)) | E(K.comp(T17))
    sF = K.ssum(F)
    sX = K.ssum(list(X))
    for a, b, c in itertools.product((1, -1), repeat=3):
        un |= K.const(U, a) & K.const(S5, b) & K.const(S7, c) & (sF == a + b + c)
        un |= K.const(S11, c) & K.const(U, a) & K.const(S5, b) & (sX == c + a + b)
    return un


def evaluate(X, T13, T17):
    un = formula_set(X, T13, T17)
    cnt = int(un.sum())
    ov = L.overlaps(un)
    ov[0] = ov[K.ALL1] = 1 << 40
    return cnt, int(ov.min()), int(np.argmin(ov))


def build(X, T13, T17):
    res, mods = [], [3, 5, 7, 11, 13, 17]
    for p, big in ((3, K.comp(U)), (5, K.comp(S5)), (7, K.comp(S7)), (11, U + S5 + list(X)), (13, list(T13)), (17, list(T17))):
        others = [j for j in range(M) if j not in big]
        perm = list(range(1, p))
        rng.shuffle(perm)
        r = [0] * M
        for j, v in zip(others, perm):
            r[j] = v
        res.append(r)
    return [K.crt([r[j] for r in res], mods)[0] for j in range(M)]


def verify(X, T13, T17, cnt, least, t):
    n = 255255
    B = build(X, T13, T17)
    mask, per = L.bad_mask(B, n)
    B2 = K.lift(B, n, t)
    m2, p2 = L.bad_mask(B2, 2 * n)
    print(json.dumps({'X': sorted(X), 'T13': sorted(T13), 'T17': sorted(T17), 'by_formulas': [cnt, least, 2 * cnt - least],
                      'B': B, 'count_from_definition': int(mask.sum()), 'formula_set_equals_counted_set':
                      bool(np.array_equal(mask, formula_set(X, T13, T17))), 'pattern': t, 'lift': B2, 'lift_modulus': 2 * n,
                      'lift_count_from_definition': int(m2.sum()), 'divs': {str(d): int(per[d].size) for d in sorted(per)}}))
    sys.stdout.flush()


def neighbour(X, T13, T17):
    X, T13, T17 = list(X), list(T13), list(T17)
    w = rng.random()
    if w < 0.5:
        out = [j for j in range(M) if j not in T13]
        T13[rng.randrange(7)] = rng.choice(out)
        if set(U + S5) <= set(T13):
            return None
    elif w < 0.8:
        out = [j for j in range(M) if j not in T17]
        T17[rng.randrange(3)] = rng.choice(out)
    else:
        out = [j for j in REST if j not in X]
        X[rng.randrange(3)] = rng.choice(out)
    return X, T13, T17


t0 = time.time()
neval = 0
seen = set()
hist = {}
while time.time() - t0 < secs:
    X = rng.sample(REST, 3)
    T13 = rng.sample(range(M), 7)
    if set(U + S5) <= set(T13):
        continue
    T17 = rng.sample(range(M), 3)
    cnt, least, t = evaluate(X, T13, T17)
    neval += 1
    top = 2 * cnt - least
    stale = 0
    while stale < 25 and time.time() - t0 < secs:
        nb = neighbour(X, T13, T17)
        if nb is None:
            continue
        c2, l2, t2 = evaluate(*nb)
        neval += 1
        if 2 * c2 - l2 >= top:
            stale = 0 if 2 * c2 - l2 > top else stale + 1
            X, T13, T17 = nb
            cnt, least, t, top = c2, l2, t2, 2 * c2 - l2
        else:
            stale += 1
        if top >= WANT:
            key = (tuple(sorted(X)), tuple(sorted(T13)), tuple(sorted(T17)))
            if key not in seen and len([k for k in seen if hist.get(k) == top]) < 2:
                seen.add(key)
                hist[key] = top
                verify(X, T13, T17, cnt, least, t)
    hist[('end', neval)] = top
ends = [v for k, v in hist.items() if k[0] == 'end']
print('END: %d evaluations by formulas, %d walks; the walks ended at (value: walks): %s; %.0f s'
      % (neval, len(ends), sorted({v: ends.count(v) for v in set(ends)}.items()), time.time() - t0))
