"""sysn.py -- exact N(S) of random systems (own code) against the bounds of the text:
   N(S) <= W_ind(G) - LB_lex(G)   (Lemma 1 with the lex order)   and   N(S) <= K_fam(V) - (1-C) W_non(G)  (Theorem).
A system: for each prime p of V a set A_p of p-1 elements with independent uniform signs.
P(all p in U flat with signs e) = 2^-(#union of A_p, p in U) if e is constant on every element's primes in U, else 0;
P(exactly F flat, signs e) by inclusion-exclusion over the supersets.  usage: sysn.py primes seconds seed"""
import sys, time, random, itertools
from fractions import Fraction as Fr
from chk import f, prep, zrel, graph_data, analyze, C

def exactN(V, A):
    n = len(V); elems = sorted(set().union(*A)); mem = {x: [i for i in range(n) if x in A[i]] for x in elems}
    edges = [(a, b) for a in range(n) for b in range(a + 1, n) if A[a] & A[b]]
    adj, indep, mx, first = graph_data(V, edges)
    def pall(sg):          # sg: dict index -> sign, the primes required flat with these signs
        k = 0
        for x in elems:
            s = {sg[i] for i in mem[x] if i in sg}
            if len(s) > 1: return Fr(0)
            if s: k += 1
        return Fr(1, 2 ** k)
    cache = {}
    def P(sg_items):
        if sg_items not in cache: cache[sg_items] = pall(dict(sg_items))
        return cache[sg_items]
    total = Fr(0)
    for F in range(1, 1 << n):
        idx = [i for i in range(n) if F >> i & 1]; rest = [i for i in range(n) if not F >> i & 1]
        odd = [T for T in range(1, 1 << n) if T & ~F == 0 and bin(T).count("1") % 2 == 1 and indep[T]]
        for e in itertools.product((1, -1), repeat=len(idx)):
            sg = dict(zip(idx, e))
            nv = len({sum(sg[i] * V[i] for i in idx if T >> i & 1) for T in odd})
            if nv == 0: continue
            pr = Fr(0)
            for m in range(len(rest) + 1):
                for R in itertools.combinations(rest, m):
                    for e2 in itertools.product((1, -1), repeat=m):
                        items = tuple(sorted(list(sg.items()) + list(zip(R, e2))))
                        pr += (-1) ** m * P(items)
            total += pr * nv
    return total, edges

if __name__ == "__main__":
    V = [int(x) for x in sys.argv[1].split(",")]; n = len(V); secs = float(sys.argv[2]); rng = random.Random(int(sys.argv[3]))
    cfgs = prep(V); z = zrel(V)
    fam, _ = exactN(V, [frozenset((i, t) for t in range(V[i] - 1)) for i in range(n)])
    Wall = Fr(0)
    for T in range(1, 1 << n):
        if bin(T).count("1") % 2 == 1:
            w = Fr(1)
            for i in range(n):
                if T >> i & 1: w *= f(V[i])
            Wall += w
    Loss = sum(w0 * (len(subs) - len(set(sums.values()))) for w0, subs, sums, pairs in cfgs)
    assert fam == Wall - Loss, "family: exact N must equal W_all - Loss"
    print("primes", V, "; K_fam =", fam, "= %.12f" % float(fam), "; Loss =", Loss, "(two computations of the family agree)")
    t0 = time.time(); ns = 0; fail1 = 0; fail2 = 0; above = 0; eq1 = 0; graphs = {}
    best = None; minmargin = None; maxshare = 0
    while time.time() - t0 < secs:
        th = rng.choice([0.03, 0.1, 0.3, 0.6, 0.9]); pool = []; A = [None] * n; order = list(range(n)); rng.shuffle(order); c = 0
        for i in order:
            mine = []
            for _ in range(V[i] - 1):
                cand = [x for x in pool if x not in mine]
                if cand and rng.random() < th: mine.append(rng.choice(cand))
                else: mine.append(c); pool.append(c); c += 1
            A[i] = frozenset(mine)
        N, edges = exactN(V, A)
        if not edges: continue
        ns += 1; key = tuple(edges)
        if key not in graphs: graphs[key] = analyze(V, edges, cfgs, z)
        ELHS, ERHS, X, Wnon, ok = graphs[key]
        Wind = Wall - Wnon; LB = Loss - ELHS
        if N > fam: above += 1; print("ABOVE THE FAMILY", A)
        if N > Wind - LB: fail1 += 1; print("LEMMA 1 FAILS", A)
        if N == Wind - LB: eq1 += 1
        if N > fam - (1 - C) * Wnon: fail2 += 1; print("THEOREM FAILS", A)
        cnt = {}
        for i in range(n):
            for x in A[i]: cnt[x] = cnt.get(x, 0) + 1
        maxshare = max(maxshare, max(cnt.values()))
        if Wnon > 0:
            r = (fam - N) / Wnon
            if minmargin is None or r < minmargin[0]: minmargin = (r, [(V[a], V[b]) for a, b in edges])
    print("systems with a shared element:", ns, "; different graphs:", len(graphs), "; an element shared by up to", maxshare, "primes")
    print("above the family:", above, "; N > W_ind - LB_lex:", fail1, "(equal in %d)" % eq1, "; N > K_fam - 0.46*W_non:", fail2)
    if minmargin: print("smallest (K_fam - N)/W_non: %.6f at edges %s" % (float(minmargin[0]), minmargin[1]))
