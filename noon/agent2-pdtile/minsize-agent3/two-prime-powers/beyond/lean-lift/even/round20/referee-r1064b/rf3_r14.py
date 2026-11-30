# Third look: the second footing of Lemma B+ against exact counts, fourteen elements on moduli prime to 3.
# Asserted: (1) T14's Lemma R14 (ii) as used: if a signing is bad at d with 7^l || d and level l of 7 live, no lower level of 7 is live;
# (2) N_7c and N_7x, formed from the definitions in the statement of T14's Lemma N14, are not both non-empty.
import sys, time, random
import numpy as np
import rfcount as rc
secs = float(sys.argv[1]); rng = random.Random(int(sys.argv[2])); t0 = time.time()
def crt(pairs):
    x, M = 0, 1
    for r, m in pairs:
        inv = pow(M, -1, m); x = x + M * (((r - x) * inv) % m); M *= m
    return x % M
def groups(A, p, k):
    g = {}
    for b in A: g.setdefault(b % p ** (k - 1), {}).setdefault(b % p ** k, 0)
    for b in A: g[b % p ** (k - 1)][b % p ** k] += 1
    return [sorted(x.values(), reverse=True) for x in g.values()]
def live(A, p, k): return any(len(x) == p for x in groups(A, p, k))
def all_live(A, d): return all(live(A, p, k) for p, k in rc.factor(d).items())
nm = 0; ntwo = 0; nc = 0; nx = 0; fails = []; nbad_upper = 0
def check(A, m):
    global nm, ntwo, nc, nx
    nm += 1
    bs = rc.bad_sets(A, m); s = rc.subset_sum(14, range(14))
    k7 = 0
    while m % 7 ** (k7 + 1) == 0: k7 += 1
    lv = [k for k in range(1, k7 + 1) if live(A, 7, k)]
    if len(lv) >= 2: ntwo += 1
    N7c = np.zeros(1 << 14, dtype=bool); N7x = N7c.copy()
    for d, b in bs.items():
        f = rc.factor(d)
        if 7 in f:
            l = f[7]
            if live(A, 7, l) and any(k < l for k in lv) and b.any(): fails.append(("R14 (ii): a signing bad at d with a live level of 7 below", A, m, d))
        if d > 1 and max(f) == 7 and all_live(A, d):
            full = [x for x in groups(A, 7, f[7]) if len(x) == 7]
            if len(full) == 2 or (len(full) == 1 and min(full[0]) >= 2): N7c |= b & (s != 0)
            elif len(full) == 1 and min(full[0]) == 1: N7x |= b & (s != 0)
    if N7c.any(): nc += 1
    if N7x.any(): nx += 1
    if N7c.any() and N7x.any(): fails.append(("N_7c and N_7x both non-empty", A, m))
mods = [49, 245, 245, 35, 35, 385, 539, 343, 1715, 175]
while time.time() - t0 < secs:
    m = rng.choice(mods); f = rc.factor(m); k7 = f[7]; rest = m // 7 ** k7
    kind = rng.randrange(5); A7 = []
    if kind == 0 and k7 >= 2:      # two live levels of 7: (8,1^6) or (7,2,1^5) at level 1, a full group at level 2 inside the large class
        cls = list(range(7)); rng.shuffle(cls)
        big = [cls[0] + 7 * t for t in range(7)]
        extra = [cls[0] + 7 * rng.randrange(7)] if rng.random() < 0.5 else [cls[1]]
        A7 = big + extra + [c + 7 * rng.randrange(7) for c in cls[1:]]
    elif kind == 1:                 # seven pairs or (4,2^6)-like or (1^7) twice
        cls = list(range(7)); base = rng.choice([[0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6], [0, 1, 2, 3, 4, 5, 6] * 2])
        A7 = [c + 7 * (rng.randrange(7) if k7 >= 2 and rng.random() < 0.3 else 0) for c in base]
    elif kind == 2:                 # one full group with single elements: (8,1^6), (5,4,1^5), (6,3,1^5), (4,4,2,1^4), (4,3,3,1^4)
        s7 = rng.choice([(8, 1, 1, 1, 1, 1, 1), (5, 4, 1, 1, 1, 1, 1), (6, 3, 1, 1, 1, 1, 1), (4, 4, 2, 1, 1, 1, 1), (4, 3, 3, 1, 1, 1, 1), (6, 2, 2, 1, 1, 1, 1)])
        cls = list(range(7)); rng.shuffle(cls)
        A7 = [c + 7 * (rng.randrange(7) if k7 >= 2 and rng.random() < 0.3 else 0) for c, k in zip(cls, s7) for _ in range(k)]
    else:
        A7 = [rng.randrange(7 ** k7) for _ in range(14)]
    A7 = [a % 7 ** k7 for a in A7]
    if len(A7) != 14: continue
    if rest == 1: A = A7
    else:
        k = rng.randrange(4); c0 = rng.randrange(rest)
        if k == 0: r = [c0] * 14
        elif k == 1: r = [(c0 if A7.count(a) == 1 else rng.randrange(rest)) for a in A7]      # single elements in one class
        elif k == 2: r = [rng.randrange(min(rest, 5)) for _ in range(14)]
        else: r = [rng.randrange(rest) for _ in range(14)]
        A = [crt([(a, 7 ** k7), (b, rest)]) for a, b in zip(A7, r)]
    check(A, m)
    for _ in range(3):
        if time.time() - t0 > secs: break
        A2 = list(A); i = rng.randrange(14); p = rng.choice(list(f))
        A2[i] = (A2[i] + (m // p) * rng.randrange(1, p)) % m
        check(A2, m)
print("multisets of fourteen:", nm, "; with two live levels of 7:", ntwo, "; with N_7c not empty:", nc, "; with N_7x not empty:", nx, "; seconds %.0f" % (time.time() - t0))
print("FAILS:", len(fails))
for x in fails[:10]: print("  FAIL", x)
