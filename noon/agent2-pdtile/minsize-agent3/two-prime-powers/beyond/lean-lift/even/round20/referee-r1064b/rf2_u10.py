# Second look: Statement U10' against exact counts. Ten elements on moduli prime to 3: for every signing of N' the set D of
# the divisors at which it is bad, the set D* of those all of whose levels are live; asserted: D* has exactly one member e0,
# e0 = 5^(i1) or 7^l * 5^(i1) (i1 the first live level of 5; in the second case X is one full group (4,1^6) at level l of 7
# and level i1 of 5 is one full group (6,1,1,1,1)); in the first case level i1 is (2,2,2,2,2) or two full groups (1^5);
# e0 divides every member of D.
import sys, time, random
from math import gcd
import numpy as np
import rfcount as rc
secs = float(sys.argv[1]); rng = random.Random(int(sys.argv[2])); t0 = time.time()
def crt(pairs):
    x, M = 0, 1
    for r, m in pairs:
        inv = pow(M, -1, m); x = x + M * (((r - x) * inv) % m); M *= m
    return x % M
def live(X, p, k):
    groups = {}
    for b in X: groups.setdefault(b % p ** (k - 1), set()).add(b % p ** k)
    return any(len(s) == p for s in groups.values())
def structure(X, p, k):
    groups = {}
    for b in X: groups.setdefault(b % p ** (k - 1), {}).setdefault(b % p ** k, 0)
    for b in X: groups[b % p ** (k - 1)][b % p ** k] += 1
    full = sorted((tuple(sorted(g.values(), reverse=True)) for g in groups.values() if len(g) == p), reverse=True)
    rest = sum(sum(g.values()) for g in groups.values() if len(g) < p)
    return full, rest
def all_live(X, d):
    for p, k in rc.factor(d).items():
        if not live(X, p, k): return False
    return True
fails = []; nmult = 0; nwith = 0; nsig = 0; nmulti = 0; kinds = {}; maxD = 0
def check(X, m):
    global nmult, nwith, nsig, nmulti, maxD
    nmult += 1
    bs = rc.bad_sets(X, m); s = rc.subset_sum(10, range(10))
    u = np.zeros(1024, dtype=bool)
    for d, b in bs.items():
        if d > 1: u |= b
    Np = np.nonzero(u & (s != 0))[0]
    if len(Np) == 0: return
    nwith += 1
    if len(Np) > 2: fails.append(("more than 2 signings in N'", X, m, len(Np)))
    k5 = 0
    while m % 5 ** (k5 + 1) == 0: k5 += 1
    i1 = next((k for k in range(1, k5 + 1) if live(X, 5, k)), None)
    for t in Np:
        nsig += 1
        D = [d for d, b in bs.items() if b[t]]
        Ds = [d for d in D if d > 1 and all_live(X, d)]
        maxD = max(maxD, len(D))
        if len(D) > 1: nmulti += 1
        g = 0
        for d in D: g = gcd(g, d)
        if g not in D: fails.append(("the gcd of D is not in D", X, m, D))
        if len(Ds) != 1: fails.append(("D* does not have exactly one member", X, m, D, Ds)); continue
        e0 = Ds[0]
        if any(d % e0 for d in D): fails.append(("e0 does not divide every member of D", X, m, D, e0))
        f = rc.factor(e0)
        if set(f) == {5}:
            kind = "5^(i1)"
            if f[5] != i1: fails.append(("e0 is a power of 5 other than 5^(i1)", X, m, e0, i1))
            full, rest = structure(X, 5, f[5])
            if not ((full == [(2, 2, 2, 2, 2)] and rest == 0) or (full == [(1, 1, 1, 1, 1), (1, 1, 1, 1, 1)] and rest == 0)): fails.append(("level i1 is neither (2,2,2,2,2) nor two full groups", X, m, full, rest))
            else: kind += " " + str(full)
        elif set(f) == {5, 7}:
            kind = "7^l 5^(i1)"
            if f[5] != i1: fails.append(("the power of 5 in e0 is not 5^(i1)", X, m, e0, i1))
            full7, rest7 = structure(X, 7, f[7]); full5, rest5 = structure(X, 5, f[5])
            if not (full7 == [(4, 1, 1, 1, 1, 1, 1)] and rest7 == 0): fails.append(("level l of 7 is not one full group (4,1^6)", X, m, full7, rest7))
            if not (full5 == [(6, 1, 1, 1, 1)] and rest5 == 0): fails.append(("level i1 of 5 is not one full group (6,1,1,1,1)", X, m, full5, rest5))
        else:
            kind = "other"; fails.append(("e0 of another form", X, m, e0))
        kinds[kind] = kinds.get(kind, 0) + 1
