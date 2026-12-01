# A third binary digit: lifts of the box's multiset (modulo L = 4849845) to Z_8L, for the patterns chi with the least X.
# Bad on Z_8L = A u chi.A u tau.C1 u ups.C2, with C1 = union_e (A_e meet chi.A_e), C2 = union_e (C1(e) meet tau.C1(e)).
# usage: even8.py [CAP_TAU]
import re
import sys
import time
import numpy as np
import rncount as rc
import even4 as e4

N = e4.N
M = 23
SEC = "/home/agent3/pq2/rule-drafts/round-sec38/section-38.as-built.md.txt"
txt = open(SEC).read()
Ls = [[int(x) for x in m.group(1).split(",")] for m in re.finditer(r"\[([0-9, ]+)\]", txt)]
box = [l for l in Ls if len(l) == 23 and max(l) > 19399380][0]
L = 4849845
B = [b % L for b in box]
CAP = int(sys.argv[1]) if len(sys.argv) > 1 else 24
t0 = time.time()
sets = {}
for d in rc.divisors(L):
    s = rc.bad_at(B, d)
    if len(s):
        sets[d] = e4.ind(s)
A = np.zeros(N, dtype=bool)
for f in sets.values():
    A |= f
nb = int(A.sum())
ar = np.arange(N, dtype=np.int64)


def lift8(c, t, u):
    out = []
    for j, b in enumerate(B):
        r8 = ((c >> j) & 1) + 2 * ((t >> j) & 1) + 4 * ((u >> j) & 1)
        x = b
        while x % 8 != r8:
            x += L
        out.append(x)
    return out


chis = [int(x, 2) for x in sys.argv[2:]] if len(sys.argv) > 2 else [(1 << 0) | (1 << 6), (1 << 0) | (1 << 7), (1 << 0) | (1 << 9), (1 << 0) | (1 << 10), (1 << 0) | (1 << 11)]
best = (-1, None)
for c in chis:
    C1 = {d: f & f[ar ^ c] for d, f in sets.items()}
    C1 = {d: f for d, f in C1.items() if f.any()}
    W = np.zeros(N, dtype=bool)
    for f in C1.values():
        W |= f
    U2 = A | A[ar ^ c]
    cc = e4.crosscorr(W, U2)
    base = int(U2.sum()) + int(W.sum())
    vals, cnts = np.unique(cc, return_counts=True)
    print(f"chi {e4.pat(c)}: |A u chi.A| {int(U2.sum())}, |W| {int(W.sum())}; least values of |tau.W meet (A u chi.A)|: {[(int(v), int(n)) for v, n in zip(vals[:5], cnts[:5])]}; {time.time() - t0:.0f} s", flush=True)
    order = np.argsort(cc, kind="stable")[:CAP]
    for t in order:
        t = int(t)
        U3 = U2 | W[ar ^ t]
        C2 = np.zeros(N, dtype=bool)
        for d, f in C1.items():
            C2 |= f & f[ar ^ t]
        if not C2.any():
            print(f"   tau {e4.pat(t)} cc {int(cc[t])}: on Z_4L {int(U3.sum())}; C2 empty", flush=True)
            continue
        c3 = e4.crosscorr(C2, U3)
        u = int(np.argmin(c3))
        tot = int(U3.sum()) + int(C2.sum()) - int(c3[u])
        print(f"   tau {e4.pat(t)} cc {int(cc[t])}: on Z_4L {int(U3.sum())}; |C2| {int(C2.sum())}; best third pattern {e4.pat(u)}: {tot} on Z_8L (short of twice by {2 * nb - tot}); {time.time() - t0:.0f} s", flush=True)
        if tot > best[0]:
            best = (tot, (c, t, u))
print("best on Z_8L:", best[0])
if best[1]:
    B8 = lift8(*best[1])
    total, by_least, by_d, least, _ = rc.count(B8, 8 * L)
    print(f"counted exactly on Z_{8 * L}: {total}; multiset {sorted(B8)}; modulo 8: {[x % 8 for x in B8]}")
    print("   by least divisor:", ", ".join(f"{v} at {d}" for d, v in sorted(by_least.items())))
    for mod in (4 * L, 2 * L, L):
        tt = rc.count([x % mod for x in B8], mod)[0]
        print(f"   modulo {mod}: {tt}")
