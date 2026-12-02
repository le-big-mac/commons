# Referee: the sums of the signings of N' (bad at a divisor prime to 3, sum not 0) of 7, 9, 10, 11 elements, on moduli
# prime to 3 (there every divisor is prime to 3, so N = Bad).  The referee's sharper numbers for Lemma M12 (b) rest on:
#   seven elements: sums +-1, +-5, +-7 only (never +-3);  nine: +-5, +-7 only;  ten: +-2, +-10 only;
#   eleven: +-5, +-7, +-11 only.
# ASSERTED on every multiset met.  Multisets: unions of random cosets of the subgroups of order 5, 7, 11 (and of 25,
# 49) with random further elements, cut or filled to r elements; and plain random multisets from small palettes.
import sys, time
import numpy as np
from reflib import Cls

seed = int(sys.argv[1]); budget = float(sys.argv[2])
rng = np.random.default_rng(seed)
allowed = {7: {1, 5, 7}, 9: {5, 7}, 10: {2, 10}, 11: {5, 7, 11}}
mods = [35, 35, 175, 245, 385, 55, 77, 25, 49, 125, 1225]
seen = {r: {} for r in allowed}
cnt = {r: 0 for r in allowed}
withN = {r: 0 for r in allowed}
largest = {r: 0 for r in allowed}
t0 = time.time()
while time.time() - t0 < budget:
    r = int(rng.choice([7, 9, 10, 11]))
    n = int(rng.choice(mods))
    A = []
    primes = [p for p in (5, 7, 11) if n % p == 0]
    mode = rng.random()
    if mode < 0.75:
        while len(A) < r:
            p = int(rng.choice(primes))
            a = int(rng.integers(0, n))
            if rng.random() < 0.7:
                step = n // p
                A += [(a + step * i) % n for i in range(p)]
            else:
                A += [a] * int(rng.integers(1, 4))
        idx = rng.permutation(len(A))[:r]
        A = [A[i] for i in idx]
        # sometimes merge elements (multiplicities)
        if rng.random() < 0.4:
            i, k = rng.integers(0, r, size=2)
            A[int(i)] = A[int(k)]
    else:
        q = int(rng.integers(3, 9))
        pal = [int(x) for x in rng.integers(0, n, size=q)]
        A = [pal[int(rng.integers(0, q))] for _ in range(r)]
    c = Cls(A, n)
    cnt[r] += 1
    k = c.n_(c.Np)
    if k:
        withN[r] += 1
        largest[r] = max(largest[r], k)
        for s in np.unique(np.abs(c.sums[c.Np])):
            s = int(s)
            seen[r][s] = seen[r].get(s, 0) + 1
            assert s in allowed[r], ("a sum outside the referee's list", r, n, sorted(A), s)
print(f"sums_ref.py: seed {seed}: {sum(cnt.values())} multisets in {time.time() - t0:.0f} seconds; no assertion failed")
for r in allowed:
    print(f"   {r} elements: {cnt[r]} multisets, {withN[r]} with N' not empty (largest |N'| met {largest[r]}); the absolute sums met in N' "
          f"(with the number of multisets): {dict(sorted(seen[r].items()))}; allowed by the referee's argument: {sorted(allowed[r])}")
