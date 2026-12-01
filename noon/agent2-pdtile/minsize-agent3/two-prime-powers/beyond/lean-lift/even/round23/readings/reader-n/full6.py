# All multisets with (i) to (x), by type: is X(chi) >= 8 for every parity pattern chi that is not constant?
# The bad set under (i) to (x) is the core (the sets at the divisors without 17 and 19: fixed by S_3, S_5, S_7, y, T_13,
# two cores, a = |T_13 meet S_7| = 0 or 1) and the sets of 17 (fixed by the seventh element z of T_17) and of 19 (fixed by T_19).
# X(chi) = X0(chi) + 2*e17(z, chi) + 2*e19(T_19, chi) + cross(z, T_19, chi), where
#   X0 = the core's own number (all chi, by transform), e17 = #{eps in the sets of 17 : chi.eps in the core},
#   e19 likewise, cross = #{eps in the sets of 17 and 19 : chi.eps in those sets, at another divisor}  (all terms >= 0;
#   the core and the sets of 17 and 19 are disjoint: asserted for every z and every T_19).
# usage: full6.py SEED a
import itertools
import random
import sys
import time
import numpy as np
import rncount as rc
import rngen
import even4 as e4

N = e4.N
ALL = N - 1
seed, a = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(seed)
L = 4849845
t0 = time.time()
B, n, info = rngen.build(rng, a=a, b=0, s3=1, h=1, t17="any")
S3, S5, S7, y, R, T13 = info["S3"], info["S5"], info["S7"], info["y"], info["R"], info["T13"]
sets = {}
for d in rc.divisors(L):
    s = rc.bad_at(B, d)
    if len(s):
        sets[d] = e4.ind(s)
core = {d: f for d, f in sets.items() if d % 17 and d % 19}
assert sorted(core) == [3, 5, 7, 11, 13, 105, 165, 195, 231, 385] and sorted(set(sets) - set(core)) == [17, 19, 255]
A0 = np.zeros(N, dtype=bool)
for f in core.values():
    A0 |= f
A = A0 | sets[17] | sets[19] | sets[255]
assert int(A.sum()) == 947100 and int(A0.sum()) == 947004
ov = e4.autocorr(A0)
diag = np.zeros(N, dtype=np.int64)
for f in core.values():
    diag += e4.autocorr(f)
both = core[13] & core[385]
assert int(both.sum()) == 4
lab = np.zeros(N, dtype=np.int16)
for i, d in enumerate(sorted(core)):
    lab += core[d].astype(np.int16)
assert int((lab == 2).sum()) == 4 and int(lab.max()) == 2
diag -= e4.autocorr(both)
X0 = ov - diag
inner = np.ones(N, dtype=bool)
inner[0] = inner[ALL] = False
cand = [int(c) for c in np.flatnonzero(inner & (X0 < 8)) if int(c) < (ALL ^ int(c))]
print(f"core a={a}: least X0 {int(X0[inner].min())}; patterns with X0 < 8 up to complement: {len(cand)}; values {sorted(set(int(X0[c]) for c in cand))}; {time.time() - t0:.0f} s", flush=True)


def mask(els):
    m = 0
    for x in els:
        m |= 1 << x
    return m


def n17(z):
    T17 = S3 + S5 + [z]
    f17 = []
    for tri in itertools.combinations(T17, 3):
        m = mask(tri)
        f17 += [m, ALL ^ m]
    f255 = []
    for m in (mask(S5), mask(S3), mask(S3 + S5 + [z])):
        f255 += [m, ALL ^ m]
    return f17, f255


def n19(T):
    out = []
    for pr in itertools.combinations(T, 2):
        m = mask(pr)
        out += [m, ALL ^ m]
    return out


# the formulas against the counter, for the built multiset's own z and T_19
z0 = [x for x in info["T17"] if x not in S3 + S5][0]
f17, f255 = n17(z0)
assert sorted(f17) == [int(x) for x in np.flatnonzero(sets[17])] and sorted(f255) == [int(x) for x in np.flatnonzero(sets[255])]
assert sorted(n19(info["T19"])) == [int(x) for x in np.flatnonzero(sets[19])]
print("the formulas for the sets of 17, 255 and 19 agree with the counter on the built multiset", flush=True)


