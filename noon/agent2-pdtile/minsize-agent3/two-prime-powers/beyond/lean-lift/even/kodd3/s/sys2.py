"""Step (ii), exactly, for 'systems of singles' with shared elements.
A system: for each prime p of a list V a set A_p of p-1 elements of a ground set with independent uniform signs.
p is FLAT if the signs on A_p are equal (to e_p).  p, q are COMPATIBLE if A_p and A_q are disjoint.
N = number of different sums  sum_{p in T} e_p p  over the sets T of flat, pairwise compatible primes with #T odd.
By Theorem 1 every system is the decoration on Z_(prod V) with the elements x = CRT(t_p(x) mod p), and E[N] = K_other of
it (if 3 is in V; checked against the definition by t1.py on small cases and by sysdec.py).
E[N] is computed exactly: P(all p in U flat with signs e) = 2^-(size of the union) if e is constant on shared elements,
else 0; inclusion-exclusion over the supersets gives the law of (flat set, signs).
usage: sys2.py exh p1,p2,..  [cap]   every system on these primes (by the numbers of elements of each membership type)
       sys2.py rand p1,p2,.. seconds seed
Reports the largest E[N] - E[N of the disjoint system (the family)] over the systems with at least one shared element."""
import sys, time, random, itertools
from fractions import Fraction as Fr

def EN(V, A):
    k = len(V); sets = [frozenset(A[p]) for p in V]
    adj = [[bool(sets[a] & sets[b]) for b in range(k)] for a in range(k)]
    cacheN = {}
    def N(U, e):            # U tuple of indices, e tuple of signs
        key = (U, e)
        if key in cacheN: return cacheN[key]
        sums = set()
        m = len(U)
        for mask in range(1, 1 << m):
            if bin(mask).count("1") % 2 == 0: continue
            T = [i for i in range(m) if mask >> i & 1]
            if any(adj[U[a]][U[b]] for a in T for b in T if a < b): continue
            sums.add(sum(e[i] * V[U[i]] for i in T))
        cacheN[key] = len(sums); return len(sums)
    total = Fr(0)
    for m in range(1, k + 1):
        for U in itertools.combinations(range(k), m):
            un = set()
            for i in U: un |= sets[i]
            q = Fr(1, 2**len(un))
            for e in itertools.product((1, -1), repeat=m):
                if any(adj[U[a]][U[b]] and e[a] != e[b] for a in range(m) for b in range(a + 1, m)): continue
                # Moebius: sum over subsets W of U of (-1)^(|U|-|W|) N(W, e|W)
                mob = 0
                for w in range(1, 1 << m):
                    W = tuple(U[i] for i in range(m) if w >> i & 1); eW = tuple(e[i] for i in range(m) if w >> i & 1)
                    mob += (-1)**(m - len(W)) * N(W, eW)
                total += q * mob
    return total

def family(V):
    A = {}; c = 0
    for p in V: A[p] = range(c, c + p - 1); c += p - 1
    return EN(V, A)

def all_systems(V):
    """every system up to renaming the elements: numbers n_M >= 0 of elements with membership set M (nonempty subset of
    V), with sum_{M contains p} n_M = p-1"""
    k = len(V); types = [M for m in range(k, 0, -1) for M in itertools.combinations(range(k), m)]
    need = [p - 1 for p in V]
    def rec(i, left):
        if i == len(types):
            if not any(left): yield []
            return
        M = types[i]; mx = min(left[j] for j in M)
        if len(M) == 1:
            # singletons are forced at the end
            j = M[0]; l2 = list(left); n = l2[j]; l2[j] = 0
            for rest in rec(i + 1, l2): yield [(M, n)] + rest
            return
        for n in range(mx, -1, -1):
            l2 = list(left)
            for j in M: l2[j] -= n
            for rest in rec(i + 1, l2): yield [(M, n)] + rest
    for cfg in rec(0, need):
        A = {p: [] for p in V}; c = 0
        for M, n in cfg:
            for _ in range(n):
                for j in M: A[V[j]].append(c)
                c += 1
        yield cfg, A

if __name__ == "__main__":
    mode = sys.argv[1]; V = [int(x) for x in sys.argv[2].split(",")]
    fam = family(V); print("primes", V, "family (disjoint singles): E[N] =", fam, "=", float(fam))
    best = None; n = 0; above = 0; equal = 0; t0 = time.time()
    if mode == "exh":
        cap = float(sys.argv[3]) if len(sys.argv) > 3 else 600
        complete = True
        for cfg, A in all_systems(V):
            if all(len(M) == 1 or c == 0 for M, c in cfg): continue      # the family itself
            v = EN(V, A); n += 1; d = v - fam
            if d > 0: above += 1; print("ABOVE THE FAMILY:", [(tuple(V[j] for j in M), c) for M, c in cfg if c], v, flush=True)
            if d == 0: equal += 1
            if best is None or d > best[0]: best = (d, [(tuple(V[j] for j in M), c) for M, c in cfg if c])
            if time.time() - t0 > cap: complete = False; break
        print("exhaustive:", "complete" if complete else "STOPPED BY THE CLOCK, not complete")
    else:
        secs = float(sys.argv[3]); rng = random.Random(int(sys.argv[4]))
        while time.time() - t0 < secs:
            th = rng.choice([0.03, 0.1, 0.3, 0.6, 0.9]); pool = []; A = {}; order = V[:]; rng.shuffle(order); c = 0
            for p in order:
                mine = []
                for _ in range(p - 1):
                    cand = [x for x in pool if x not in mine]
                    if cand and rng.random() < th: mine.append(rng.choice(cand))
                    else: mine.append(c); pool.append(c); c += 1
                A[p] = mine
            if c == sum(p - 1 for p in V): continue
            v = EN(V, A); n += 1; d = v - fam
            if d > 0: above += 1; print("ABOVE THE FAMILY:", A, v, flush=True)
            if d == 0: equal += 1
            if best is None or d > best[0]: best = (d, {p: sorted(A[p]) for p in V})
    print("systems with a shared element:", n, "; above the family:", above, "; equal to it:", equal)
    if best: print("largest E[N] - family:", best[0], "=", float(best[0]), "at", best[1])
