"""Tests of the theorem and of every step of its proof, exact, all signings of each decoration.
usage: test_thm.py exh p a rmin rmax | shaped p seed count rcap | random p a seed count rmax
Checks for each decoration D on Z_(p^a):
 (TH)  K_same(D) < 1 + kappa_p and K_other(D) <= 2^-(p-2)
 (L2)  Lemma 2 of the third text with the true constants of the inner decoration (both lines)
 (I),(II) the two inequalities of the proof with alpha = kappa_p, beta = 2^-(p-2)
 (NM)  P(N) <= prod p0(n_t),  P(M) <= prod(p0+xi) - prod p0,  P(J nonempty) <= prod (p0 + xi)
 (X)   X(B_t) <= xi(n_t) for every top class (Lemma X), z(B_t) <= P_n(0)
"""
import sys, random, time
from itertools import combinations_with_replacement
from fractions import Fraction
from core import K_of, layer, X_z, P, kappa, xi, values
import os
DET = os.environ.get('DET') == '1'

t0 = time.time()
stats = dict(maxPsi=Fraction(0), argPsi=None, psi1=0, psi_gt=0, n=0, fail=0, maxKs=Fraction(0), maxKo=Fraction(0), L2eq=0, Xpos=0, Mpos=0, Jpos=0, par={}, maxI=Fraction(-1), maxX_odd=Fraction(0), maxX_even=Fraction(0), argKs=None)
cacheK = {}
cacheX = {}

def Kc(D, p, a):
    key = (tuple(sorted(D)), p, a)
    if key not in cacheK:
        if len(cacheK) > 200000: cacheK.clear()
        cacheK[key] = K_of(list(key[0]), p, a)
    return cacheK[key]

def Xc(B, p, b):
    key = (tuple(sorted(B)), p, b)
    if key not in cacheX:
        if len(cacheX) > 200000: cacheX.clear()
        cacheX[key] = X_z(list(key[0]), p, b)
    return cacheX[key]

def fail(msg, D, p, a):
    stats['fail'] += 1
    print("FAIL", msg, "p=%d a=%d D=%s" % (p, a, sorted(D)), flush=True)