def exact_X(c, f17, f255, f19):
    # direct: over all signings, with the labels
    full = {17: e4.ind(np.array(f17)), 255: e4.ind(np.array(f255)), 19: e4.ind(np.array(f19))}
    full.update(core)
    ar = np.arange(N, dtype=np.int64) ^ c
    Af = np.zeros(N, dtype=bool)
    for f in full.values():
        Af |= f
    W = np.zeros(N, dtype=bool)
    for f in full.values():
        W |= f & f[ar]
    return int((Af & Af[ar]).sum()) - int(W.sum())


Zs = [x for x in range(23) if x not in S3 + S5]
Ycal = S7 + [y]
free = [x for x in range(23) if x not in S3 and x not in Ycal]
Ts = []
for k3 in (0, 1):
    for kY in (0, 1):
        for c3 in itertools.combinations(S3, k3):
            for cY in itertools.combinations(Ycal, kY):
                for rest in itertools.combinations(free, 5 - k3 - kY):
                    Ts.append(list(c3) + list(cY) + list(rest))
print(f"placements: {len(Zs)} seventh elements of T_17, {len(Ts)} classes T_19 allowed by (x)", flush=True)
N19 = np.array([n19(T) for T in Ts], dtype=np.int64)  # (len(Ts), 20)
N17 = {z: n17(z) for z in Zs}
# disjointness of the core and the further sets
assert not A0[N19].any()
for z in Zs:
    assert not A0[np.array(N17[z][0] + N17[z][1])].any()
checked = 0
worst = None
hist = {}
low = []
for c in cand:
    e19 = A0[N19 ^ c].sum(axis=1)  # (len(Ts),)
    for z in Zs:
        allz = np.array(N17[z][0] + N17[z][1], dtype=np.int64)
        e17 = int(A0[allz ^ c].sum())
        lb = int(X0[c]) + 2 * e17 + 2 * e19
        small = np.flatnonzero(lb < 8)
        for ti in small:
            # exact, with the cross term
            f17, f255 = N17[z]
            s17, s255, s19 = set(f17), set(f255), set(int(x) for x in N19[ti])
            cross = 0
            for e in f17:
                p = e ^ c
                cross += (p in s255) + (p in s19)
            for e in f255:
                p = e ^ c
                cross += (p in s17) + (p in s19)
            for e in s19:
                p = e ^ c
                cross += (p in s17) + (p in s255)
            x = int(lb[ti]) + cross
            low.append((x, c, z, ti))
        m = int(lb.min())
        hist[m] = hist.get(m, 0) + 1
        checked += len(Ts)
xs = [x for x, _, _, _ in low]
print(f"core a={a}: (pattern, z, T_19) triples examined: {checked}; triples whose lower bound X0 + 2 e17 + 2 e19 is below 8: {len(low)}; their exact X: {sorted(set(xs))[:6] if xs else 'none'}; {time.time() - t0:.0f} s", flush=True)
bad = [t for t in low if t[0] < 8]
print(f"core a={a}: triples with exact X < 8: {len(bad)}")
for x, c, z, ti in bad[:10]:
    role = lambda j: ("S3" if j in S3 else "S5" if j in S5 else "S7" if j in S7 else "y" if j == y else "R") + ("*" if j in T13 and j not in S3 + S5 else "")
    print(f"   X {x} (direct count {exact_X(c, N17[z][0], N17[z][1], [int(v) for v in N19[ti]])}): chi moves {[role(j) + ':' + str(j) for j in range(23) if (c >> j) & 1]}; z {role(z)}:{z}; T_19 {[role(j) + ':' + str(j) for j in Ts[ti]]}")
# a direct check of the decomposition on the built multiset
f17, f255 = n17(z0)
f19 = n19(info["T19"])
for c in cand[:3]:
    d = exact_X(c, f17, f255, f19)
    e17 = int(A0[np.array(f17 + f255, dtype=np.int64) ^ c].sum())
    e19 = int(A0[np.array(f19, dtype=np.int64) ^ c].sum())
    print(f"   check on the built multiset: chi {e4.pat(c)}: direct X {d}; X0 {int(X0[c])} + 2*{e17} + 2*{e19} = {int(X0[c]) + 2 * e17 + 2 * e19} (+ cross)")
print(f"roles: S3 {S3} S5 {S5} S7 {S7} y {y} T13 {sorted(T13)}; done {time.time() - t0:.0f} s")
