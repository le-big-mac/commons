# Referee, second look: Fact Q6 tested from the definition.
# For e odd and prime to 3: are there two DIFFERENT multisets of at most three residues modulo e with the same sum of y^a (y of order e)?
# Exact: sum_a x^a in Z[x]/(x^e - 1), times prod_{q | e} (1 - x^(e/q)), is 0 exactly if the sum vanishes at y; two multisets have the
# same sum exactly if their images under this multiplication are equal.  The images are hashed by one random integer vector (equal
# images give equal hashes, so no pair is lost); every pair of multisets with equal hashes is then compared exactly.
import sys, time
import numpy as np
from rcount import primes_of
rng = np.random.default_rng(7)
def images(e):
    ps = primes_of(e)
    M = np.zeros((e, e), dtype=np.int64)          # row a: x^a * prod (1 - x^(e/q))
    for a in range(e):
        terms = {a: 1}
        for q in ps:
            new = {}
            for r, c in terms.items():
                new[r] = new.get(r, 0) + c
                r2 = (r + e // q) % e
                new[r2] = new.get(r2, 0) - c
            terms = new
        for r, c in terms.items(): M[a, r] += c
    return M
def test(e, maxsize=3):
    M = images(e)
    hv = rng.integers(-(1 << 38), 1 << 38, size=e)
    H = M @ hv
    keys = [np.zeros(1, dtype=np.int64)]; labs = [np.full((1, 3), -1, dtype=np.int32)]
    a = np.arange(e)
    keys.append(H.copy()); labs.append(np.stack([a, np.full(e, -1), np.full(e, -1)], 1).astype(np.int32))
    i, j = np.triu_indices(e)
    keys.append(H[i] + H[j]); labs.append(np.stack([i, j, np.full(len(i), -1)], 1).astype(np.int32))
    if maxsize >= 3:
        for c in range(e):                          # triples a <= b <= c
            ii, jj = np.triu_indices(c + 1)
            keys.append(H[ii] + H[jj] + H[c]); labs.append(np.stack([ii, jj, np.full(len(ii), c)], 1).astype(np.int32))
    K = np.concatenate(keys); L = np.concatenate(labs)
    order = np.argsort(K, kind='stable'); Ks = K[order]
    dup = np.flatnonzero(Ks[1:] == Ks[:-1])
    found = []
    def vec(A):
        return sum(M[x] for x in A if x >= 0) if (A >= 0).any() else np.zeros(e, dtype=np.int64)
    # every run of equal hashes: ALL pairs inside the run are compared exactly (not only neighbours)
    starts = [t for t in dup if t == 0 or Ks[t - 1] != Ks[t]]
    for t in starts:
        u = t
        while u + 1 < len(Ks) and Ks[u + 1] == Ks[t]: u += 1
        members = [L[order[w]] for w in range(t, u + 1)]
        for x in range(len(members)):
            for y in range(x + 1, len(members)):
                if np.array_equal(vec(members[x]), vec(members[y])):
                    found.append((tuple(int(z) for z in members[x] if z >= 0), tuple(int(z) for z in members[y] if z >= 0)))
    return len(K), len(dup), found
t0 = time.time()
# planted controls: the program must find pairs where the fact fails
n, d, f = test(15); assert f, "control 15 failed"; c15 = len(f)
n, d, f = test(9); assert f, "control 9 failed"; c9 = len(f)
n, d, f = test(21); assert f, "control 21 failed"; c21 = len(f)
print("controls (3 | e, where the fact fails): e = 15: %d pairs of different multisets with equal sums; e = 9: %d; e = 21: %d (e.g. %s)" % (c15, c9, c21, f[0]))
tot = 0; es = []
for e in [int(a) for a in sys.argv[1:]]:
    assert e % 2 == 1 and e % 3 != 0
    n, d, f = test(e)
    tot += n; es.append(e)
    print("e = %d: %d multisets of at most three residues; hash collisions %d; pairs of different multisets with equal sums: %d  (%.0f s)" % (e, n, d, len(f), time.time() - t0), flush=True)
    assert not f, ("FACT Q6 FAILS", e, f[:3])
print("ASSERTED for every e in %s: no two different multisets of at most three roots of order dividing e have the same sum (%d multisets in all)" % (es, tot))
