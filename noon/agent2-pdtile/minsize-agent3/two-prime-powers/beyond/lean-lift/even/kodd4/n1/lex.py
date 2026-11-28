"""lex.py -- Lemma 2 (the lex order), a statement about graphs alone, tested on ALL pairs of independent sets.
Vertices 0..n-1 in increasing order.  Maximal independent sets in lex order (U before U' if min(U xor U') is in U).
(i)  the first maximal independent set containing an independent T is the greedy completion g(T);
(iii) if T, T' are independent, T u T' is independent, j = first(T) > first(T'), and T' is not inside U_j, then there are
      x in T'-T, t in T-T', u, v outside T u T', u != v, with u~x, u<x, v~t, v<t; hence a witness (w,y,y'):
      w outside T u T', y, y' different elements of T xor T' on OPPOSITE sides, w~y, w<y, w<y'.
usage: lex.py all n | rand n N seed"""
import sys, itertools, random
def run(n, edges):
    adj = [0] * n
    for a, b in edges: adj[a] |= 1 << b; adj[b] |= 1 << a
    indep = [S for S in range(1 << n) if not any(S >> i & 1 and adj[i] & S for i in range(n))]
    iset = set(indep)
    mx = [S for S in indep if not any(not (S >> i & 1) and not (adj[i] & S) for i in range(n))]
    mx.sort(key=lambda U: tuple(0 if U >> i & 1 else 1 for i in range(n)))
    first = {}
    for S in indep:
        for j, U in enumerate(mx):
            if S & ~U == 0: first[S] = j; break
        g = S
        for i in range(n):
            if not g >> i & 1 and not adj[i] & g: g |= 1 << i
        if g != mx[first[S]]: return "greedy", 0
    cases = 0
    for T in indep:
        j = first[T]; U = mx[j]
        for T2 in indep:
            if first[T2] >= j or T2 & ~U == 0 or (T | T2) not in iset: continue
            cases += 1; Y = T | T2
            strong = False
            for x in range(n):
                if not (T2 & ~T) >> x & 1: continue
                for u in range(x):
                    if Y >> u & 1 or not adj[u] >> x & 1: continue
                    for t in range(n):
                        if not (T & ~T2) >> t & 1: continue
                        for v in range(t):
                            if v != u and not Y >> v & 1 and adj[v] >> t & 1: strong = True
            if not strong: return "strong form", cases
            wit = False
            for w in range(n):
                if Y >> w & 1: continue
                for y in range(w + 1, n):
                    if not adj[w] >> y & 1: continue
                    for side, other in ((T & ~T2, T2 & ~T), (T2 & ~T, T & ~T2)):
                        if side >> y & 1 and other >> (w + 1): wit = True
            if not wit: return "witness", cases
    return None, cases
if __name__ == "__main__":
    n = int(sys.argv[2]); pairs = list(itertools.combinations(range(n), 2)); ng = 0; tot = 0; fails = 0; withcases = 0
    if sys.argv[1] == "all": gs = ([pairs[i] for i in range(len(pairs)) if m >> i & 1] for m in range(1 << len(pairs)))
    else:
        rng = random.Random(int(sys.argv[4]))
        gs = ([p for p in pairs if rng.random() < th] for th in (rng.choice([0.1, 0.2, 0.3, 0.5, 0.7]) for _ in range(int(sys.argv[3]))))
    for E in gs:
        bad, c = run(n, E); ng += 1; tot += c; withcases += c > 0
        if bad: fails += 1; print("FAILURE (%s)" % bad, E)
    print("n =", n, sys.argv[1], "; graphs:", ng, "; graphs with a case of (iii):", withcases, "; cases (T, T') of (iii):", tot, "; failures:", fails)
