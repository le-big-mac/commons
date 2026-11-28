# Tests of the statements of result.md against exact values of N.   usage: tests2.py seed seconds
#  [L1] cluster systems, one element per group:  N(S) = sum_F P_fam(F) * nbar_G(F)   (Lemma 1)
#  [L1x] the same formula on tree-like systems that are NOT cluster systems (expected to differ sometimes)
#  [C]  merging one private element from each prime of a set J of pairwise sharing primes never raises N (Lemma 3)
#  [T4] cluster systems with at most two groups, any multiplicities: N <= K_fam   (Theorem 4)
#  [T5] star systems, any multiplicities: N <= K_fam   (Theorem 5)
#  [P6] cluster systems with three or more groups, with multiplicities: N <= formula of Lemma 1 (Prop. 6), and N <= K_fam (not proved)
import sys, time, random
from fractions import Fraction
from itertools import combinations
from nlib import N_exact, K_fam, family, adjacency, popcount, comps_of, count_values, random_system
src = open("tests.py").read().split("t0 = time.time()")[0]
exec(src)          # helpers: K, elements, etype, treelike, is_forest_incidence, product_formula, clique_merge
seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
SETS = [[3, 5, 7], [3, 5, 11, 13], [5, 7, 11, 13], [3, 5, 7, 11, 13], [3, 7, 11, 13, 17], [3, 5, 11, 13, 19], [5, 11, 13, 19], [7, 11, 13, 17],
        [5, 7, 11, 13, 17, 19], [3, 5, 7, 11, 13, 17], [11, 13, 17, 19, 23], [3, 5, 7, 11, 13, 19], [7, 11, 13, 17, 19, 23], [5, 7, 17, 19], [3, 13, 17, 23, 29],
        [3, 5, 7, 11, 13, 17, 19], [5, 7, 11, 13, 17, 19, 23]]

def privates(A, i):
    return [x for x in range(A[i].bit_length()) if A[i] >> x & 1 and len(etype(A, x)) == 1]

def identify(A, J, m):
    """m times: one private element of each prime of J becomes one element"""
    A = list(A)
    for _ in range(m):
        ys = [privates(A, j)[0] for j in J]
        for j, y in zip(J, ys):
            A[j] = (A[j] & ~(1 << y)) | (1 << ys[0])
    return A

def cluster(v, rng, ngroups, mult):
    n = len(v)
    idx = list(range(n)); rng.shuffle(idx)
    groups = []
    pos = 0
    for g in range(ngroups):
        size = rng.choice([2, 2, 2, 3, 4])
        if pos + size > n: break
        groups.append(idx[pos:pos + size]); pos += size
    A = family(v)
    ms = []
    for J in groups:
        m = 1 if not mult else rng.randint(1, min(v[j] for j in J) - 1)
        A = identify(A, J, m); ms.append(m)
    return A, groups, ms

def star(v, rng, mult):
    n = len(v)
    q = rng.randrange(n)
    others = [i for i in range(n) if i != q]; rng.shuffle(others)
    k = rng.randint(1, len(others))
    A = family(v)
    used = 0; leaves = []
    for i in others[:k]:
        room = v[q] - 1 - used
        if room == 0: break
        m = 1 if not mult else rng.randint(1, min(room, v[i] - 1, 3))
        A = identify(A, [q, i], m); used += m; leaves.append((v[i], m))
    return A, v[q], leaves

