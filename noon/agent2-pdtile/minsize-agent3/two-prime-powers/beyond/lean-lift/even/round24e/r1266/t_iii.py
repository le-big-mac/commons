"""R1266: Lemma III1266 (through Lemma F12: the set TT of triples) against exact counts.
usage: t_iii.py MODE n COUNT SEED
For multisets X (twelve), Y, Z (six each) on Z_n: |TT| exactly, from the definition: the triples (eta, kappa, lambda) of
signings for which some divisor d = 3^v e (v >= 1, 3 not dividing e) has all three bad at d and not all three bad at e,
and which are not all three of sum 0.  (Signings are grouped by the set of divisors at which they are bad and by
"sum 0 or not"; the triples of groups are gone through.)  ASSERTS |TT| <= 64096 for each triple, and |TT| <= 63776 when the
3-split of X is not (4,4,4).
MODE: tree (X, Y, Z tree-shaped modulo the power of 3, residues modulo the rest from a small pool; half of them pairs),
named (the built triples of the text), climb (from a built triple with 64096: one element moved at a time, kept if |TT|
does not fall by more than 2000)."""
import sys, random
import numpy as np
import lib1266 as L
mode, n, cnt, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(seed)
K = L.v3(n); m3 = 3 ** K; me = n // m3
D = L.divisors(n); idx = {d: t for t, d in enumerate(D)}
PAIRS = [(t, idx[L.e_of(d)]) for t, d in enumerate(D) if d % 3 == 0]
_ok = {}
def ok(w):
    r = _ok.get(w)
    if r is None:
        r = any((w >> t) & 1 and not (w >> te) & 1 for t, te in PAIRS); _ok[w] = r
    return r
S12 = L.sums(12); S6 = L.sums(6)
def groups(B, s):
    Dd, a = L.sig(B, n); assert Dd == D
    key = a * 2 + (s == 0)
    u, c = np.unique(key, return_counts=True)
    return [(int(k) >> 1, bool(int(k) & 1), int(q)) for k, q in zip(u, c) if (int(k) >> 1)]
def tt(X, Y, Z):
    gx, gy, gz = groups(X, S12), groups(Y, S6), groups(Z, S6); t = 0
    for ay, zy, cy in gy:
        for az, zz, cz in gz:
            w = ay & az
            if not w: continue
            for ax, zx, cx in gx:
                if zx and zy and zz: continue
                if ok(ax & w): t += cx * cy * cz
    return t
