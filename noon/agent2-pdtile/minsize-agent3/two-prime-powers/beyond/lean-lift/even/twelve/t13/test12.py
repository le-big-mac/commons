"""Lemma C (twelve elements) and (A7) (seven elements) tested directly.  usage: test12.py MODE SEED SECONDS
All signings with first sign +; "bad at e" from the definition for every divisor e of the modulus that is prime to 3."""
import sys, time, random, json
import numpy as np
from lib13 import *
mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
st = dict(multisets=0, N7_nonempty=0, N5p_nonempty=0, N11_levels=0, max_N7=0, max_N5p=0, with6at7=0, with8at5=0, seven_with6=0, seven_nonempty=0, max_seven=0, both=0, max_Np=0)
def OR(vs, H):
    out = np.zeros(H, bool)
    for v in vs: out |= v
    return out
def analyse(B, n):
    m = len(B); H = 1 << (m - 1)
    divs = [e for e in divisors(n) if e % 3]
    bv = badvecs(B, n, divs); fac = {e: factor(e) for e in divs}
    primes = [q for q in factor(n) if q >= 5]; lv = {q: live(B, n, q) for q in primes}
    N = OR(bv.values(), H)
    Nq = {q: np.zeros(H, bool) for q in (5, 7, 11, 13)}
    for e in divs:
        if e > 1 and all(a in lv[p] for p, a in fac[e].items()): Nq[max(fac[e])] |= bv[e]
    assert (N == (bv[1] | OR(Nq.values(), H))).all(), ('step-down', B, n)
    def has(q, S): return q in lv and any((s, R) == S for i in lv[q] for s, R, _ in lv[q][i])
    if m == 12:
        assert not Nq[11].any() and not Nq[13].any(), ('N_11 of twelve', B, n)
        st['N11_levels'] += (11 in lv and bool(lv[11]))
        N7 = int(Nq[7].sum()); N5p = int((Nq[5] & ~bv[1]).sum())
        six = has(7, ((6, 1, 1, 1, 1, 1, 1), 0)) or has(7, ((4, 3, 1, 1, 1, 1, 1), 0))
        assert N7 <= 3 and (N7 < 3 or six) and (N7 == 3 or N7 <= 2), ('N_7 of twelve', B, n, N7)
        assert N5p <= 4 and (N5p < 4 or has(5, ((4, 2, 2, 2, 2), 0))) and (N5p == 4 or N5p <= 3), ('N_5 of twelve', B, n, N5p)
        st['N7_nonempty'] += N7 > 0; st['N5p_nonempty'] += N5p > 0; st['max_N7'] = max(st['max_N7'], N7); st['max_N5p'] = max(st['max_N5p'], N5p)
        st['with6at7'] += N7 == 3; st['with8at5'] += N5p == 4; st['both'] += (N7 > 0 and N5p > 0)
        st['max_Np'] = max(st['max_Np'], int((N & ~bv[1]).sum()))
    if m == 7:
        P5 = OR((bv[e] for e in divs if set(fac[e]) <= {5}), H); h = int(P5.sum())
        s6 = has(5, ((3, 1, 1, 1, 1), 0))
        assert h <= 3 and (h == 3) == s6 and (s6 or h <= 2), ('(A7)', B, n, h)
        st['seven_with6'] += h == 3; st['seven_nonempty'] += h > 0; st['max_seven'] = max(st['max_seven'], h)