t0 = time.time()
c = dict.fromkeys(["L1", "L1f", "L1x", "L1xf", "C", "Cf", "Ceq", "Cbig", "T4", "T4f", "T4eq", "T4two", "T4mult", "T5", "T5f", "T5eq", "T5mult", "T5k3", "P6", "P6f", "P6K", "P6eqF"], 0)
big = {"T4": 0, "T5": 0, "P6": 0}
while time.time() - t0 < secs:
    v = rng.choice(SETS); n = len(v)
    # [L1], [T4]
    for mult in (False, True):
        A, groups, ms = cluster(v, rng, rng.choice([1, 1, 2, 2, 3]), mult)
        if not groups: continue
        NA = N_exact(v, A)
        if not mult:
            c["L1"] += 1
            if NA != product_formula(v, A):
                c["L1f"] += 1; print("L1-FAIL", v, groups)
        if len(groups) <= 2:
            c["T4"] += 1; c["T4two"] += len(groups) == 2; c["T4mult"] += max(ms) > 1; big["T4"] = max(big["T4"], n)
            if NA > K(v):
                c["T4f"] += 1; print("T4-FAIL", v, groups, ms)
            elif NA == K(v): c["T4eq"] += 1
        else:
            c["P6"] += 1; big["P6"] = max(big["P6"], n)
            A1 = family(v)
            for J in groups: A1 = identify(A1, J, 1)
            pf = product_formula(v, A1)
            if NA > pf:
                c["P6f"] += 1; print("P6-FAIL", v, groups, ms)
            elif NA == pf: c["P6eqF"] += 1
            if NA > K(v):
                c["P6K"] += 1; print("P6-above-family", v, groups, ms)
    # [L1x]
    A = treelike(v, rng, rng.choice([2, 3, 5, 8]))
    adj = adjacency(A)
    cl = all(all((adj[i] | 1 << i) == cm for i in range(n) if cm >> i & 1) for cm in comps_of((1 << n) - 1, adj, n))
    if any(adj) and not cl and n <= 6:
        c["L1x"] += 1
        if N_exact(v, A) != product_formula(v, A): c["L1xf"] += 1
    # [T5]
    mult = rng.random() < 0.5
    A, q, leaves = star(v, rng, mult)
    if leaves:
        NA = N_exact(v, A)
        c["T5"] += 1; c["T5mult"] += any(m > 1 for _, m in leaves); c["T5k3"] += len(leaves) >= 3; big["T5"] = max(big["T5"], n)
        if NA > K(v):
            c["T5f"] += 1; print("T5-FAIL", v, q, leaves)
        elif NA == K(v): c["T5eq"] += 1
    # [C]
    if n <= 6:
        S = random_system(v, rng, share=rng.choice([0.1, 0.3, 0.6]))
        r = clique_merge(v, S, rng)
        if r is not None:
            B, J = r
            n1, n0 = N_exact(v, B), N_exact(v, S)
            c["C"] += 1; c["Cbig"] += len(J) > 2
            if n1 > n0:
                c["Cf"] += 1; print("C-FAIL", v, [bin(a) for a in S], J)
            elif n1 == n0: c["Ceq"] += 1
print(f"seed {seed}, {secs} s")
print(f"[L1] cluster systems, one element per group: {c['L1']}; formula differs: {c['L1f']}")
print(f"[L1x] tree-like systems that are not cluster systems: {c['L1x']}; formula differs: {c['L1xf']} (expected: Lemma 1 does not hold for them)")
print(f"[C] merges over a set J of pairwise sharing primes in random systems: {c['C']} (#J >= 3: {c['Cbig']}); N raised: {c['Cf']}; equal: {c['Ceq']}")
print(f"[T4] cluster systems with one or two groups: {c['T4']} (two groups: {c['T4two']}; a multiplicity > 1: {c['T4mult']}; most primes {big['T4']}); N > K_fam: {c['T4f']}; N = K_fam: {c['T4eq']}")
print(f"[T5] star systems: {c['T5']} (a multiplicity > 1: {c['T5mult']}; three or more leaves: {c['T5k3']}; most primes {big['T5']}); N > K_fam: {c['T5f']}; N = K_fam: {c['T5eq']}")
print(f"[P6] cluster systems with three groups: {c['P6']} (most primes {big['P6']}); N > formula: {c['P6f']}; N = formula: {c['P6eqF']}; N > K_fam: {c['P6K']}")
