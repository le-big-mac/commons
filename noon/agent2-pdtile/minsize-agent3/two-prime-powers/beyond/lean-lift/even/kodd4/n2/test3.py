# Lemma 3 (general form): merging two elements x, y with disjoint types never raises N when every prime of type(x)
# is already incompatible with every prime of type(y) (through other elements), i.e. when the merge creates no new edge.
# Also counted: merges that DO create a new edge, and how many of those raise N (role U's Observation U7).
# usage: test3.py seed seconds
import sys, time, random
from nlib import N_exact, adjacency, popcount, random_system
seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
SETS = [[3, 5, 7], [3, 5, 11, 13], [5, 7, 11, 13], [3, 5, 7, 11, 13], [3, 7, 11, 13, 17], [3, 5, 11, 13, 19], [5, 11, 13, 19], [7, 11, 13, 17],
        [5, 7, 11, 13, 17, 19], [3, 5, 7, 11, 13, 17], [11, 13, 17, 19, 23]]
def elements(A):
    allm = 0
    for a in A: allm |= a
    return [x for x in range(allm.bit_length()) if allm >> x & 1]
def etype(A, x):
    return tuple(i for i in range(len(A)) if A[i] >> x & 1)
t0 = time.time()
same = samef = sameeq = 0; samebig = 0
new = newf = 0
shown = 0
while time.time() - t0 < secs:
    v = rng.choice(SETS); n = len(v)
    A = random_system(v, rng, share=rng.choice([0.15, 0.3, 0.5, 0.7]))
    els = elements(A)
    adj = adjacency(A)
    N0 = None
    for _ in range(6):
        x, y = rng.sample(els, 2)
        tx, ty = etype(A, x), etype(A, y)
        if set(tx) & set(ty): continue
        B = list(A)
        for i in ty: B[i] = (B[i] & ~(1 << y)) | (1 << x)
        keeps = adjacency(B) == adj
        if not keeps and rng.random() < 0.7: continue
        if N0 is None: N0 = N_exact(v, A)
        N1 = N_exact(v, B)
        if keeps:
            same += 1; samebig += (len(tx) + len(ty) > 2)
            if N1 > N0:
                samef += 1
                if shown < 5:
                    shown += 1; print("L3-FAIL", v, [bin(a) for a in A], x, y)
            elif N1 == N0: sameeq += 1
        else:
            new += 1
            if N1 > N0:
                newf += 1
                if newf <= 2: print("a merge that creates an edge and raises N:", v, [bin(a) for a in A], "elements", x, y, "types", [v[i] for i in tx], [v[i] for i in ty], N0, N1)
print(f"seed {seed}, {secs} s: merges creating no new edge: {same} (types with more than two primes together: {samebig}); N raised: {samef}; N equal: {sameeq}")
print(f"   merges creating a new edge: {new}; N raised in {newf}")