mods = [35, 35, 175, 245, 385, 455, 1225, 5005, 55, 65, 25, 125, 875, 1715, 2695]
while time.time() - t0 < secs:
    m = rng.choice(mods); f = rc.factor(m)
    k5 = f.get(5, 0); k7 = f.get(7, 0)
    kind = rng.randrange(6)
    lev5 = rng.randint(1, k5) if k5 else 0; lev7 = rng.randint(1, k7) if k7 else 0
    base5 = rng.randrange(5 ** (lev5 - 1)) if lev5 else 0; base7 = rng.randrange(7 ** (lev7 - 1)) if lev7 else 0
    def r5(c):  # residue modulo 5^k5 in class c at level lev5, random above
        return (base5 + 5 ** (lev5 - 1) * c + 5 ** lev5 * rng.randrange(5 ** (k5 - lev5))) % 5 ** k5
    def r7(c):
        return (base7 + 7 ** (lev7 - 1) * c + 7 ** lev7 * rng.randrange(7 ** (k7 - lev7))) % 7 ** k7
    others = [p ** k for p, k in f.items() if p not in (5, 7)]
    def rest_res(same):
        return [(0 if same else rng.randrange(min(q, 3)), q) for q in others]
    X = []
    if kind == 0 and k5:      # five pairs in the five classes
        same = rng.random() < 0.5
        for c in range(5):
            a5 = r5(c); a7 = r7(rng.randrange(7)) if k7 else None; rr = rest_res(same)
            for _ in (0, 1):
                parts = [(a5 if rng.random() < 0.8 else r5(c), 5 ** k5)] + ([(a7 if rng.random() < 0.7 else r7(rng.randrange(7)), 7 ** k7)] if k7 else []) + rr
                X.append(crt(parts))
    elif kind == 1 and k5 >= 2 and lev5 >= 2:   # two full groups (1,1,1,1,1) at level lev5
        b2 = (base5 + 5 ** (lev5 - 2) * rng.randrange(1, 5)) % 5 ** (lev5 - 1) if lev5 >= 2 else base5
        for bb in (base5, b2):
            for c in range(5):
                a5 = (bb + 5 ** (lev5 - 1) * c + 5 ** lev5 * rng.randrange(5 ** (k5 - lev5))) % 5 ** k5
                X.append(crt([(a5, 5 ** k5)] + ([(r7(rng.randrange(7)) if rng.random() < 0.5 else 0, 7 ** k7)] if k7 else []) + rest_res(rng.random() < 0.6)))
    elif kind == 2 and k5 and k7:   # (4,1^6) at 7 over (6,1,1,1,1) at 5
        c0 = rng.randrange(5); cls7 = list(range(7)); rng.shuffle(cls7); same = rng.random() < 0.6
        for j in cls7[:6]: X.append(crt([(r5(c0), 5 ** k5), (r7(j), 7 ** k7)] + rest_res(same)))
        for q in range(1, 5): X.append(crt([(r5((c0 + q) % 5), 5 ** k5), (r7(cls7[6]), 7 ** k7)] + rest_res(same)))
    elif kind == 3:
        X = [rng.randrange(m) for _ in range(10)]
    else:
        pal = [rng.randrange(m) for _ in range(rng.randint(3, 6))]
        X = [rng.choice(pal) for _ in range(10)]
    if len(X) != 10: continue
    check(X, m)
    for step in range(6):   # neighbours: one element moved by a multiple of m/p
        if time.time() - t0 > secs: break
        X2 = list(X); i = rng.randrange(10); p = rng.choice(list(f))
        X2[i] = (X2[i] + (m // p) * rng.randrange(1, p)) % m
        check(X2, m)
print("multisets of ten elements:", nmult, "; with N' not empty:", nwith, "; signings of N':", nsig, "; bad at more than one divisor:", nmulti, "(largest number of divisors of one signing:", maxD, ") seconds %.0f" % (time.time() - t0))
print("e0 by kind:", kinds)
print("FAILS:", len(fails))
for x in fails[:15]: print("  FAIL", x)
