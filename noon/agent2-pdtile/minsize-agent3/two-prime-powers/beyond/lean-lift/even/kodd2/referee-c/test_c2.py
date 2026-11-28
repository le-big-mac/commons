# Referee's test of C2 (a), (b), (c), of Lemma T / Lemma X as used, and of C4, on decorations of shape (S11)
# on squarefree moduli.  All signings, exact.  usage: test_c2.py <generator> <seed> <seconds>
import sys, time, random
from math import gcd
from fractions import Fraction as Fr
import numpy as np
from ref import *

def crt(res, mods):
    x = 0; M = 1
    for a, m in zip(res, mods):
        # solve x' = x mod M, x' = a mod m
        t = ((a - x) * pow(M, -1, m)) % m
        x += M*t; M *= m
    return x % M

def check(D, L, stats):
    r = len(D)
    assert L % 3 == 0 and L % 9 == 0 or True
    b1 = [b for b in D if b % 3 == 1]; b2 = [b for b in D if b % 3 == 2]
    assert len(b1) == 1 and len(b2) == 1
    D0 = [b for b in D if b % 3 == 0]
    D = [b1[0], b2[0]] + D0            # order: b1, b2, D0
    b1, b2 = b1[0], b2[0]
    Lp = L // 3; Lpp = gcd(Lp, (b1 - b2) % L)
    Q = pf(Lp)
    E = signings(r)
    N = E.shape[0]
    vals = values(D, L, E)
    ks, ko = K(D, L, vals)
    Ubound = U(Q)
    fails = []
    if ko > Ubound: fails.append(("C2(c)", ko, Ubound))
    # D*: elements D0 + [b1] mod L'', signing (eps on D0, -eps_1)
    Dst = [b % Lpp for b in D0] + [b1 % Lpp]
    Est = np.concatenate([E[:, 2:], -E[:, :1]], axis=1)
    vst = values(Dst, Lpp, Est)
    eq12 = E[:, 0] == E[:, 1]
    # Lemma T, divisor by divisor
    for e in divisors(Lp):
        ok, v = vals[3*e]
        if Lpp % e == 0:
            ok2, v2 = vst[e]
            if not (np.array_equal(ok, eq12 & ok2) and np.array_equal(v[ok], v2[ok])): fails.append(("LemmaT", e))
        else:
            if ok.any(): fails.append(("LemmaT-noval", e))
    # the terms
    tot = Fr(1, 2); totmax = Fr(1, 2); bad_gain = Fr(0)
    for e in divisors(Lp):
        if e == 1: continue
        ok, v = vals[e]
        A = Fr(int((new_at(vals, e) & (((v - r) % 2) == 1)).sum()), N)
        B = Fr(0)
        if Lpp % e == 0:
            ok2, v2 = vst[e]
            B = Fr(int((new_at(vst, e) & (((v2 - (r - 1)) % 2) == 0)).sum()), N)
            # Lemma X: if both have a value for some signing, the types agree and e | b1
            if ok.any() and ok2.any():
                stats['X'] += 1
                t1 = set(((v[ok] - r) % 2).tolist()); t2 = set(((v2[ok2] - (r - 1)) % 2).tolist())
                if len(t1) != 1 or t1 != t2 or b1 % e != 0: fails.append(("LemmaX", e))
        pe = pf(e); prod = Fr(1)
        for p in pe: prod *= f(p)
        stats['pairs'] += 1
        if A > 0: stats['Apos'] += 1; stats['Apos%d' % len(pe)] += 1
        if B > 0: stats['Bpos'] += 1; stats['Bpos%d' % len(pe)] += 1
        if A*B != 0: fails.append(("AB", e, A, B))
        if A > prod or B > prod: fails.append(("C2(b)", e, A, B))
        if len(pe) == 2:
            if A > prod/2: fails.append(("C2(b)-two", e, A))
            if A == prod/2: stats['Aeq2'] += 1
            if B == prod: stats['Beq2'] += 1
        if len(pe) == 1:
            p = pe[0]
            n = [sum(1 for b in D if b % p == t) for t in range(p)]
            singles = all(x == 1 for x in n[1:])
            # C4: formula for A_p
            Af = Fr(0)
            if all(x % 2 == 1 for x in n[1:]):
                from math import comb
                for u in range(-min(n[1:]), min(n[1:]) + 1):
                    if u % 2 == 0: continue
                    t = Fr(1)
                    for x in n[1:]:
                        t *= Fr(comb(x, (x + u)//2), 2**x) if (x + u) % 2 == 0 and abs(u) <= x else 0
                    Af += t
            if A != Af: fails.append(("C4-formula", p, A, Af))
            if singles:
                stats['singles'] += 1
                if A != f(p): fails.append(("C4-singles", p, A))
            else:
                if max(A, B/2) > Fr(3, 4)*f(p): fails.append(("C4-3/4", p, A, B))
                if max(A, B/2) == Fr(3, 4)*f(p): stats['eq34'] += 1
                bad_gain += f(p)/4
        tot += A + B/2
    if ko > tot: fails.append(("C2(a)", ko, tot))
    if ko == tot: stats['acc_eq'] += 1
    if ko > Ubound - bad_gain: fails.append(("C4-gain", ko, Ubound, bad_gain))
    if ko == Ubound: stats['U_eq'] += 1
    stats['n'] += 1
    stats['maxr'] = max(stats['maxr'], r)
    key = 'best%d' % L
    if key not in stats or ko > stats[key][0]: stats[key] = (ko, Ubound, sorted(D))
    if Lpp > 1: stats['Lpp>1'] += 1
    if 1 < Lpp < Lp: stats['Lpp_partial'] += 1
    if len(set(D)) < len(D): stats['multi'] += 1
    return ko, fails

def gen_random(rng, L, rmax):
    Lp = L // 3; Q = pf(Lp)
    r0 = rng.randint(0, rmax - 2)
    b1 = 1 + 3*rng.randrange(Lp); b2 = 2 + 3*rng.randrange(Lp)
    mode = rng.randrange(4)
    if mode >= 1:   # b2 = b1 modulo a random part of L'
        part = 1
        for p in Q:
            if rng.random() < 0.7: part *= p
        res = [2] + [b1 % p if part % p == 0 else rng.randrange(p) for p in Q]
        b2 = crt(res, [3] + Q)
    if mode == 3:  # e | b1 as well: b1 = b2 = 0 modulo part
        res1 = [1] + [0 if rng.random() < 0.6 else rng.randrange(p) for p in Q]
        b1 = crt(res1, [3] + Q)
        res2 = [2] + [b1 % p if rng.random() < 0.8 else rng.randrange(p) for p in Q]
        b2 = crt(res2, [3] + Q)
    pool_kind = rng.randrange(4)
    mult3 = [3*x for x in range(Lp)]
    if pool_kind == 0: pool = mult3
    elif pool_kind == 1: pool = rng.sample(mult3, min(len(mult3), rng.randint(1, 4)))   # few residues, repeated
    elif pool_kind == 2:
        p = rng.choice(Q); pool = [x for x in mult3 if x % p == 0] + rng.sample(mult3, min(len(mult3), 3))
    else:
        pool = [crt([0] + [rng.randrange(p) if p == q else 0 for p in Q], [3] + Q) for q in Q for _ in range(q)]
    D0 = [rng.choice(pool) for _ in range(r0)]
    return [b1, b2] + D0

def gen_joint(rng, L, rmax):
    """C4's candidates: exactly one element in each nonzero class modulo each prime of a subset of the primes of L',
    the classes of different primes matched at random onto shared elements (b1, b2 may be among them);
    then at random a few changes (move, double, triple, drop, extra)."""
    Lp = L // 3; Q = pf(Lp)
    use = [p for p in Q if rng.random() < 0.85] or [rng.choice(Q)]
    nel = max(p - 1 for p in use)
    nel = rng.randint(nel, max(nel, min(rmax, sum(p - 1 for p in use) + 2)))
    while True:
        res = [[0]*len(Q) for _ in range(nel)]
        for j, p in enumerate(Q):
            if p not in use: continue
            slots = rng.sample(range(nel), p - 1)
            for t, s in enumerate(slots): res[s][j] = t + 1
        three = [0]*nel
        i1, i2 = rng.sample(range(nel), 2)
        three[i1] = 1; three[i2] = 2
        if rng.random() < 0.6:   # b2 = b1 modulo L' where possible: put them on zero rows if there are any
            zero_rows = [i for i in range(nel) if not any(res[i])]
            if len(zero_rows) >= 2:
                three = [0]*nel; three[zero_rows[0]] = 1; three[zero_rows[1]] = 2
        D = [crt([three[i]] + res[i], [3] + Q) for i in range(nel)]
        break
    k = rng.choice([0, 0, 1, 1, 2, 3])
    for _ in range(k):
        m = rng.randrange(5)
        idx0 = [i for i, b in enumerate(D) if b % 3 == 0]
        if m == 0 and idx0:
            i = rng.choice(idx0); D[i] = 3*rng.randrange(Lp)
        elif m == 1 and idx0 and len(D) < rmax:
            D.append(D[rng.choice(idx0)])
        elif m == 2 and idx0 and len(D) + 1 < rmax:
            b = D[rng.choice(idx0)]; D += [b, b]
        elif m == 3 and idx0 and len(D) > 3:
            D.pop(rng.choice(idx0))
        elif m == 4 and len(D) < rmax:
            D.append(3*rng.randrange(Lp))
    return D

if __name__ == '__main__':
    kind, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(seed)
    from collections import defaultdict
    stats = defaultdict(int)
    t0 = time.time(); allfails = []
    mods = {'random': [(15, 15), (21, 15), (33, 14), (39, 14), (105, 14), (165, 13), (195, 13), (231, 13), (273, 12), (1155, 11), (1365, 11)],
            'joint': [(15, 12), (21, 14), (105, 15), (165, 15), (195, 15), (231, 15), (385*3, 14), (1365, 14), (2145, 14)]}[kind]
    while time.time() - t0 < secs:
        L, rmax = rng.choice(mods)
        D = gen_random(rng, L, rmax) if kind == 'random' else gen_joint(rng, L, rmax)
        if len(D) > rmax: continue
        ko, fails = check(D, L, stats)
        if fails:
            allfails.append((L, D, fails)); print("FAIL", L, D, fails, flush=True)
    print("generator", kind, "seed", seed, "seconds", secs)
    for k in sorted(stats):
        print(" ", k, stats[k] if not k.startswith('best') else (str(stats[k][0]), float(stats[k][0]), 'U=' + str(stats[k][1]), stats[k][2]))
    print("failures:", len(allfails))
