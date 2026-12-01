# Referee's check of the proof of Statement Z14 in the 3-split (10,2,2), piece by piece, from the definitions:
# the three kinds (1), (2), (3) of signings of Z_0(X), by witnesses d = 3^v e (bad at d, at no divisor of e);
# kind (1) <= 420; kind (2): sums, theta(c) in N'(C_10 u Q) bad at e, injective, <= min(n_Q, n_Q') <= 8;
# kind (3) <= 4 t10, t10 = |(II u III)(C_10) \ F_0(C_10)| <= 38 (36 unless C_10 is (6,2,2));
# the last sentence of T14's Statement N12+ for the twelve elements C_10 u Q and C_10 u Q'.
# usage: z1022.py SEED SECONDS
import sys, time, random, math
import numpy as np
from zz14lib import *

seed = int(sys.argv[1]); budget = float(sys.argv[2])
random.seed(seed)
t0 = time.time()
T14M = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]
fails = []
stat = dict(n=0, Zmax=0, k1=0, k2=0, k3=0, mQ=0, t10=0, nY=0, n12=0, n12sig=0, t10_622=0, t10_other=0, Zmax_not622=0)
bestX = None

def check(X, n):
    j1, sizes, cs = split3(X, n)
    if sizes != (10, 2, 2):
        return None
    X = [X[i] for i in cs[0]] + [X[i] for i in cs[1]] + [X[i] for i in cs[2]]
    masks = allmasks(X, n)
    M = 1 << 14
    k3 = v3(n); n0 = n // 3 ** k3
    idx = np.arange(M)
    s10 = sumsmask(14, range(10)); sq = sumsmask(14, (10, 11)); sq2 = sumsmask(14, (12, 13))
    eq3 = (s10 == sq) & (sq == sq2)
    F0 = masks[1]
    K1 = np.zeros(M, bool); K2 = np.zeros(M, bool); K3 = np.zeros(M, bool); low = np.zeros(M, bool)
    wit2 = {}                                  # e -> signings with a witness of kind (2) at 3^j1 e
    for e in divisors(n0):
        nb = np.zeros(M, bool)
        for g in divisors(e):
            nb |= masks[g]
        nb = ~nb
        for v in range(1, k3 + 1):
            w = masks[3 ** v * e] & nb
            if v < j1:
                low |= w
            elif v == j1:
                K1 |= w & eq3
                K2 |= w & ~eq3
                wit2[e] = w & ~eq3
            else:
                K3 |= w
    Z = zmask(X, n, 0, masks)
    assert not low.any(), ("a witness below the split level", n, X)
    assert ((K1 | K2 | K3) == Z).all()
    k1, k2, k3n, z = int(K1.sum()), int(K2.sum()), int(K3.sum()), int(Z.sum())
    A = X[:12]; A2 = X[:10] + X[12:]
    mA = allmasks(A, n); mA2 = allmasks(A2, n)
    def nprime(m):
        N = np.zeros(1 << 12, bool)
        for e in divisors(n0):
            N |= m[e]
        return N & ~m[1]
    NA = nprime(mA); NA2 = nprime(mA2)
    nQ, nQ2 = int(NA.sum()), int(NA2.sum())
    C10 = X[:10]
    m10 = allmasks(C10, n)
    j2, s10split, _ = split3(C10, n)
    t = np.zeros(1 << 10, bool)
    if j2 is not None:
        for d in m10:
            if v3(d) >= j2:
                t |= m10[d]
    t &= ~m10[1]
    t10 = int(t.sum())
    # kind (2), signing by signing
    c2 = np.nonzero(K2)[0]
    th = (c2 & 1023) | (((~(c2 >> 10)) & 3) << 10)
    th2 = (c2 & 1023) | (((~(c2 >> 12)) & 3) << 10)
    ok = True
    msg = []
    if len(c2):
        if not ((sq[c2] == sq2[c2]) & (sq[c2] != s10[c2])).all(): msg.append("sums in kind (2)")
        if not NA[th].all() or not NA2[th2].all(): msg.append("theta not in N'")
        if len(np.unique(th)) != len(c2) or len(np.unique(th2)) != len(c2): msg.append("theta not injective")
        for e, w in wit2.items():
            cc = np.nonzero(w)[0]
            if len(cc):
                te = (cc & 1023) | (((~(cc >> 10)) & 3) << 10)
                if not mA[e][te].all(): msg.append("theta not bad at e")
    # kind (3): the part on C_10 lies in t, the pairs have opposite signs
    c3 = np.nonzero(K3)[0]
    if len(c3):
        if not t[c3 & 1023].all(): msg.append("kind (3): part on C_10 outside (II u III)(C_10) \\ F_0")
        if not ((sq[c3] == 0) & (sq2[c3] == 0)).all(): msg.append("kind (3): a pair with equal signs")
    if k1 > 420: msg.append("kind (1) > 420")
    if k2 > min(nQ, nQ2): msg.append("kind (2) > m_Q")
    if max(nQ, nQ2) > 8: msg.append("N' of twelve > 8")
    if k3n > 4 * t10: msg.append("kind (3) > 4 t10")
    if t10 > 38 or (t10 > 36 and s10split != (6, 2, 2)): msg.append("Statement 10+")
    if z > 420 + min(nQ, nQ2) + 4 * t10 or z > 580: msg.append("Z above 420 + m_Q + 4 t10 or above 580")
    # N12+ (last sentence) for the two twelves
    for m, N in ((mA, NA), (mA2, NA2)):
        sig = np.nonzero(N)[0]
        es = [e for e in divisors(n0) if e > 1]
        for sgn in sig:
            ds = [e for e in es if m[e][sgn]]
            g = min(ds)
            stat["n12sig"] += 1
            if any(e % g for e in ds): msg.append("N12+: no divisor that divides the others")
    if nQ or nQ2:
        stat["n12"] += 1
    stat["n"] += 1
    for k, v in (("k1", k1), ("k2", k2), ("k3", k3n), ("mQ", min(nQ, nQ2)), ("t10", t10)):
        stat[k] = max(stat[k], v)
    if k2: stat["nY"] += 1
    if s10split == (6, 2, 2):
        stat["t10_622"] = max(stat["t10_622"], t10)
    else:
        stat["t10_other"] = max(stat["t10_other"], t10)
        stat["Zmax_not622"] = max(stat["Zmax_not622"], z)
    global bestX
    if z > stat["Zmax"]:
        stat["Zmax"] = z; bestX = (n, sorted(X), k1, k2, k3n, nQ, nQ2, t10, s10split)
    if msg:
        fails.append((msg, n, X))
        print("FAIL", msg, n, X, flush=True)
    return z, k2