def gen(m, pool):
    if rng.random() < 0.5:
        t = L.tree(rng, m // 2, K, stay=rng.choice([0.2, 0.4, 0.6])); out = []
        for r in t:
            x = L.crt(r, rng.choice(pool), m3, me); out += [x, x]
        return out
    t = L.tree(rng, m, K, stay=rng.choice([0.2, 0.4, 0.6]), pairs=True)
    return [L.crt(r, rng.choice(pool), m3, me) for r in t]
def lift(B): return [L.crt(b % m3, 0, m3, me) for b in B]
def gen_odd(m, pool):
    t = L.tree(rng, m, K, stay=rng.choice([0.1, 0.3, 0.5]), pairs=False)
    return [L.crt(r, rng.choice(pool), m3, me) for r in t]
def lift5(B, R): return [L.crt(b % m3, r % me, m3, me) for b, r in zip(B, R)]
# built triples with N'(X) of 8 signings (X one full group (4,2,2,2,2) at 5) and split levels of Y, Z below j_X: moduli 243*5*...
LOW = {
 'lowA (X (8,2,2) at 81 with X_8 (4,2,2) at 243, (4,2,2,2,2) at 5; Y (2,2,2) at 3, Z (2,2,2) at 9)': (([0, 0, 0, 0, 81, 81, 162, 162, 27, 27, 54, 54], [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]), [0, 0, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6]),
 'lowB (the same X; Y (2,2,2) at 3, Z (2,2,2) at 243)': (([0, 0, 0, 0, 81, 81, 162, 162, 27, 27, 54, 54], [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]), [0, 0, 1, 1, 2, 2], [0, 0, 81, 81, 162, 162]),
 'lowC (X (4,4,4) at 81, (4,2,2,2,2) at 5; Y (2,2,2) at 3, Z (2,2,2) at 9)': (([0, 0, 0, 0, 27, 27, 27, 27, 54, 54, 54, 54], [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]), [0, 0, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6]),
}
# built triples (residues modulo 81 or 243; lifted to Z_n with residue 0 modulo the rest)
NAMED = {
 'top444 (X (4,4,4) at 3, its fours whole below 81; Y (2,2,2) at 9, Z (2,2,2) at 27)': ([0, 0, 27, 27, 1, 1, 28, 28, 2, 2, 29, 29], [0, 0, 3, 3, 6, 6], [0, 0, 9, 9, 18, 18]),
 'top444b (the fours never part)': ([0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2], [0, 0, 3, 3, 6, 6], [0, 0, 9, 9, 18, 18]),
 'x822 (X (8,2,2) at 3, X_8 (4,2,2) at 9; Y at 27, Z at 81)': ([0, 0, 0, 0, 3, 3, 6, 6, 1, 1, 2, 2], [0, 0, 27, 27, 54, 54], [0, 0, 81, 81, 162, 162]),
 'x822b (X_8 at 81; Y at 9, Z at 27)': ([0, 0, 0, 0, 81, 81, 162, 162, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6], [0, 0, 9, 9, 18, 18]),
 'x642 (X (6,4,2) at 3, X_6 (2,2,2) at 9; Y at 27, Z at 81)': ([0, 0, 3, 3, 6, 6, 1, 1, 1, 1, 2, 2], [0, 0, 27, 27, 54, 54], [0, 0, 81, 81, 162, 162]),
}
best = 0; hist = {}; n444 = 0
def one(X, Y, Z, label=None):
    global best, n444
    t = tt(X, Y, Z); j, sp = L.split(X, n)
    assert t <= 64096, (X, Y, Z, t)
    if sp != (4, 4, 4): assert t <= 63776, (X, Y, Z, t)
    else: n444 += 1
    hist[sp] = max(hist.get(sp, 0), t); best = max(best, t)
    if label: print("   %-90s |TT| = %d (3-split of X: %s)" % (label, t, sp))
    return t
print("Lemma III1266 / Lemma F12, mode %s, Z_%d, seed %d" % (mode, n, seed))
N = 0
if mode == 'named':
    for name, (X, Y, Z) in NAMED.items():
        if max(X + Y + Z) >= m3: continue
        one(lift(X), lift(Y), lift(Z), name); N += 1
    if me % 5 == 0 and K >= 5:
        for name, ((X, R), Y, Z) in LOW.items():
            one(lift5(X, R), lift(Y), lift(Z), name); N += 1
elif mode == 'treeodd':
    for it in range(cnt):
        pool = [rng.randrange(me) for _ in range(rng.choice([1, 2, 3, 5]))] if me > 1 else [0]
        one(gen_odd(12, pool), gen(6, pool), gen(6, pool)); N += 1
elif mode == 'climblow':
    (X, R), Y, Z = LOW[sorted(LOW)[seed % 3]]
    X, Y, Z = lift5(X, R), lift(Y), lift(Z)
    cur = one(X, Y, Z); N += 1
    for it in range(cnt):
        T = [list(X), list(Y), list(Z)]; w = rng.choice([0, 0, 1, 2]); i = rng.randrange(len(T[w]))
        r = rng.random()
        if r < 0.3: T[w][i] = rng.randrange(n)
        elif r < 0.8: T[w][i] = (T[w][i] + rng.choice([1, 2, 3, 4]) * (n // rng.choice([3, 9, 27, 81, 243, 5]))) % n
        else: T[w][i] = T[w][rng.randrange(len(T[w]))]
        t = one(*T); N += 1
        if t >= cur - 1500: X, Y, Z = T; cur = t
elif mode == 'tree':
    for it in range(cnt):
        pool = [rng.randrange(me) for _ in range(rng.choice([1, 2, 3, 5]))] if me > 1 else [0]
        one(gen(12, pool), gen(6, pool), gen(6, pool)); N += 1
elif mode == 'climb':
    X, Y, Z = [lift(B) for B in NAMED['top444 (X (4,4,4) at 3, its fours whole below 81; Y (2,2,2) at 9, Z (2,2,2) at 27)']]
    cur = one(X, Y, Z); N += 1
    for it in range(cnt):
        T = [list(X), list(Y), list(Z)]; w = rng.choice([0, 0, 1, 2]); i = rng.randrange(len(T[w]))
        r = rng.random()
        if r < 0.4: T[w][i] = rng.randrange(n)
        elif r < 0.8: T[w][i] = (T[w][i] + rng.choice([1, 2]) * (n // rng.choice([3, 9, 27] + ([5, 7] if me > 1 else [])) if True else 0)) % n
        else:
            jx = rng.randrange(len(T[w])); T[w][i] = T[w][jx]
        t = one(*T); N += 1
        if t >= cur - 2000: X, Y, Z = T; cur = t
print("   %d triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in %d of them); largest |TT| = %d" % (N, n444, best))
print("   largest |TT| by the 3-split of X: " + ", ".join("%s: %d" % (sp, hist[sp]) for sp in sorted(hist, key=lambda s: (len(s), [-x for x in s]))))
