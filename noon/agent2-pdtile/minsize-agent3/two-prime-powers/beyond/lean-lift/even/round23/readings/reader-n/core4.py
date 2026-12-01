# The "core" of a multiset built with (i) to (viii): the signings bad at the divisors without 17 and 19 (they depend only on
# S_3, S_5, S_7, y and T_13).  X0(chi) = |A0 meet chi.A0| - |union over core divisors e of (A_e meet chi.A_e)|, all chi.
# Also: how many core signings are bad at a divisor with 17 or 19 as well (for the built multiset).
# usage: core4.py SEED a b
import random, sys, time
import numpy as np
import rncount as rc
import rngen
import even4 as e4
N = e4.N
seed, a, b = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed)
L = 4849845
t0 = time.time()
B, n, info = rngen.build(rng, a=a, b=b, s3=rng.choice([0, 1]), h=0, t17="any")
sets = {}
for d in rc.divisors(L):
    s = rc.bad_at(B, d)
    if len(s):
        sets[d] = e4.ind(s)
core = {d: f for d, f in sets.items() if d % 17 and d % 19}
rest = {d: f for d, f in sets.items() if not (d % 17 and d % 19)}
A0 = np.zeros(N, dtype=bool); multi = np.zeros(N, dtype=np.int8)
for f in core.values():
    A0 |= f; multi += f
R = np.zeros(N, dtype=bool)
for f in rest.values():
    R |= f
print(f"core a={a} b={b}: built multiset has {int((A0 | R).sum())} (formula {info['formula']}); core divisors {sorted(core)}: {int(A0.sum())} signings; other divisors {sorted(rest)}: {int(R.sum())}; core signings also bad at another divisor's set: {int((A0 & R).sum())}; core signings bad at two core divisors: {int((multi == 2).sum())}, at three: {int((multi > 2).sum())}", flush=True)
ov = e4.autocorr(A0)
diag = np.zeros(N, dtype=np.int64)
for f in core.values():
    diag += e4.autocorr(f)
ds = sorted(core)
for x in range(len(ds)):
    for y in range(x + 1, len(ds)):
        both = core[ds[x]] & core[ds[y]]
        if both.any():
            print(f"   divisors {ds[x]} and {ds[y]} share {int(both.sum())}")
            diag -= e4.autocorr(both)
X0 = ov - diag
inner = np.ones(N, dtype=bool); inner[0] = inner[N - 1] = False
vals, cnts = np.unique(X0[inner], return_counts=True)
print(f"core a={a} b={b}: least X0 over the {int(inner.sum())} patterns that are not constant: {int(X0[inner].min())}; least values (value: patterns): {[(int(v), int(c)) for v, c in zip(vals[:6], cnts[:6])]}; {time.time() - t0:.0f} s")
# which patterns: by the roles of the elements they move
roles = {}
for k in ("S3", "S5", "S7"):
    for x in info[k]:
        roles[x] = k
roles[info["y"]] = "y"
for x in info["R"]:
    roles[x] = "R"
T13 = set(info["T13"])
mn = int(X0[inner].min())
kinds = {}
for c in np.flatnonzero(inner & (X0 == mn)):
    c = int(c)
    els = [j for j in range(23) if (c >> j) & 1]
    if len(els) > 11:
        els = [j for j in range(23) if not (c >> j) & 1]
    key = tuple(sorted(roles[j] + ("*" if j in T13 and roles[j] in ("S7", "R") else "") for j in els))
    kinds[key] = kinds.get(key, 0) + 1
print("   the patterns with the least X0, by the roles of the elements on the smaller side (* = in T_13):", sorted(kinds.items(), key=lambda kv: -kv[1])[:12])
