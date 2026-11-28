# Referee's test of Corollary 6 (a), (b), (c), Proposition 7, Proposition 9 and Corollary 4 of kodd3/t/result.md
# on decorations of shape (S11) on moduli that are NOT squarefree (levels above the first), by listing ALL signings.
# Written from the definitions of the texts; nothing of the author's code is used.
# usage: c6_test.py L seed ndec rmax
import sys, random, itertools
from fractions import Fraction as Fr
import numpy as np

L = int(sys.argv[1]); seed = int(sys.argv[2]); NDEC = int(sys.argv[3]); RMAX = int(sys.argv[4])
rng = random.Random(seed)

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p**i for d in ds for i in range(e + 1)]
    return sorted(ds)
def polydiv_exact(num, den):          # integer polynomials, low degree first, den monic
    num = num[:]; q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1]; q[i] = c
        if c:
            for j, dj in enumerate(den): num[i + j] -= c * dj
    assert not any(num)
    return q
PHI = {}
def cyclo(d):
    if d in PHI: return PHI[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d: num = polydiv_exact(num, cyclo(e))
    PHI[d] = num
    return num
POW = {}
def powtab(d):                         # row b: X^b modulo Phi_d, integers
    if d in POW: return POW[d]
    phi = cyclo(d); m = len(phi) - 1
    low = np.array(phi[:m], dtype=np.int64)
    T = np.zeros((d, m), dtype=np.int64)
    v = np.zeros(m, dtype=np.int64); v[0] = 1 if m > 0 else 0
    for b in range(d):
        T[b] = v
        top = v[m - 1]
        v = np.roll(v, 1); v[0] = 0
        if top: v = v - top * low
    POW[d] = T
    return T

fL = factor(L); a3 = fL[3]; Lp = L // 3**a3
PR = sorted(p for p in fL if p >= 5)
f = lambda p: Fr(1, 2**(p - 2))
def NC(Q):
    X = Fr(1); Y = Fr(1)
    for p in Q: X *= 1 + f(p); Y *= 1 - f(p)
    return (3 * X - Y) / 4
def Kfam(Q):                           # Road C, C1 (a): half the expected number of different subset sums, F nonempty
    Q = sorted(Q); tot = Fr(0)
    for k in range(1, len(Q) + 1):
        for F in itertools.combinations(Q, k):
            pr = Fr(1)
            for p in Q: pr *= f(p) if p in F else 1 - f(p)
            sums = {0}
            for p in F: sums |= {s + p for s in sums}
            tot += pr * len(sums)
    return tot / 2

def values_all(elems, signs, mod):
    """for every divisor d of mod: (exists, value) arrays over the signings; elems residues, signs (N x r) of -1, 0, 1"""
    out = {}
    for d in divisors(mod):
        T = powtab(d)
        P = T[[b % d for b in elems]]                     # r x phi(d)
        M = signs @ P
        ex = ~np.any(M[:, 1:] != 0, axis=1) if M.shape[1] > 1 else np.ones(M.shape[0], bool)
        out[d] = (ex, -M[:, 0])
    return out

def gen():
    mode = rng.choice(['disjoint', 'disjoint', 'overlap1', 'rand', 'rand', 'nostruct'])
    r = rng.randint(max(4, max(PR) - 1 if rng.random() < 0.8 else 4), RMAX)
    if mode in ('disjoint', 'overlap1'): r = max(r, min(RMAX, 2 + sum(p - 1 for p in PR) - (1 if mode == 'overlap1' and rng.random() < 0.5 else 0)))
    # residues modulo 3^a
    res3 = [0] * r
    res3[0] = 1 + 3 * rng.randrange(3**(a3 - 1)); res3[1] = 2 + 3 * rng.randrange(3**(a3 - 1))
    for i in range(2, r): res3[i] = 3 * rng.randrange(3**(a3 - 1)) if a3 > 1 else 0
    resp = {}
    used = set()
    for p in PR:
        b = fL[p]; q = p**b
        single = (r >= p - 1) and not (mode == 'nostruct' and rng.random() < 0.6)
        if single:
            j = rng.randrange(b)
            if mode == 'disjoint':
                pool = [i for i in range(2 if rng.random() < 0.8 else 0, r) if i not in used]
                if len(pool) < p - 1: pool = list(range(r))
                idx = rng.sample(pool, p - 1)
            elif mode == 'overlap1':
                pool = [i for i in range(2, r) if i not in used]
                if len(pool) < p - 2: pool = list(range(r)); idx = rng.sample(pool, p - 1)
                else:
                    cand = sorted(used | {0, 1}) if rng.random() < 0.7 else [0, 1]
                    one = rng.choice(cand)
                    idx = rng.sample([i for i in pool if i != one], p - 2) + [one]
            else:
                idx = rng.sample(range(r), p - 1)
            used |= set(idx)
            ts = list(range(1, p)); rng.shuffle(ts)
            rp = [(p**(j + 1) * rng.randrange(q // p**(j + 1))) % q if rng.random() < 0.7 else 0 for _ in range(r)]
            for t, i in zip(ts, idx):
                rp[i] = (t * p**j + p**(j + 1) * rng.randrange(q // p**(j + 1))) % q
        else:
            kind = rng.random()
            if kind < 0.5: rp = [rng.randrange(q) for _ in range(r)]
            else:
                j = rng.randrange(b)
                rp = [(p**j * rng.randrange(q // p**j)) % q for _ in range(r)]
        resp[p] = rp
    elems = []
    for i in range(r):
        x = res3[i]; m = 3**a3
        for p in PR:
            q = p**fL[p]
            while x % q != resp[p][i]: x += m
            m *= q
        elems.append(x % L)
    return elems, mode

def single_structure(elems, p):
    """Road A's definition for D° = D mod L': returns (j, list of the indices of the p-1 singles) or None"""
    b = fL[p]
    for j in range(b):
        if any(x % p**j for x in elems): break
        cl = {}
        for i, x in enumerate(elems):
            c = x % p**(j + 1)
            if c: cl.setdefault(c, []).append(i)
        if len(cl) == p - 1 and all(len(v) == 1 for v in cl.values()):
            return j, sorted(v[0] for v in cl.values())
        if cl: return None
    return None

stats = dict(dec=0, withS=0, c6ab_div=0, c6ab_star_div=0, c6c_vals=0, prop7=0, prop7_eq=0, prop9=0, cor4=0, cor4_eq=0)
kinds = {}; fails = []
import math
t_levels = {}
for it in range(NDEC):
    elems, mode = gen(); r = len(elems)
    N = 1 << r
    signs = (1 - 2 * ((np.arange(N)[:, None] >> np.arange(r)[None, :]) & 1)).astype(np.int64)
    V = values_all(elems, signs, L)
    # K_other by the definition: different values v with v != r (mod 2), over all divisors
    ds = divisors(L); BIG = 10**6
    A = np.stack([np.where(V[d][0] & ((V[d][1] - r) % 2 != 0), V[d][1], BIG) for d in ds], axis=1)
    A.sort(axis=1)
    cnt = (A[:, 0] != BIG).astype(np.int64) + np.sum((A[:, 1:] != A[:, :-1]) & (A[:, 1:] != BIG), axis=1)
    Kother = Fr(int(cnt.sum()), N)
    stats['dec'] += 1
    # structure
    S = {}; 
    for p in PR:
        ss = single_structure([x % Lp for x in elems], p)
        if ss: S[p] = ss
    P_all = PR
    nosingle = [p for p in P_all if p not in S]
    bound4 = NC(P_all) - Fr(1, 4) * sum(f(p) for p in nosingle)
    stats['cor4'] += 1
    if Kother > bound4: fails.append(('Cor4', elems, str(Kother), str(bound4)))
    if Kother == bound4: stats['cor4_eq'] += 1
    key = (mode, tuple(sorted((p, S[p][0]) for p in S)))
    kinds[key] = kinds.get(key, 0) + 1
    if not S: continue
    stats['withS'] += 1
    Sp = sorted(S)
    Sig = {p: set(S[p][1]) for p in Sp}
    flat = {}; esign = {}
    for p in Sp:
        cols = signs[:, S[p][1]]
        flat[p] = np.all(cols == cols[:, :1], axis=1); esign[p] = cols[:, 0]
    flat[3] = signs[:, 0] == signs[:, 1]; esign[3] = signs[:, 0]
    v1 = -signs.sum(axis=1)
    def aligned(T):
        T = [p for p in T]
        return all(not (Sig[p] & Sig[q]) for p in T for q in T if p < q)
    eT = lambda T: math.prod(p**(S[p][0] + 1) for p in T)
    subsets = [T for k in range(1, len(Sp) + 1) for T in itertools.combinations(Sp, k)]
    eTmap = {eT(T): T for T in subsets}
    def Sdiv(e): return e > 1 and all(p in S for p in factor(e))
    # (6)(a),(b) for D° (its values at e | L' are those of D at e)
    for e in divisors(Lp):
        if not Sdiv(e): continue
        ex, val = V[e]
        new = ex.copy()
        for p in factor(e):
            ex2, val2 = V[e // p]
            new &= ~(ex2 & (val2 == val))
        stats['c6ab_div'] += 1
        T = eTmap.get(e)
        if T is not None and aligned(T):
            fl = np.ones(N, bool); pred = v1.copy()
            for p in T: fl &= flat[p]; pred = pred + esign[p] * p
            if not np.array_equal(new, fl) or np.any(val[fl] != pred[fl]): fails.append(('6ab D°', elems, e))
        else:
            if new.any(): fails.append(('6a D° new at a divisor that is no aligned e_T', elems, e))
    # D*: D_0 with b_1, modulo L'' = gcd(L', b_1 - b_2), signing eps on D_0 and -eps_1 on b_1
    Lpp = math.gcd(Lp, elems[0] - elems[1])
    signs_star = signs.copy(); signs_star[:, 0] = -signs[:, 0]; signs_star[:, 1] = 0
    Vs = values_all([x % Lpp for x in elems], signs_star, Lpp)
    v1s = -signs_star.sum(axis=1)
    for e in divisors(Lpp):
        if not Sdiv(e): continue
        ex, val = Vs[e]
        new = ex.copy()
        for p in factor(e):
            ex2, val2 = Vs[e // p]
            new &= ~(ex2 & (val2 == val))
        stats['c6ab_star_div'] += 1
        T = eTmap.get(e)
        if T is not None and aligned(T) and all(0 not in Sig[p] and 1 not in Sig[p] for p in T):
            fl = np.ones(N, bool); pred = v1s.copy()
            for p in T: fl &= flat[p]; pred = pred + esign[p] * p
            if not np.array_equal(new, fl) or np.any(val[fl] != pred[fl]): fails.append(('6ab D*', elems, e))
        else:
            if new.any(): fails.append(('6a D* new at a divisor that should have none', elems, e))
    # every e_T with T aligned and b_1, b_2 outside must divide L'' (the text's claim p^(j+1) | L'')
    for T in subsets:
        if aligned(T) and all(0 not in Sig[p] and 1 not in Sig[p] for p in T) and Lpp % eT(T): fails.append(('e_T does not divide L″', elems, T))
    # (6)(c): values of D at the divisors composed of 3 and S lie in the family's set
    Q3 = [3] + Sp
    fam = []
    for k in range(0, len(Q3) + 1):
        for T in itertools.combinations(Q3, k):
            ok = np.ones(N, bool); val = v1.copy()
            for p in T: ok &= flat[p]; val = val + esign[p] * p
            fam.append((ok, val))
    for d in ds:
        if not all(p == 3 or p in S for p in factor(d)): continue
        ex, val = V[d]
        hit = np.zeros(N, bool)
        for ok, fv in fam: hit |= ok & (fv == val)
        stats['c6c_vals'] += int(ex.sum())
        if np.any(ex & ~hit): fails.append(('6c', elems, d))
    # Proposition 7 and Proposition 9
    Sig3 = dict(Sig); Sig3[3] = {0, 1}
    meet = [(p, q) for p in Q3 for q in Q3 if p < q and Sig3[p] & Sig3[q]]
    rest = NC(P_all) - NC(Sp) - Fr(1, 4) * sum(f(p) for p in nosingle)
    if not meet:
        b7 = Kfam(Q3) + rest; stats['prop7'] += 1
        if Kother > b7: fails.append(('Prop7', elems, str(Kother), str(b7)))
        if Kother == b7: stats['prop7_eq'] += 1
        elif not nosingle: fails.append(('unshared, S = all primes, but K_other is not the family value', elems, str(Kother), str(b7)))
    elif len(meet) == 1:
        p, q = meet[0]
        Kp = Kfam([x for x in Q3 if x != p]); Kq = Kfam([x for x in Q3 if x != q]); K0 = Kfam([x for x in Q3 if x not in (p, q)])
        b9 = Kp + Kq - K0 + rest; stats['prop9'] += 1
        t_levels.setdefault((p, q), [0, 0])
        t_levels[(p, q)][0] += 1
        if Kother == b9: t_levels[(p, q)][1] += 1
        if Kother > b9: fails.append(('Prop9', elems, str(Kother), str(b9)))
print(f"Z_{L} (3^{a3}, L' = {Lp}), seed {seed}: {stats['dec']} decorations of shape (S11) with at most {RMAX} elements, all signings listed")
print("  by kind (generator mode, primes with the single structure and their j):")
for k in sorted(kinds): print("    ", k, kinds[k])
print(f"  Corollary 4's bound checked on {stats['cor4']} decorations (equality in {stats['cor4_eq']})")
print(f"  with a single structure at some prime: {stats['withS']}; (6)(a),(b): {stats['c6ab_div']} pairs (decoration, divisor e of L' composed of S) for D°, {stats['c6ab_star_div']} pairs for D*; (6)(c): {stats['c6c_vals']} pairs (signing, divisor) with a value")
print(f"  Proposition 7 (nothing shared): {stats['prop7']} decorations, equality in {stats['prop7_eq']}; Proposition 9 (exactly one sharing pair): {stats['prop9']} decorations, by pair [count, equality]: {t_levels}")
print(f"  FAILURES: {len(fails)}")
for x in fails[:20]: print("   ", x)