def check(D, p, a):
    D = [b % p ** a for b in D]
    al = kappa(p); be = Fraction(1, 2 ** (p - 2))
    Ks, Ko = K_of(D, p, a)
    stats['n'] += 1
    if Ks > stats['maxKs']: stats['maxKs'] = Ks; stats['argKs'] = (p, a, sorted(D))
    stats['maxKo'] = max(stats['maxKo'], Ko)
    psi = (Ks - 1) / al + Ko / be          # the quantity Psi of the conjecture in the text (section 7); not a failure if above 1
    if psi > stats['maxPsi']: stats['maxPsi'] = psi; stats['argPsi'] = (p, a, sorted(D))
    if psi == 1: stats['psi1'] += 1
    if psi > 1: stats['psi_gt'] += 1; print("PSI ABOVE ONE", psi, p, a, sorted(D), flush=True)
    if not (Ks < 1 + al): fail("TH same %s" % Ks, D, p, a)
    if not (Ko <= be): fail("TH other %s" % Ko, D, p, a)
    if DET and a >= 1:      # (DET) on E_i the parity of rho_i = (v_(p^i) - v_1)/p does not depend on the signing; P(E_i, rho_i odd) <= 2^-(p-2)
        v1, ex, val = values(D, p, a)
        for i in range(1, a + 1):
            m = ex[:, i]
            if m.any():
                rho = (val[m, i] - v1[m]) // p
                assert ((val[m, i] - v1[m]) % p == 0).all()
                par = rho % 2
                if not (par == par[0]).all(): fail("DET parity at level %d" % i, D, p, a)
                stats['det'] = stats.get('det', 0) + 1
                if par[0] == 1 and Fraction(int(m.sum()), len(m)) > be: fail("DET odd level share", D, p, a)
    if a == 0:
        return
    L = layer(D, p, a)
    Ksp, Kop = Kc(L['Dp'], p, a - 1)
    r1 = L['Ae'] + (Ksp - 1) * L['Z'] + Ksp * L['Ye'] + Kop * L['Yo']
    r2 = L['Ao'] + Kop * (L['Z'] + L['Ye']) + Ksp * L['Yo']
    if not (Ks - 1 <= r1 and Ko <= r2): fail("L2 %s %s %s %s" % (Ks - 1, r1, Ko, r2), D, p, a)
    if Ks - 1 == r1 and Ko == r2: stats['L2eq'] += 1
    I = L['Ae'] + al * L['Z'] + (1 + al) * L['Ye'] + be * L['Yo']
    II = L['Ao'] + be * (L['Z'] + L['Ye']) + (1 + al) * L['Yo']
    if not (I <= al): fail("(I) %s" % I, D, p, a)
    if not (II <= be): fail("(II) %s" % II, D, p, a)
    nt = L['nt']
    if any(nt) and tuple(nt) != (2,) * (p - 1):
        stats['maxI'] = max(stats['maxI'], I / al)
    k = sum(1 for n in nt if n % 2)
    kind = "all even" if k == 0 else ("all odd" if k == p - 1 else ("odd number of odd classes" if k % 2 else "even number of odd classes, mixed"))
    stats['par'][kind] = stats['par'].get(kind, 0) + 1
    pp = Fraction(1); pz = Fraction(1)
    for n in nt:
        pp *= P(n, 0) + xi(n, p); pz *= P(n, 0)
    if not (L['N'] <= pz): fail("N", D, p, a)
    if not (L['M'] <= pp - pz): fail("M", D, p, a)
    if not (L['N'] + L['M'] <= pp): fail("J", D, p, a)
    if L['M'] > 0: stats['Mpos'] += 1
    if L['N'] + L['M'] > 0 and any(nt): stats['Jpos'] += 1
    if a >= 2:
        for t in range(1, p):
            B = [(b - t) // p for b in L['W'] if b % p == t]
            if len(B) >= p and len(B) <= 18:
                X, z = Xc(B, p, a - 1)
                if not (X <= xi(len(B), p)): fail("X %s" % X, B, p, a - 1)
                if not (z <= P(len(B), 0)): fail("z", B, p, a - 1)
                if X > 0:
                    stats['Xpos'] += 1
                    key = 'maxX_odd' if len(B) % 2 else 'maxX_even'
                    stats[key] = max(stats[key], X)

def report(tag):
    print(tag, "decorations %d, failures %d; largest K_same %s = %.9f at %s; largest K_other %s; Lemma 2 with equality in both lines %d; "
          "first layers by parity %s; with P(J nonempty) > 0 and a nonempty first layer %d; with P(M) > 0: %d; top classes with X > 0: %d "
          "(largest X: odd size %s, even size %s); largest left side of (I) over alpha, first layer nonempty and not (2,..,2): %s = %.6f; %.0f s"
          % (stats['n'], stats['fail'], stats['maxKs'], float(stats['maxKs']), stats['argKs'], stats['maxKo'], stats['L2eq'], stats['par'],
             stats['Jpos'], stats['Mpos'], stats['Xpos'], stats['maxX_odd'], stats['maxX_even'], stats['maxI'], float(stats['maxI']), time.time() - t0), flush=True)
    print("   Psi = (K_same - 1)/kappa_p + K_other/2^-(p-2): largest %s = %.6f at %s; equal to 1: %d decorations; above 1: %d; (DET) pairs of a decoration and a level with E_i possible: %d" % (stats['maxPsi'], float(stats['maxPsi']), stats['argPsi'], stats['psi1'], stats['psi_gt'], stats.get('det', 0)), flush=True)

def place(rng, p, a, t, n, how):
    """n elements congruent to t modulo p on Z_(p^a)."""
    L = p ** a
    if n == 0: return []
    if how == 'one':
        x = t + p * rng.randrange(L // p); return [x] * n
    if how == 'rand':
        return [t + p * rng.randrange(L // p) for _ in range(n)]
    if how == 'few':
        xs = [t + p * rng.randrange(L // p) for _ in range(2)]; return [rng.choice(xs) for _ in range(n)]
    if how == 'group':   # full groups t + p*j (j < p), shifted by a multiple of p^2 if there is room; left-overs on one residue
        out = []
        base = t + (p * p * rng.randrange(L // (p * p)) if a >= 3 else 0)
        m = n
        mult = 2 if (n % (2 * p) == 0 and rng.random() < .7) else 1
        while m >= p * mult:
            sh = (rng.randrange(p) * p ** 2) if (a >= 3 and rng.random() < .5) else 0
            out += [(base + p * j + sh * 0) % L for j in range(p) for _ in range(mult)]
            m -= p * mult
        out += [base] * m
        return out
    raise ValueError

def inner(rng, p, a1, cap):
    """an inner decoration on Z_(p^a1) with at most cap elements."""
    L = p ** a1
    if a1 == 0 or cap <= 0:
        return [0] * rng.choice([0, 0, 1, 2]) if cap > 0 else []
    kind = rng.choice(['empty', 'singles', 'pairs', 'rand', 'zeros', 'singles0', 'shaped'])
    if kind == 'empty': return []
    if kind == 'singles' and cap >= p - 1: return list(range(1, p))
    if kind == 'singles0' and cap >= p: return list(range(1, p)) + [0]
    if kind == 'pairs' and cap >= 2 * (p - 1): return [t for t in range(1, p) for _ in range(2)]
    if kind == 'zeros': return [0] * rng.randint(1, min(3, cap))
    if kind == 'shaped' and a1 >= 2: return shaped(rng, p, a1, cap)
    return [rng.randrange(L) for _ in range(rng.randint(1, min(6, cap)))]

def shaped(rng, p, a, cap):
    for _ in range(1000):
        kind = rng.choice(['pairs', 'fours', 'even', 'small', 'oneodd', 'ones', 'bigodd', 'ten', 'twoodd', 'even', 'ten'])
        if kind == 'pairs': nt = [2] * (p - 1)
        elif kind == 'fours': nt = [rng.choice([2, 4]) for _ in range(p - 1)]
        elif kind == 'even': nt = [rng.choice([0, 2, 2, 4, 6]) for _ in range(p - 1)]
        elif kind == 'small': nt = [rng.randint(0, 3) for _ in range(p - 1)]
        elif kind == 'ones': nt = [rng.choice([1, 1, 3]) for _ in range(p - 1)]
        elif kind == 'oneodd':
            nt = [rng.choice([0, 0, 2]) for _ in range(p - 1)]; nt[rng.randrange(p - 1)] = rng.choice([p, p, p + 2])
        elif kind == 'bigodd':
            nt = [0] * (p - 1)
            for t in rng.sample(range(p - 1), 3 if rng.random() < .3 else 1): nt[t] = p
        elif kind == 'twoodd':
            nt = [rng.choice([0, 0, 2]) for _ in range(p - 1)]
            for t in rng.sample(range(p - 1), 2): nt[t] = p
        else:
            nt = [rng.choice([0, 0, 2]) for _ in range(p - 1)]; nt[rng.randrange(p - 1)] = 2 * p
        if sum(nt) <= cap and sum(nt) > 0: break
    else:
        nt = [1] + [0] * (p - 2)
    W = []
    for t in range(1, p):
        n = nt[t - 1]
        how = rng.choice(['group', 'group', 'one'] if n >= p else ['one', 'one', 'rand', 'few'])
        W += place(rng, p, a, t, n, how)
    Dp = inner(rng, p, a - 1, cap - len(W))
    return W + [p * b for b in Dp]

mode = sys.argv[1]
if mode == 'exh':
    p, a, rmin, rmax = map(int, sys.argv[2:6])
    for r in range(rmin, rmax + 1):
        part, parts = (int(sys.argv[6]), int(sys.argv[7])) if len(sys.argv) > 7 else (0, 1)
        for i, D in enumerate(combinations_with_replacement(range(p ** a), r)):
            if i % parts == part: check(list(D), p, a)
        report("exhaustive Z_%d, all multisets of %d..%d elements%s:" % (p ** a, rmin, r, "" if parts == 1 else " (those with index = %d modulo %d in the order of itertools)" % (part, parts)))
elif mode == 'shaped':
    p, seed, count, rcap = map(int, sys.argv[2:6])
    rng = random.Random(seed)
    for k in range(count):
        a = rng.choice([2, 2, 3])
        D = shaped(rng, p, a, rcap)
        check(D, p, a)
        if time.time() - t0 > 780: print("stopped by the clock after", k + 1); break
    report("shaped, p=%d, seed %d, at most %d elements:" % (p, seed, rcap))
elif mode == 'random':
    p, a, seed, count, rmax = map(int, sys.argv[2:7])
    rng = random.Random(seed)
    L = p ** a
    for k in range(count):
        r = rng.randint(2, rmax)
        how = rng.choice(['rand', 'few', 'pairs'])
        if how == 'rand': D = [rng.randrange(L) for _ in range(r)]
        elif how == 'few':
            xs = [rng.randrange(L) for _ in range(rng.randint(2, 5))]; D = [rng.choice(xs) for _ in range(r)]
        else:
            D = [x for x in (rng.randrange(L) for _ in range(r // 2)) for _ in range(2)]
        check(D, p, a)
        if time.time() - t0 > 780: print("stopped by the clock after", k + 1); break
    report("random, Z_%d, seed %d, 2..%d elements:" % (L, seed, rmax))
