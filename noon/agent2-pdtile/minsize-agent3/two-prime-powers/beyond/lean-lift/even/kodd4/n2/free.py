# Tests on random systems: (C) N(S) <= K_fam; (FREE) N(S) <= N(S with one prime made fresh).
# usage: free.py seed seconds mode     mode: true (sizes p-1) | gen (sizes 1..4, generalised systems)
import sys, time, random
from fractions import Fraction
from nlib import N_exact, K_fam, random_system, free_prime, adjacency, popcount

seed, secs, mode = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = random.Random(seed)
if mode == "true":
    SETS = [[3, 5, 7], [3, 5, 11, 13], [3, 5, 7, 11, 13], [5, 7, 11, 13], [3, 7, 11, 13, 17], [3, 5, 11, 13, 19], [5, 7, 11, 13, 17, 19], [3, 5, 7, 11, 13, 17]]
else:
    SETS = [[3, 5, 11, 13], [3, 5, 7, 11, 13], [5, 7, 11, 13], [3, 5, 7, 11], [3, 7, 11, 13, 17], [3, 5, 11, 13, 19], [5, 7, 11, 13, 17, 19], [3, 5, 7, 9 + 2, 13, 17], [7, 11, 13, 17], [11, 13, 17, 19]]
t0 = time.time()
nsys = cfail = ceq = 0
nfree = ffail = feq = 0
kcache = {}
shown = 0
worstC = None
while time.time() - t0 < secs:
    v = rng.choice(SETS)
    sizes = None if mode == "true" else [rng.choice([1, 1, 2, 2, 3, 4]) for _ in v]
    A = random_system(v, rng, share=rng.choice([0.05, 0.15, 0.3, 0.6, 0.9]), sizes=sizes, maxmult=rng.choice([None, 2, 3]))
    adj = adjacency(A)
    if not any(adj):
        continue
    key = (tuple(v), tuple(sizes) if sizes else None)
    if key not in kcache:
        kcache[key] = K_fam(v, sizes)
    K = kcache[key]
    N = N_exact(v, A)
    nsys += 1
    if N > K:
        cfail += 1
        if shown < 8:
            shown += 1
            print("C-FAIL", v, sizes, [bin(a) for a in A], N, K, float(N - K))
    elif N == K:
        ceq += 1
    for i in range(len(v)):
        if adj[i]:
            B = free_prime(v, A, i)
            NB = N_exact(v, B)
            nfree += 1
            if N > NB:
                ffail += 1
                if shown < 8:
                    shown += 1
                    print("FREE-FAIL", v, sizes, [bin(a) for a in A], "prime", v[i], N, NB, float(N - NB))
            elif N == NB:
                feq += 1
print(f"mode {mode} seed {seed}: systems with a shared element {nsys}; N > K_fam: {cfail}; N = K_fam: {ceq}")
print(f"   freeing one prime that has a neighbour: cases {nfree}; N(S) > N(freed): {ffail}; equal: {feq}")
