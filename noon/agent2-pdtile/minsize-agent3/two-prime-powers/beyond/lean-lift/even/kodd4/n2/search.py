# Search for a system above the family where graph estimates are weakest: heavy sharing, elements in three or more primes,
# edges at 3, large primes close to each other.   usage: search.py seed seconds
import sys, time, random
from nlib import N_exact, K_fam, random_system, adjacency, popcount
seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
SETS = [[3, 5, 11, 13, 17, 19], [3, 11, 13, 17, 19, 23], [3, 5, 7, 11, 13, 17, 19], [3, 17, 19, 23, 29, 31], [3, 5, 13, 17, 19, 23], [3, 5, 7, 11, 13], [3, 5, 11, 13], [3, 7, 11, 13, 17]]
t0 = time.time(); kc = {}
nsys = above = equal = 0; multi3 = 0; edge3 = 0
best = None
bysize = {}
while time.time() - t0 < secs:
    v = rng.choice(SETS)
    A = random_system(v, rng, share=rng.choice([0.03, 0.1, 0.5, 0.8, 0.95]), maxmult=rng.choice([None, None, 2]))
    adj = adjacency(A)
    if not any(adj): continue
    t = tuple(v)
    if t not in kc: kc[t] = K_fam(v)
    N = N_exact(v, A)
    nsys += 1; bysize[len(v)] = bysize.get(len(v), 0) + 1
    allm = 0
    for a in A: allm |= a
    if any(sum(1 for a in A if a >> x & 1) >= 3 for x in range(allm.bit_length())): multi3 += 1
    if adj[0]: edge3 += 1
    d = N - kc[t]
    if d > 0:
        above += 1; print("ABOVE THE FAMILY", v, [bin(a) for a in A], N, kc[t])
    elif d == 0: equal += 1
    rel = d / kc[t]
    if best is None or rel > best[0]: best = (rel, v, [bin(a) for a in A], d)
print(f"seed {seed}, {secs} s: systems with a shared element {nsys} (by number of primes {sorted(bysize.items())}; with an element in three or more primes {multi3}; with an edge at 3: {edge3}); above the family: {above}; equal: {equal}")
print("   nearest to the family: N - K_fam =", best[3], "=", float(best[3]), "on", best[1], best[2])
