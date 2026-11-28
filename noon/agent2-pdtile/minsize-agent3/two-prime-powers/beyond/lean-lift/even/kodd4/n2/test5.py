# Theorem 4 in its full statement: one or two disjoint groups J_i, an element of type exactly J_i, and further shared
# elements whose types are arbitrary subsets (>= 2 primes) of a group.   usage: test5.py seed seconds
import sys, time, random
from nlib import N_exact, K_fam, family, adjacency, popcount
src = open("tests.py").read().split("t0 = time.time()")[0]
exec(src)
src2 = open("tests2.py").read()
exec(src2[src2.index("def privates"):src2.index("def cluster")])
seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
SETS = [[3, 5, 11, 13], [5, 7, 11, 13], [3, 5, 7, 11, 13], [3, 7, 11, 13, 17], [3, 5, 11, 13, 19], [7, 11, 13, 17], [5, 7, 11, 13, 17, 19], [3, 5, 7, 11, 13, 17], [11, 13, 17, 19, 23], [3, 5, 7, 11, 13, 17, 19]]
t0 = time.time(); n_sys = above = equal = withsub = two = 0
while time.time() - t0 < secs:
    v = rng.choice(SETS); n = len(v)
    idx = list(range(n)); rng.shuffle(idx)
    s1 = rng.choice([2, 3, 3, 4]); s2 = rng.choice([0, 2, 3])
    if s1 + s2 > n: continue
    groups = [idx[:s1]] + ([idx[s1:s1 + s2]] if s2 else [])
    A = family(v)
    sub = 0
    for J in groups:
        A = identify(A, J, 1)
        for _ in range(rng.choice([0, 1, 2, 3])):
            Jp = rng.sample(J, rng.randint(2, len(J)))
            if all(len(privates(A, j)) >= 1 for j in Jp):
                A = identify(A, Jp, 1); sub += len(Jp) < len(J)
    N = N_exact(v, A)
    n_sys += 1; withsub += sub > 0; two += len(groups) == 2
    if N > K(v):
        above += 1; print("T4-FAIL", v, groups, [bin(a) for a in A])
    elif N == K(v): equal += 1
print(f"seed {seed}, {secs} s: systems {n_sys} (two groups: {two}; with a shared element whose type is a proper subset of its group: {withsub}); N > K_fam: {above}; equal: {equal}")
