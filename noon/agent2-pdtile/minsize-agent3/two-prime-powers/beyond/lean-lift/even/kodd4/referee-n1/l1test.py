"""l1test.py -- Lemma 1 (c) term by term on systems: for each j, E_S[lambda_j] (from the system's own law of (flat set, signs))
against E_fam[lambda_j]; and E_S[loss(I)] >= sum_j E_S[lambda_j]; lex order and one random order of the maximal independent sets.
usage: l1test.py SECONDS SEED p1,p2,..."""
import sys, random, time
from fractions import Fraction as Fr
from core import *
secs, seed = float(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed)
primes = [int(x) for x in sys.argv[3].split(",")]; n = len(primes); fw = [f(p) for p in primes]
def law(classes):
    dist = {0: 1}
    for S, m in classes.items():
        bs = bits(S); new = {}; mixed = (1 << m) - 2
        for st, wgt in dist.items():
            for sgn in (1, 2):
                st2 = st
                for v in bs:
                    cur = (st >> (2 * v)) & 3
                    nv = sgn if cur in (0, sgn) else 3
                    st2 = (st2 & ~(3 << (2 * v))) | (nv << (2 * v))
                new[st2] = new.get(st2, 0) + wgt
            if mixed:
                st2 = st
                for v in bs: st2 |= (3 << (2 * v))
                new[st2] = new.get(st2, 0) + wgt * mixed
        dist = new
    tot = sum(classes.values()); out = {}
    for st, wgt in dist.items():
        F = 0; val = []
        for v in range(n):
            c = (st >> (2 * v)) & 3
            if c == 1: F |= 1 << v; val.append(primes[v])
            elif c == 2: F |= 1 << v; val.append(-primes[v])
            else: val.append(0)
        out[(F, tuple(val))] = Fr(wgt, 1 << tot)
    return out
def terms(mx, ind, F, val):
    odd = [T for T in submasks(F) if popc(T) & 1]
    sig = {T: sum(val[v] for v in bits(T)) for T in odd}
    lam = []
    for j in range(len(mx)):
        A = [T for T in odd if T & ~mx[j] == 0]
        Bf = [T for T in A if any(T & ~mx[i] == 0 for i in range(j))]
        lam.append((len(A) - len({sig[T] for T in A})) - (len(Bf) - len({sig[T] for T in Bf})))
    I = [T for T in odd if ind[T]]
    return lam, len(I) - len({sig[T] for T in I})
famlaw = {}
for F in range(1 << n):
    bF = bits(F); pF = Fr(1)
    for v in range(n): pF *= (fw[v] / 2) if (F >> v) & 1 else (1 - fw[v])
    for sv in range(1 << len(bF)):
        val = [0] * n
        for i, v in enumerate(bF): val[v] = primes[v] if (sv >> i) & 1 else -primes[v]
        famlaw[(F, tuple(val))] = pF
cache = {}; t0 = time.time(); nsys = nterm = bad_term = bad_sum = npos = 0; seen = set()
while time.time() - t0 < secs:
    A = [set((v, i) for i in range(p - 1)) for v, p in enumerate(primes)]      # disjoint, then a few merges (sparse sharing graphs)
    for _ in range(rng.randint(1, 3)):
        a, b = rng.sample(range(n), 2)
        x = rng.choice(sorted(A[a]))
        if x in A[b] or not (A[b] - A[a]): continue
        y = rng.choice(sorted(A[b] - A[a])); A[b].remove(y); A[b].add(x)
    cl = classes_of(n, A); key = frozenset(cl.items())
    if key in seen: continue
    seen.add(key)
    adj = [0] * n
    for S in cl:
        for v in bits(S): adj[v] |= S & ~(1 << v)
    if not any(adj): continue
    ind = indep_table(n, adj)
    gk = tuple(adj)
    if gk not in cache:
        mx = lex_order(maximal_sets(n, adj, ind)); rnd = mx[:]; rng.shuffle(rnd)
        fam = []
        for order in (mx, rnd):
            e = [Fr(0)] * len(order)
            for (F, val), p in famlaw.items():
                lam, _ = terms(order, ind, F, val)
                for j, x in enumerate(lam):
                    if x: e[j] += p * x
            fam.append(e)
        cache[gk] = (mx, rnd, fam)
    mx, rnd, fam = cache[gk]
    L = law(cl); nsys += 1
    for order, efam in ((mx, fam[0]), (rnd, fam[1])):
        e = [Fr(0)] * len(order); lossI = Fr(0)
        for (F, val), p in L.items():
            lam, li = terms(order, ind, F, val)
            lossI += p * li
            for j, x in enumerate(lam):
                if x: e[j] += p * x
        for j in range(len(order)):
            nterm += 1
            if e[j] != efam[j]: bad_term += 1
            if e[j] > 0: npos += 1
        if lossI < sum(e): bad_sum += 1
print("primes", primes, ": different systems with a shared element:", nsys, "; sharing graphs:", len(cache), "; terms (system, order, j):", nterm, "; of them positive:", npos,
      "; E_S[lambda_j] differs from E_fam[lambda_j]:", bad_term, "; E_S[loss(I)] < sum of the terms:", bad_sum, "; %.0f s" % (time.time() - t0))
