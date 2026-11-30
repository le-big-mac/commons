# Exhaustive: the sums of the signings of m elements (m = 16, 18, 20) on Z_(pq), p < q primes >= 5, that are bad at pq.
# A signed multiset on Z_p x Z_q (f(a,b) = pluses minus minuses at the residue (a,b)) is bad at pq  iff  f(a,b) = u(a) + w(b)
# (the kernel of evaluation at a primitive pq-th root is spanned by the functions constant in a and those constant in b).
# It has sum(|f|) + 2k elements (k cancelling pairs) and sum of signs q*sum(u) + p*sum(w).
# Ranges: two values of u that differ by t cost at least q*t elements, so for m <= 20 the values of u (and of w) lie in a window of width 4;
# gauge: min u = 0; a cell with f = 0 exists (pq > 20), so w lies in a window [c, c+4] with -8 <= c <= 0.  All such u, w are gone through.
import numpy as np
from itertools import combinations_with_replacement as cwr

def countvecs(k):
    out = []
    for comb in cwr(range(5), k):
        v = [0] * 5
        for x in comb: v[x] += 1
        out.append(v)
    return np.array(out, dtype=np.int64)

primes = [5, 7, 11, 13, 17, 19]
res = {}
for ip, p in enumerate(primes):
    for q in primes[ip + 1:]:
        U = countvecs(p); W = countvecs(q)
        su = U @ np.arange(5)
        best = {}                      # |sum| -> least number of elements
        for c in range(-8, 1):
            K = np.abs(np.arange(5)[:, None] + c + np.arange(5)[None, :])
            for s in range(0, len(W), 2000):
                Wc = W[s:s + 2000]
                tot = U @ K @ Wc.T                               # numbers of elements
                sg = q * su[:, None] + p * (Wc @ (np.arange(5) + c))[None, :]
                ok = (tot <= 20) & (tot > 0)
                for t, g in zip(tot[ok].tolist(), np.abs(sg[ok]).tolist()):
                    if g and t < best.get(g, 99): best[g] = t
        res[(p, q)] = best
        print("Z_%d: absolute sums not 0 of signings bad at %d, with the least number of elements:" % (p * q, p * q), dict(sorted(best.items())))
for m in (16, 18, 20):
    sums = {}
    for p in primes:
        sums[(p,)] = set(p * c for c in range(1, 5) if p * c <= m and (p * c) % 2 == 0)
    for pq, best in res.items():
        sums[pq] = set(g for g, t in best.items() if t <= m and (m - t) % 2 == 0)
    print("m = %d: sums by modulus:" % m, {("%d" % k[0] if len(k) == 1 else "%d" % (k[0] * k[1])): sorted(v) for k, v in sums.items() if v})
    co = []
    keys = list(sums)
    for i, k1 in enumerate(keys):
        for k2 in keys[i + 1:]:
            if set(k1) & set(k2): continue
            sh = sums[k1] & sums[k2]
            if sh: co.append((int(np.prod(k1)), int(np.prod(k2)), sorted(sh)))
    print("m = %d: pairs of coprime moduli (a prime or a product of two primes, primes 5 to 19) with a common sum not 0:" % m, co)
