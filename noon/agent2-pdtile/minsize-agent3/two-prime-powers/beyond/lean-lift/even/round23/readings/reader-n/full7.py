# Second look: the placements of the classes of 17 and 19 for the kinds with 947098 (K23's Proposition T3 (3)), with a
# program of the reader's own.  For a core a (0, 1 or 2; the signings bad at the divisors without 17, 19: counted exactly on a
# built multiset), every seventh element z of T_17 and every placement of the class(es) of 19 of the kind:
#   how many signings of the sets of 17 and of 19 lie in the core; and for the 20 patterns chi = {s, t} (s in S_3, t in S_5 u S_7)
#   the least of 4 + 2 e17 + 2 e19, e = #{eps in the set, outside the core : chi.eps in the core}.
# usage: full7.py SEED a KIND      KIND: x (allowed by (x)) | s3 | h2 | k331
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
seed, a, kind = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
rng = random.Random(seed)
L = 4849845
t0 = time.time()
B, n, info = rngen.build(rng, a=a, b=0, s3=1, h=1, t17="any")
S3, S5, S7, y, R, T13 = info["S3"], info["S5"], info["S7"], info["y"], info["R"], info["T13"]
A0 = np.zeros(N, dtype=bool)
for d in rc.divisors(L):
    if d % 17 and d % 19:
        s = rc.bad_at(B, d)
        if len(s):
            A0[s] = True
ncore = int(A0.sum())
assert ncore == {0: 947004, 1: 947004, 2: 947002}[a], ncore


def mask(els):
    m = 0
    for x in els:
        m |= 1 << x
    return m


Y = S7 + [y]
free = [x for x in range(23) if x not in S3 and x not in Y]
pats = [mask([s, t]) for s in S3 for t in S5 + S7]
# the sets of 17 (they do not depend on 19)
Zs = [x for x in range(23) if x not in S3 + S5]
e17min = None
meet17 = 0
for z in Zs:
    T17 = S3 + S5 + [z]
    f = []
    for tri in itertools.combinations(T17, 3):
        m = mask(tri)
        f += [m, ALL ^ m]
    for m in (mask(S5), mask(S3), mask(S3 + S5 + [z])):
        f += [m, ALL ^ m]
    f = np.array(f, dtype=np.int64)
    meet17 += int(A0[f].sum())
    for c in pats:
        e = int(A0[f ^ c].sum())
        e17min = e if e17min is None else min(e17min, e)
# the placements of 19
rows = []
if kind in ("x", "s3", "h2"):
    for k3 in (0, 1, 2):
        for kY in (0, 1, 2):
            ok = {"x": k3 <= 1 and kY <= 1, "s3": k3 == 2 and kY <= 1, "h2": k3 <= 1 and kY == 2}[kind]
            if not ok:
                continue
            for c3 in itertools.combinations(S3, k3):
                for cY in itertools.combinations(Y, kY):
                    for rest in itertools.combinations(free, 5 - k3 - kY):
                        T = list(c3) + list(cY) + list(rest)
                        r = []
                        for pr in itertools.combinations(T, 2):
                            m = mask(pr)
                            r += [m, ALL ^ m]
                        rows.append(r)
else:
    els = list(range(23))
    Yset, S3set = set(Y), set(S3)
    for Ta in itertools.combinations(els, 3):
        sa = set(Ta)
        ya = len(sa & Yset)
        s3a = len(sa & S3set)
        rem = [x for x in els if x not in sa and x > Ta[0]]  # unordered pairs of classes: the class with the least element first
        for Tb in itertools.combinations(rem, 3):
            sb = set(Tb)
            if ya * len(sb & Yset) != 0:
                continue
            if s3a == 1 and len(sb & S3set) == 1:
                continue
            r = []
            for x in Ta:
                for w in Tb:
                    m = mask([x, w])
                    r += [m, ALL ^ m]
            rows.append(r)
N19 = np.array(rows, dtype=np.int64)
inside = A0[N19]
meet = inside.sum(axis=1)
vals, cnts = np.unique(meet, return_counts=True)
lb_min = None
for c in pats:
    hit = A0[N19 ^ c] & ~inside
    e19 = hit.sum(axis=1)
    m = 4 + 2 * e17min + 2 * int(e19.min())
    lb_min = m if lb_min is None else min(lb_min, m)
print(f"core a={a} ({ncore} signings), kind {kind}: placements of the class(es) of 19: {len(rows)}; signings of the set of 19 that lie in the core (number: placements): {[(int(v), int(k)) for v, k in zip(vals, cnts)]}; "
      f"signings of the sets of 17 in the core, over all {len(Zs)} seventh elements: {meet17}; least e17 over the 20 patterns and all z: {e17min}; least of 4 + 2 e17 + 2 e19 (least e17, least e19 for each pattern): {lb_min}; {time.time() - t0:.0f} s")
