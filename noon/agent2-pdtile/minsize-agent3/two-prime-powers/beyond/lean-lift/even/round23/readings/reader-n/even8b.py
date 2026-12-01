# Z_8L for the box's multiset, one pattern chi, ALL second patterns tau that could gain, all third patterns ups.
# count(chi, tau, ups) = |A u chi.A| + |W| - cc[tau] + gain3, gain3 <= |C2(tau)| <= D2[tau] := sum_e |C1(e) meet tau.C1(e)|.
# To beat 1894188 = 2|A| - 12 with X(chi) = 8 one needs cc[tau] - gain3 < 4, so D2[tau] > cc[tau] - 4.
# usage: even8b.py CHI_ELEMENTS(comma) [CAP]
import re
import sys
import time
import numpy as np
import rncount as rc
import even4 as e4

N = e4.N
SEC = "/home/agent3/pq2/rule-drafts/round-sec38/section-38.as-built.md.txt"
txt = open(SEC).read()
Ls = [[int(x) for x in m.group(1).split(",")] for m in re.finditer(r"\[([0-9, ]+)\]", txt)]
box = [l for l in Ls if len(l) == 23 and max(l) > 19399380][0]
L = 4849845
B = [b % L for b in box]
c = 0
for x in sys.argv[1].split(","):
    c |= 1 << int(x)
CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 400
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
C1 = {d: f & f[ar ^ c] for d, f in sets.items()}
C1 = {d: f for d, f in C1.items() if f.any()}
W = np.zeros(N, dtype=bool)
for f in C1.values():
    W |= f
U2 = A | A[ar ^ c]
cc = e4.crosscorr(W, U2)
D2 = np.zeros(N, dtype=np.int64)
for f in C1.values():
    D2 += e4.autocorr(f)
ALL = N - 1
trivial = {0, c, ALL, ALL ^ c}
need = D2 > cc - 4
for t in trivial:
    need[t] = False
cand = np.flatnonzero(need)
print(f"chi {e4.pat(c)}: |A u chi.A| {int(U2.sum())} |W| {int(W.sum())} (twice less X = {int(U2.sum()) + int(W.sum())}); patterns tau with D2 > cc - 4 (not trivial): {len(cand)}; {time.time() - t0:.0f} s", flush=True)
vals, cnts = np.unique(cc[cand] - D2[cand], return_counts=True)
print("   cc - D2 over them (value: patterns):", [(int(v), int(n)) for v, n in zip(vals, cnts)][:10])
# up to symmetries tau -> tau^c, tau^ALL the multiset is the same or equivalent; no reduction is used here
best = (-1, None)
order = cand[np.argsort((cc - D2)[cand], kind="stable")][:CAP]
done = 0
hist = {}
for t in order:
    t = int(t)
    U3 = U2 | W[ar ^ t]
    C2 = np.zeros(N, dtype=bool)
    for d, f in C1.items():
        C2 |= f & f[ar ^ t]
    c3 = e4.crosscorr(C2, U3)
    u = int(np.argmin(c3))
    tot = int(U3.sum()) + int(C2.sum()) - int(c3[u])
    done += 1
    hist[tot] = hist.get(tot, 0) + 1
    if tot > best[0]:
        best = (tot, (c, t, u))
        print(f"   tau {e4.pat(t)} cc {int(cc[t])} D2 {int(D2[t])} |C2| {int(C2.sum())}: Z_4L {int(U3.sum())}; best ups {e4.pat(u)}: {tot} on Z_8L (short {2 * nb - tot}); {time.time() - t0:.0f} s", flush=True)
print(f"tried {done} of {len(cand)}; counts met on Z_8L (count: patterns tau): {sorted(hist.items(), reverse=True)[:6]}; best {best[0]}; {time.time() - t0:.0f} s")
