# Point 4 (e), wider: multisets built with (i) to (viii) and chosen placements (947100, or 947098 by breaking (ix)/(x) once),
# on L = 4849845; all parity patterns chi; where the cap 2|A| - X(chi) is above TARGET, second and third binary digits.
# usage: types5.py SEED COUNT MODE [TARGET]     MODE: ten | j2 | s3 | h2
import random
import sys
import time
import numpy as np
import rncount as rc
import rngen
import even4 as e4

N = e4.N
seed = int(sys.argv[1])
count = int(sys.argv[2])
mode = sys.argv[3]
TARGET = int(sys.argv[4]) if len(sys.argv) > 4 else 1894192
rng = random.Random(seed)
L = 4849845
ar = np.arange(N, dtype=np.int64)
ALL = N - 1
t0 = time.time()


def lift(B, pats):
    out = []
    q = 1 << len(pats)
    for j, b in enumerate(B):
        r = sum(((p >> j) & 1) << i for i, p in enumerate(pats))
        x = b % L
        while x % q != r:
            x += L
        out.append(x)
    return out, q * L


for i in range(count):
    a = rng.choice([0, 1])
    s3 = rng.choice([0, 1])
    h = rng.choice([0, 1])
    if mode == "j2":
        a = 2
    elif mode == "s3":
        s3 = 2
    elif mode == "h2":
        h = 2
    hy = rng.choice([False, True]) if h else False
    t17 = rng.choice(["S7", "y", "R13", "Rnot13"])
    n5 = rng.choice([0, 1, 2, 3, 4])
    B, n, info = rngen.build(rng, a=a, b=0, s3=s3, h=h, hy=hy, t17=t17, n5in19=n5)
    S = lambda k: set(info[k])
    T19 = S("T19")
    desc = (f"a={a} seventh of T17: {t17}{' (in T19)' if info['T17'][-1] in T19 else ''}; T19: {len(T19 & S('S3'))} of S3, {len(T19 & S('S5'))} of S5, "
            f"{len(T19 & S('S7') & S('T13'))} of S7 in T13, {len(T19 & S('S7')) - len(T19 & S('S7') & S('T13'))} of S7 not in T13, {int(info['y'] in T19)} y, "
            f"{len(T19 & S('R') & S('T13'))} of R in T13, {len(T19 & S('R')) - len(T19 & S('R') & S('T13'))} of R not in T13")
    print(f"[{mode} {seed}.{i}] {desc}", flush=True)
    print(f"   roles: S3 {info['S3']} S5 {info['S5']} S7 {info['S7']} y {info['y']} T13 {sorted(info['T13'])} T17 {sorted(info['T17'])} T19 {sorted(info['T19'])}; B = {B}")
    sets = {}
    for d in rc.divisors(L):
        s = rc.bad_at(B, d)
        if len(s):
            sets[d] = e4.ind(s)
    A = np.zeros(N, dtype=bool)
    multi = np.zeros(N, dtype=np.int8)
    for f in sets.values():
        A |= f
        multi += f
    nb = int(A.sum())
    assert nb == info["formula"], (nb, info["formula"])
    assert int(multi.max()) <= 2
    ov = e4.autocorr(A)
    diag = np.zeros(N, dtype=np.int64)
    for f in sets.values():
        diag += e4.autocorr(f)
    ds = sorted(sets)
    dblmask = multi == 2
    npairs = {}
    if dblmask.any():
        for x in range(len(ds)):
            for y in range(x + 1, len(ds)):
                both = sets[ds[x]] & sets[ds[y]]
                if both.any():
                    npairs[(ds[x], ds[y])] = int(both.sum())
                    diag -= e4.autocorr(both)
    X = ov - diag
    inner = np.ones(N, dtype=bool)
    inner[0] = inner[ALL] = False
    xmin = int(X[inner].min())
    ovmin = int(ov[inner].min())
    vals, cnts = np.unique(X[inner], return_counts=True)
    cap = 2 * nb - xmin
    print(f"   RESULT [{mode} {seed}.{i}] bad {nb}; bad at two divisors {npairs}; best lift to 2L {2 * nb - ovmin}; least X {xmin}: at most {cap} on every 2^k L; small X {[(int(v), int(c)) for v, c in zip(vals[:4], cnts[:4])]}; {time.time() - t0:.0f} s", flush=True)
    if cap <= TARGET:
        continue
    cand = np.flatnonzero(inner & (2 * nb - X > TARGET))
    cand = cand[cand < (N >> 1)]
    cand = cand[np.argsort(X[cand], kind="stable")][:4]
    for c in cand:
        c = int(c)
        capc = 2 * nb - int(X[c])
        C1 = {d: f & f[ar ^ c] for d, f in sets.items()}
        C1 = {d: f for d, f in C1.items() if f.any()}
        W = np.zeros(N, dtype=bool)
        for f in C1.values():
            W |= f
        U2 = A | A[ar ^ c]
        assert int(U2.sum()) + int(W.sum()) == capc
        cc = e4.crosscorr(W, U2)
        t = int(np.argmin(cc))
        best2 = capc - int(cc[t])
        print(f"      chi {e4.pat(c)} X {int(X[c])} cap {capc}: best on Z_4L {best2} (tau {e4.pat(t)})", flush=True)
        if best2 > TARGET:
            B4, n4 = lift(B, [c, t])
            print(f"      ABOVE {TARGET} on Z_4L: exact count on Z_{n4}: {rc.count(B4, n4)[0]}: {sorted(B4)}", flush=True)
        D2 = np.zeros(N, dtype=np.int64)
        for f in C1.values():
            D2 += e4.autocorr(f)
        need = D2 > cc - (capc - TARGET)
        for x in (0, c, ALL, ALL ^ c):
            need[x] = False
        c3cand = np.flatnonzero(need)
        c3cand = c3cand[np.argsort((cc - D2)[c3cand], kind="stable")][:60]
        best3 = (-1, None, None)
        for t in c3cand:
            t = int(t)
            U3 = U2 | W[ar ^ t]
            C2 = np.zeros(N, dtype=bool)
            for d, f in C1.items():
                C2 |= f & f[ar ^ t]
            c3 = e4.crosscorr(C2, U3)
            u = int(np.argmin(c3))
            tot = int(U3.sum()) + int(C2.sum()) - int(c3[u])
            if tot > best3[0]:
                best3 = (tot, t, u)
        print(f"      third digit: patterns tau that could pass {TARGET}: {int(need.sum())}, tried {len(c3cand)}; best on Z_8L {best3[0]}; {time.time() - t0:.0f} s", flush=True)
        if best3[0] > TARGET:
            B8, n8 = lift(B, [c, best3[1], best3[2]])
            print(f"      ABOVE {TARGET} on Z_8L: exact count on Z_{n8}: {rc.count(B8, n8)[0]}: {sorted(B8)}", flush=True)
print(f"done {mode} {seed}; {time.time() - t0:.0f} s")
