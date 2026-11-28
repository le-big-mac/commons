"""l2test.py -- Lemma 2 on graphs alone (referee's program): the lex order is a total order; (i) the first maximal
independent set containing T is the greedy completion; (ii) for all T, T' independent with T u T' independent,
j = first(T), first(T') < j, T' not inside U_j: the four vertices x, t, u, v of the statement exist, and a witness
(w, y, y') with y, y' on opposite sides of the symmetric difference.
usage: l2test.py SECONDS SEED"""
import sys, random, time, itertools
from core import *
secs, seed = float(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed)
def test_graph(n, adj):
    ind = indep_table(n, adj)
    mx = lex_order(maximal_sets(n, adj, ind))
    for i in range(len(mx)):
        for j in range(i + 1, len(mx)):
            if lexcmp(mx[i], mx[j]) != -1: return ("order", mx[i], mx[j]), 0
    indep = [T for T in range(1 << n) if ind[T]]
    first = {T: next(j for j, U in enumerate(mx) if T & ~U == 0) for T in indep}
    for T in indep:
        S = T
        for w in range(n):
            if not (T >> w) & 1 and not (adj[w] & S): S |= 1 << w
        if S != mx[first[T]]: return ("greedy", T), 0
    cases = 0
    for T in indep:
        j = first[T]; Uj = mx[j]
        for T2 in indep:
            if first[T2] >= j or (T2 & ~Uj) == 0 or not ind[T | T2]: continue
            cases += 1
            Y = T | T2; out = [w for w in range(n) if not (Y >> w) & 1]
            us = [u for u in out if any((adj[u] >> x) & 1 and u < x for x in bits(T2 & ~T))]
            vs = [v for v in out if any((adj[v] >> t) & 1 and v < t for t in bits(T & ~T2))]
            if not any(u != v for u in us for v in vs): return ("four", T, T2), cases
            ok = False
            for w in out:
                for (side, other) in ((T & ~T2, T2 & ~T), (T2 & ~T, T & ~T2)):
                    if any((adj[w] >> y) & 1 and w < y for y in bits(side)) and any(w < y2 for y2 in bits(other)): ok = True
            if not ok: return ("witness", T, T2), cases
    return None, cases
def graph_from_bits(n, g):
    adj = [0] * n; k = 0
    for a in range(n):
        for b in range(a + 1, n):
            if (g >> k) & 1: adj[a] |= 1 << b; adj[b] |= 1 << a
            k += 1
    return adj
t0 = time.time()
for n in (2, 3, 4, 5, 6):
    ng = nc = nf = 0
    for g in range(1 << (n * (n - 1) // 2)):
        fail, c = test_graph(n, graph_from_bits(n, g)); ng += 1; nc += c
        if fail: nf += 1; print("FAIL", n, g, fail)
    print("every graph on %d vertices: graphs %d ; cases (T, T') %d ; failures %d ; %.0f s" % (n, ng, nc, nf, time.time() - t0), flush=True)
per = (secs - (time.time() - t0)) / 5
for n in (7, 8, 9, 10, 11):
    t1 = time.time(); ng = nc = nf = 0
    while time.time() - t1 < per:
        pr = rng.choice([0.08, 0.15, 0.25, 0.4, 0.6, 0.8])
        adj = [0] * n
        for a in range(n):
            for b in range(a + 1, n):
                if rng.random() < pr: adj[a] |= 1 << b; adj[b] |= 1 << a
        fail, c = test_graph(n, adj); ng += 1; nc += c
        if fail: nf += 1; print("FAIL", n, adj, fail)
    print("random graphs on %d vertices (repetitions possible): graphs %d ; cases (T, T') %d ; failures %d" % (n, ng, nc, nf), flush=True)