def forced(m, n):
    """a chosen structure at 7 or at 5 (first level), the other primes tree-shaped with heavy classes"""
    f = factor(n); cols = {}
    idx = list(range(m)); rng.shuffle(idx)
    S7 = [((6, 1, 1, 1, 1, 1, 1), 0), ((4, 3, 1, 1, 1, 1, 1), 0), ((4, 1, 1, 1, 1, 1, 1), 2), ((1,) * 7, 5), ((3, 1, 1, 1, 1, 1, 1), 3), ((5, 1, 1, 1, 1, 1, 1), 1), ((3, 3, 1, 1, 1, 1, 1), 1), ((5, 2, 1, 1, 1, 1, 1), 0)]
    S5 = [((4, 2, 2, 2, 2), 0), ((2, 2, 2, 2, 2), 2), ((3, 1, 1, 1, 1), 5), ((1, 1, 1, 1, 1), 7), ((6, 2, 2, 1, 1), 0), ((4, 4, 2, 1, 1), 0)]
    for p in f:
        S = S7 if p == 7 else S5 if p == 5 else None
        if S is None or rng.random() < 0.25 or (p == 5 and 7 in f and rng.random() < 0.5):
            cols[p] = tree_digits(rng, range(m), p, f[p], rng.randint(0, f[p] - 1), 0.6); continue
        s, R = rng.choice(S); a = f[p]; ii = idx[:] if rng.random() < 0.5 else rng.sample(idx, m)
        parts = []; pos = 0
        for r in s: parts.append(ii[pos:pos + r]); pos += r
        out = ii[pos:]; res = {}
        digs = rng.sample(range(p), p)
        if R and a >= 2:
            c0, c1 = rng.sample(range(p), 2)
            for part, dg in zip(parts, digs):
                for i in part: res[i] = c0 + p * dg
            o = tree_digits(rng, out, p, a, 1, 0.7) if rng.random() < 0.6 else {i: 0 for i in out}
            for i in out: res[i] = c1 + o[i]
        else:
            for part, dg in zip(parts + [[i] for i in out], digs + [rng.randrange(p) for _ in out]):
                for i in part: res[i] = dg
        cols[p] = res
    ps = list(f); mods = [p ** f[p] for p in ps]
    return [crt([cols[p][i] for p in ps], mods) for i in range(m)]
def built7(n):
    """twelve elements: a structure with single elements at 7; modulo 5 the single elements of 7 mostly congruent, the others spread"""
    m = 12; f = factor(n); cols = {}
    idx = list(range(m)); rng.shuffle(idx)
    s, R = rng.choice([((6, 1, 1, 1, 1, 1, 1), 0), ((6, 1, 1, 1, 1, 1, 1), 0), ((4, 3, 1, 1, 1, 1, 1), 0), ((4, 1, 1, 1, 1, 1, 1), 2), ((1,) * 7, 5), ((3, 1, 1, 1, 1, 1, 1), 3)])
    parts = []; pos = 0
    for r in s: parts.append(idx[pos:pos + r]); pos += r
    out = idx[pos:]; a = f[7]; res = {}; digs = rng.sample(range(7), 7)
    if R and a >= 2:
        c0, c1 = rng.sample(range(7), 2)
        for part, dg in zip(parts, digs):
            for i in part: res[i] = c0 + 7 * dg
        for i in out: res[i] = c1
    else:
        for part, dg in zip(parts + [[i] for i in out], digs + [rng.randrange(7) for _ in out]):
            for i in part: res[i] = dg
    cols[7] = res
    singles = [p[0] for p in parts if len(p) == 1]; a5 = f[5]; lev = rng.randint(0, a5 - 1); c0 = rng.randrange(5); r5 = {}
    for i in range(m):
        if i in singles and rng.random() < 0.93: dg = c0
        elif i in out: dg = c0 if rng.random() < 0.5 else rng.randrange(5)
        else: dg = c0 if rng.random() < 0.4 else rng.randrange(5)
        r5[i] = dg * 5 ** lev
    cols[5] = r5
    for p in f:
        if p not in (5, 7): cols[p] = tree_digits(rng, range(m), p, f[p], rng.randint(0, f[p] - 1), 0.6)
    ps = list(f); mods = [p ** f[p] for p in ps]
    return [crt([cols[p][i] for p in ps], mods) for i in range(m)]
MOD = {'twelve7': [35, 35, 105, 175, 245, 385, 1155, 525],
       'twelve': [35, 175, 245, 1225, 385, 105, 525, 735, 1155, 25, 125, 5005, 875],
       'twelvetree': [35, 175, 245, 1225, 385, 105, 525, 1155, 25, 125, 5005, 5, 7, 55, 77],
       'seven': [5, 25, 125, 35, 175, 15, 75, 105, 55, 625]}[mode]
t0 = time.time(); bymod = {}
while time.time() - t0 < secs:
    n = rng.choice(MOD)
    if mode == 'twelve': B = forced(12, n)
    elif mode == 'twelve7': B = built7(n)
    elif mode == 'twelvetree': B = random_tree_multiset(rng, 12, n) if rng.random() < 0.7 else [rng.randrange(n) for _ in range(12)]
    else: B = random_tree_multiset(rng, 7, n) if rng.random() < 0.6 else [rng.randrange(n) for _ in range(7)]
    analyse(B, n); st['multisets'] += 1; bymod[n] = bymod.get(n, 0) + 1
st.update(mode=mode, seed=seed, seconds=round(time.time() - t0, 1), failures=0, by_modulus=bymod)
print(json.dumps(st, sort_keys=True))
