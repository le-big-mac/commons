# Lemma S7 against exact counts: multisets of seven elements, N, II, III from the definitions (all 128 signings,
# every divisor, integer vectors).  Every clause of the statement is asserted; the largest values by 3-split are kept.
import sys, random, time
import numpy as np
from itertools import combinations_with_replacement
from refcount import *
SEED = int(sys.argv[1]); SECONDS = float(sys.argv[2])
random.seed(SEED)
S = sign_matrix(7).astype(np.int16)
SUMS = S.sum(axis=1)
VT = {}
def table(n):
    if n not in VT:
        VT[n] = [(d, v3(d), np.array([vec_d(d, b) for b in range(n)], dtype=np.int16)) for d in divisors(n)]
    return VT[n]
best = {}
fails = []
count = {}
def check(K, n):
    j, sizes, parts = split(K, n)
    N = np.zeros(128, bool); II = N.copy(); III = N.copy(); bad = N.copy(); low = N.copy()
    for d, v, T in table(n):
        f = ~np.any(S @ T[K], axis=1)
        bad |= f
        if v == 0: N |= f
        if j is None or v < j: low |= f
        elif v == j: II |= f
        else: III |= f
    ok = True
    def A(c, what):
        nonlocal ok
        if not c:
            ok = False; fails.append((what, n, list(K), sizes))
    A(not (low & ~N).any(), "Lemma T: bad below the split level lies in N")
    A(N.sum() <= 8, "N<=8")
    nII, nIII = int(II.sum()), int(III.sum())
    if sizes in ((7,), (6, 1), (4, 2, 1)):
        A(nII == 0 and nIII == 0, "II=III=0")
        A(not (bad & ~N).any(), "bad in N")
    elif sizes == (5, 2):
        A(nII <= 4, "II<=4"); A(not (II & ~N).any(), "II in N"); A(nIII <= 16, "III<=16")
    elif sizes == (4, 3):
        A(nII == 0, "II=0"); A(nIII <= 12, "III<=12")
    elif sizes == (5, 1, 1):
        A(nIII == 0, "III=0"); A(nII <= 20, "II<=20")
        u1, u2 = parts[1][0], parts[2][0]
        for w in (1, -1):
            sel = II & (S[:, u1] == w)
            A((S[sel, u2] == w).all(), "one sign on the single elements")
            A((SUMS[sel] == 3 * w).all(), "sum 3w")
            A(sel.sum() <= 10, "<=10 for each w")
    elif sizes == (3, 3, 1):
        A(nIII == 0, "III=0"); A(nII <= 18, "II<=18")
        u = parts[2][0]
        for w in (1, -1):
            sel = II & (S[:, u] == w)
            A((SUMS[sel] == 3 * w).all(), "sum 3w")
            A(sel.sum() <= 9, "<=9 for each w")
    elif sizes == (3, 2, 2):
        A(nII <= 2, "II<=2"); A(nIII <= 8, "III<=8")
    else:
        A(False, "unknown split")
    A(bad.sum() <= 28, "b(7)=28")
    rec = best.setdefault(sizes, dict(N=(-1,), II=(-1,), III=(-1,), bad=(-1,), notIII=(-1,), NuII=(-1,), II_notN=(-1,)))
    for key, val in (("N", int(N.sum())), ("II", nII), ("III", nIII), ("bad", int(bad.sum())),
                     ("notIII", int((bad & ~III).sum())), ("NuII", int((N | II).sum())), ("II_notN", int((II & ~N).sum()))):
        if val > rec[key][0]:
            rec[key] = (val, n, list(K))
    count[sizes] = count.get(sizes, 0) + 1
    return ok
t0 = time.time()
# built: the 16 of (5,2) (referee's construction) : X = 9*{0,3,6,14,7} on Z_135, a pair {1,1}
check([0, 27, 54, 126, 63, 1, 1], 135)
# 8 of N: on Z_35
check([0, 15, 15+7, 15+14, 21+0, 7+0, 28], 35)
# exhaustive: all multisets of seven containing 0 on Z_9, Z_15, Z_21 (part by time), Z_27 not
nex = {}
for n in (9, 15):
    c = 0
    for rest in combinations_with_replacement(range(n), 6):
        check([0] + list(rest), n); c += 1
    nex[n] = c
print("exhaustive (containing 0):", nex, "seconds", round(time.time() - t0, 1), flush=True)
# structured random: a random 3-tree, residues at the other primes from small palettes
MODS = [27, 81, 243, 45, 135, 405, 63, 189, 105, 315, 945, 225, 675, 147, 441, 525, 735]
nr = 0
def rand_tree(a, r):
    # 3-adic residues modulo 3^a for r elements: at each level, either keep together or split a class
    out = [0] * r
    groups = [list(range(r))]
    for j in range(a):
        newg = []
        for g in groups:
            if len(g) == 1 or random.random() < 0.45:
                newg.append(g); continue
            random.shuffle(g)
            k = random.choice((2, 3)) if len(g) >= 3 else 2
            cuts = sorted(random.sample(range(1, len(g)), k - 1))
            pieces_ = [g[x:y] for x, y in zip([0] + cuts, cuts + [len(g)])]
            digs = random.sample(range(3), k)
            for pc, dg in zip(pieces_, digs):
                for t in pc: out[t] += dg * 3 ** j
                newg.append(pc)
        groups = newg
    return out
def crt(r3, a, rm, m):
    n = 3 ** a * m
    for x in range(r3, n, 3 ** a):
        if x % m == rm: return x
while time.time() - t0 < SECONDS:
    n = random.choice(MODS); a = v3(n); m = n // 3 ** a
    r3 = rand_tree(a, 7)
    mode = random.random()
    if m == 1: rm = [0] * 7
    elif mode < 0.35:
        pal = random.sample(range(m), min(m, random.choice((1, 2, 3))))
        rm = [random.choice(pal) for _ in range(7)]
    elif mode < 0.7:
        # structures at the primes of m: pentagon / heptagon with repeats
        rm = []
        base = list(range(0, m, 1))
        ps = sorted(factor(m))
        res = {p: [random.choice(range(p)) if random.random() < 0.5 else t % p for t in random.sample(range(7), 7)] for p in ps}
        for t in range(7):
            x = 0
            for y in range(m):
                if all(y % p == res[p][t] % p for p in ps): x = y; break
            rm.append(x)
    else:
        rm = [random.randrange(m) for _ in range(7)]
    K = [crt(r3[t], a, rm[t] % m, m) for t in range(7)]
    check(K, n); nr += 1
    # neighbours: move one element by a "digit"
    for _ in range(3):
        K2 = list(K); t = random.randrange(7)
        q = random.choice([p ** e for p, e in factor(n).items()])
        K2[t] = (K2[t] + (n // q) * random.randrange(1, q)) % n
        check(K2, n); nr += 1
print("structured random and neighbours:", nr, "multisets on", MODS, "seconds", round(time.time() - t0, 1))
print("multisets by 3-split:", dict(sorted(count.items())))
print("failures:", len(fails))
for f in fails[:20]: print("  FAIL", f)
for sizes in sorted(best, reverse=True):
    b = best[sizes]
    print(sizes, " ".join("%s=%d" % (k, b[k][0]) for k in b))
    for k in ("N", "II", "III", "bad"):
        print("    largest", k, b[k])
