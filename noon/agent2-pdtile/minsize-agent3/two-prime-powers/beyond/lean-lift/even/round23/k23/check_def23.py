"""Role K23.  The counter lib23 against the DEFINITION at twenty-three elements, on the structures that are new at
twenty-three: for each multiset and each divisor d of its modulus with phi(d) <= 240, the set of ALL signings (first
sign +) bad at d from the definition (the powers x^b reduced modulo the d-th cyclotomic polynomial as integer vectors,
by /home/agent3/lean/lift-check/even/sixteen/recount16.py, which is not mine; a signing is bad at d when its signed
sum of these vectors is the zero vector; in pieces of 32768 signings, in floating point, exact because the entries
are small integers: asserted) against lib23.bad_at(B, d).  And for the two configurations of Proposition X: the
two signings of X are bad at 3*11*13 and at no proper divisor of it, from the definition.
The multisets (built here, level 1 at every prime but where said): (Xi1), (Xi2) on Z_15015; 11 at ((3,2^10); 0) with
S_3 in the class of three on Z_1155; 11 with two full groups (1^11), (2,1^10), the class of two S_3, on Z_12705 (level 2 of 11)."""
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/sixteen')
import recount16
import lib23, setm23
M = 23; N = 1 << (M - 1); CH = 1 << 15; BITS = np.arange(M - 1)
def phi(d):
    r = d
    for p in lib23.factor(d): r = r // p * (p - 1)
    return r
def defn_bad(B, d):
    R = recount16.reduced(d); assert np.abs(R).max() < 2 ** 20
    RB = R[np.array(B) % d].astype(np.float64); out = np.zeros(N, bool)
    for s in range(0, N, CH):
        idx = np.arange(s, s + CH, dtype=np.int64)
        A = np.ones((CH, M), dtype=np.float64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> BITS[None, :]) & 1)
        out[s:s + CH] = ~np.any((A @ RB) != 0, axis=1)
    return out
def single(S, p):
    r = [0] * M
    for j, x in enumerate(S): r[x] = j + 1
    return r
def classes_res(classes, q):
    """each list of `classes` one residue modulo q, different lists different residues"""
    r = [0] * M; assert len(classes) <= q and sorted(x for c in classes for x in c) == list(range(M))
    for j, c in enumerate(classes):
        for x in c: r[x] = (3 * j + 1) % q
    return r
rng = random.Random(int(sys.argv[1]))
S3 = [0, 1]
def rest_sets(disjoint_from):
    pool = [x for x in range(M) if x not in S3]; rng.shuffle(pool)
    return sorted(pool[:4]), sorted(pool[4:10])
cases = []
# (Xi1): 13 at ((10,2,1^11); 0) with the class of two S_3; 11 at ((13,1^10); 0) with the class of thirteen S^13 u S_3
S13 = list(range(2, 13)); T = list(range(13, 23)); S5, S7 = rest_sets(S3)
B = [lib23.crt([a, b, c, d, e], [3, 5, 7, 11, 13]) for a, b, c, d, e in zip(single(S3, 3), single(S5, 5), single(S7, 7), classes_res([S13 + S3] + [[x] for x in T], 11), classes_res([T, S3] + [[x] for x in S13], 13))]
cases.append(('Xi1', B, 15015, sorted(set(range(M)) - set(S13))))
# (Xi2): 13 at ((11,1^12); 0) with S_3 in T_13; 11 at ((12,2,1^9); 0) with the classes S^13 and S_3
T13 = S3 + list(range(2, 11)); S13 = list(range(11, 23)); S5, S7 = rest_sets(S3)
B = [lib23.crt([a, b, c, d, e], [3, 5, 7, 11, 13]) for a, b, c, d, e in zip(single(S3, 3), single(S5, 5), single(S7, 7), classes_res([S13, S3] + [[x] for x in T13 if x not in S3], 11), classes_res([T13] + [[x] for x in S13], 13))]
cases.append(('Xi2', B, 15015, sorted(set(T13) - set(S3))))
# 11 at ((3,2^10); 0), S_3 in the class of three
S5, S7 = rest_sets(S3)
B = [lib23.crt([a, b, c, d], [3, 5, 7, 11]) for a, b, c, d in zip(single(S3, 3), single(S5, 5), single(S7, 7), classes_res([[0, 1, 2]] + [[3 + 2 * i, 4 + 2 * i] for i in range(10)], 11))]
cases.append(('no single element', B, 1155, None))
# two full groups of 11 at level 2: G_1 = eleven single classes, G_2 = S_3 and ten single classes
S5, S7 = rest_sets(S3); G1 = list(range(2, 13)); G2rest = list(range(13, 23))
r121 = [0] * M
for j, x in enumerate(G1): r121[x] = 4 + 11 * j
for x in S3: r121[x] = 7 + 11 * 0
for j, x in enumerate(G2rest): r121[x] = 7 + 11 * (j + 1)
B = [lib23.crt([a, b, c, d], [3, 5, 7, 121]) for a, b, c, d in zip(single(S3, 3), single(S5, 5), single(S7, 7), r121)]
cases.append(('two full groups', B, 12705, None))
t0 = time.time()
for name, B, n, neg in cases:
    pr = setm23.predict(B, n); assert pr is not None
    L = pr['live']; nd = 0; nbad = 0; skipped = []
    for d in lib23.divisors(n):
        if phi(d) > 240: skipped.append(d); continue
        vec = defn_bad(B, d); mine = np.zeros(N, bool); mine[lib23.bad_at(B, d)] = True
        assert (vec == mine).all(), ('lib23 against the definition', name, d)
        nd += 1; nbad += int(vec.sum())
    line = '%s on Z_%d (11: %s; 13: %s; configuration of Proposition X read by the predictor: %s): %d divisors with phi <= 240, the set of signings bad at the divisor from the definition EQUAL to that of lib23 in every one (ASSERTED); signings (first sign +) bad at some of them, with multiplicity: %d; divisors not gone through (phi > 240): %s' % (name, n, setm23.shape(L[11]), setm23.shape(L[13]) if 13 in L else None, pr['configX'][0] if pr['configX'] else None, nd, nbad, skipped)
    if neg is not None:
        assert pr['configX'] is not None and pr['configX'][1] == neg
        negs = neg if 0 not in neg else sorted(set(range(M)) - set(neg)); idx = sum(1 << (j - 1) for j in negs)
        where = [d for d in lib23.divisors(429) if defn_bad(B, d)[idx]]
        assert where == [429], where
        line += '; the signing of X: bad from the definition at the divisors %s of 429 (ASSERTED: at 429 alone)' % where
    print(line)
print('seconds: %d' % (time.time() - t0))