def parts(x, n):
    return [x % (p ** a) for p, a in sorted(factor(n).items())]

def crt(comps, pps, n):
    x = 0
    for r, q in zip(comps, pps):
        m = n // q
        x += r * m * pow(m, -1, q)
    return x % n

MODS = [945, 945, 2835, 2835, 315, 8505, 4725, 6615, 10395, 3465, 4095, 1575, 2205, 135, 405, 135, 405, 1215, 189, 567]
nruns = 0
while time.time() - t0 < budget:
    n = random.choice(MODS)
    f = sorted(factor(n).items()); pps = [p ** a for p, a in f]; k3 = f[0][1]
    r = random.random()
    if r < 0.4 and n % 945 == 0:
        # T14's multiset, carried to Z_n: x -> x * (n/945) if that keeps the 3-tree (factor prime to 3: residues scale)
        sc = n // 945
        vals = sorted(set(T14M))
        base = [(x * sc) % n for x in vals] if sc % 3 else [(x * sc + 1) % n for x in vals]
        comps = [parts(x, n) for x in base]
        cl = None
    else:
        # built: classes modulo 3: C_10 in class 0 (five pairs, or singles), Q, Q' ; C_10 often (6,2,2) at level 2
        comps = []
        pool = [[random.randrange(q) for _ in range(random.choice((2, 3, 5)))] for q in pps]
        deep = random.random() < 0.7 and k3 >= 2
        lay = [0, 0, 0, 1, 2] if deep else [random.randrange(3) for _ in range(5)]
        for a in range(7):
            c = []
            for i, (p, e) in enumerate(f):
                if p == 3:
                    if a < 5:
                        r3 = 0 + (3 * lay[a] if k3 >= 2 else 0) + (9 * random.randrange(3 ** (k3 - 2)) if k3 > 2 else 0)
                    else:
                        r3 = (a - 4) + 3 * random.randrange(3 ** (k3 - 1))
                    c.append(r3)
                else:
                    c.append(random.choice(pool[i]))
            comps.append(c)
    def build(cs):
        B = []
        for c in cs:
            B += [crt(c, pps, n)] * 2
        return B
    res = check(build(comps), n)
    if res is None:
        continue
    cur = res[0] + 40 * res[1]
    steps = 120 if n > 3000 else 250
    for step in range(steps):
        if time.time() - t0 > budget:
            break
        T = 5.0 * (1 - step / steps) + 0.3
        new = [list(c) for c in comps]
        a = random.randrange(7); i = random.randrange(len(f))
        if f[i][0] == 3:
            q = pps[i]
            md = 9 if (k3 >= 2 and random.random() < 0.7) else 3
            new[a][i] = (new[a][i] % md + md * random.randrange(q // md)) % q
        else:
            new[a][i] = new[random.randrange(7)][i] if random.random() < 0.6 else random.randrange(pps[i])
        res = check(build(new), n)
        if res is None:
            continue
        v = res[0] + 40 * res[1]
        if v >= cur or random.random() < math.exp((v - cur) / T):
            comps, cur = new, v
    nruns += 1

print("seed", seed, "runs", nruns, "seconds", round(time.time() - t0))
print("multisets of fourteen with 3-split (10,2,2):", stat["n"], "; failures:", len(fails))
print("largest |Z_0|:", stat["Zmax"], "at", bestX)
print("largest kind (1):", stat["k1"], "(420); kind (2):", stat["k2"], "(8), not empty in", stat["nY"], "multisets; kind (3):", stat["k3"], "(152)")
print("largest m_Q:", stat["mQ"], "; multisets with N' of a twelve not empty:", stat["n12"], "; signings of N' of the twelves held against N12+:", stat["n12sig"])
print("largest t10 with C_10 of 3-split (6,2,2):", stat["t10_622"], "(38); otherwise:", stat["t10_other"], "(36); largest |Z_0| when C_10 is not (6,2,2):", stat["Zmax_not622"], "(572)")
