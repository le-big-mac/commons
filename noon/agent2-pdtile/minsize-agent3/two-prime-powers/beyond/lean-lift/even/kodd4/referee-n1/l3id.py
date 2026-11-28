"""l3id.py -- the proof of Lemma 3 step by step, for every signing: (1) the identity loss(2^V) - sum lambda_j = sum #D_j + #E,
with D_j and E as defined in 2.3; (2) the pairs the proof gives to the members of the D_j and of E are pairwise different;
(3) each of them is a bad coinciding pair ((B1) or (B2)); for the pairs from D_j with independent union, (B2).
usage: l3id.py SECONDS SEED w1,w2,...   (random graphs; weights need not be primes)"""
import sys, random, time
from core import *
secs, seed = float(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed)
wts = [int(x) for x in sys.argv[3].split(",")]; n = len(wts)
t0 = time.time(); ng = ns = nid = ndup = nnotbad = npairs = nD = nE = nDfree = 0
while time.time() - t0 < secs:
    pr = rng.choice([0.05, 0.1, 0.2, 0.35, 0.5, 0.7, 0.9]); adj = [0] * n
    for a in range(n):
        for b in range(a + 1, n):
            if rng.random() < pr: adj[a] |= 1 << b; adj[b] |= 1 << a
    if not any(adj): continue
    ind = indep_table(n, adj); mx = lex_order(maximal_sets(n, adj, ind)); k = len(mx); ng += 1
    first = {T: next(j for j in range(k) if T & ~mx[j] == 0) for T in range(1 << n) if ind[T]}
    for F in range(1 << n):
        bF = bits(F); subs = submasks(F); odd = [s for s in subs if popc(s) & 1]
        for sv in range(1 << len(bF)):
            val = {bF[i]: (wts[bF[i]] if (sv >> i) & 1 else -wts[bF[i]]) for i in range(len(bF))}
            sig = {T: sum(val[v] for v in bits(T)) for T in odd}
            if len(set(sig.values())) == len(odd): continue
            ns += 1
            lam = 0; pairs = []
            for j in range(k):
                A = [T for T in odd if T & ~mx[j] == 0]                       # (2^U_j)°
                Bf = [T for T in A if first[T] < j]                          # (2^U_j ∩ I_(j-1))°
                old = [T for T in odd if ind[T] and first[T] < j]            # I_(j-1)°
                lam += (len(A) - len({sig[T] for T in A})) - (len(Bf) - len({sig[T] for T in Bf}))
                vB = {sig[T] for T in Bf}; vold = {sig[T] for T in old}
                for v in sorted({sig[T] for T in A}):
                    if v in vB or v not in vold: continue                    # v in D_j
                    T = next(T for T in A if sig[T] == v); T2 = next(T2 for T2 in old if sig[T2] == v)
                    pairs.append((frozenset((T, T2)), "D")); nD += 1
            I = [T for T in odd if ind[T]]; non = [T for T in odd if not ind[T]]
            vI = {}
            for T in I: vI.setdefault(sig[T], T)
            firstnon = {}
            for T in non:
                if sig[T] in vI: pairs.append((frozenset((T, vI[sig[T]])), "E")); nE += 1
                elif sig[T] in firstnon: pairs.append((frozenset((T, firstnon[sig[T]])), "E")); nE += 1
                else: firstnon[sig[T]] = T
            lhs = (len(odd) - len(set(sig.values()))) - lam
            if lhs != len(pairs): nid += 1
            if len({p for p, _ in pairs}) != len(pairs): ndup += 1
            for p, kind in pairs:
                a, b = tuple(p); npairs += 1
                if sig[a] != sig[b] or a == b: nnotbad += 1; continue
                t = bad_YM(n, adj, ind, a | b, a ^ b)
                if t == 0: nnotbad += 1
                if kind == "D" and ind[a | b]:
                    nDfree += 1
                    if t != 2: nnotbad += 1
print("weights", wts, "; random graphs with an edge (repetitions possible):", ng, "; pairs (graph, signing) with a coincidence:", ns, "; identity fails:", nid,
      "; signings with two equal assigned pairs:", ndup, "; assigned pairs:", npairs, "(from the D_j: %d, of them with independent union: %d ; from E: %d)" % (nD, nDfree, nE), "; assigned pairs that are not bad coinciding pairs:", nnotbad, "; %.0f s" % (time.time() - t0))
