"""agent3, 29 November 2026.  Seventeen elements, the overlaps of even_all17.py split by divisors.  For a multiset with
T17's nine conditions the bad signings are eight sets, each bad at a divisor of its own (the proof of T17's Theorem 2):
X at 3, the events of 5, 7, 11, 13, 17 at those primes, the 70 at 3.5.7 = 105 and the 6 at 3.5.11 = 165.  For a
parity pattern chi and two of the sets E, E' the number of signings eps in E with chi.eps in E' is computed for all
chi at once by a Walsh transform.  "On the diagonal": E = E' (the signing and its twist are bad at the same divisor);
"off the diagonal": E different from E'.  Printed: for every kind with 17394, the least total overlap, the least
off-diagonal overlap over all patterns other than the two constant ones, and the least of (off-diagonal overlap) among
the patterns, with what the diagonal is there.  usage: even_all17c.py"""
import time
from itertools import product, combinations
from collections import Counter
import numpy as np
from even_all17 import M, Z5, U, S5, S7, code, wht, kinds
def one_sign_rest_sum(fixed):
    out = set(); free = [i for i in range(M) if i not in fixed]; k = len(free)
    for v in (1, -1):
        for minus in combinations(range(k), (k - v) // 2):
            eps = [v if i in fixed else 1 for i in range(M)]
            for j in minus: eps[free[j]] = -1
            out.add(code(eps))
    return out
def sets_of(z, T13):
    S11 = [i for i in range(M) if i not in U + S5 + [z]]; S13 = [i for i in range(M) if i not in T13]
    E = {3: one_sign_rest_sum(U), 5: one_sign_rest_sum(S5), 7: one_sign_rest_sum(S7), 11: one_sign_rest_sum(S11), 13: one_sign_rest_sum(S13), 17: {code([1] * M), code([-1] * M)}}
    y7 = set()
    for w, v7, s in product((1, -1), repeat=3):
        t = s + w + v7
        for sg in product((1, -1), repeat=5):
            if sum(sg) == t:
                eps = [0] * M
                for i in U: eps[i] = w
                for i in S7: eps[i] = v7
                for i in S5: eps[i] = s
                for i, x in zip(Z5, sg): eps[i] = x
                y7.add(code(eps))
    y11 = set()
    for w, v11, s in product((1, -1), repeat=3):
        t = s + w + v11
        if t in (1, -1):
            eps = [0] * M
            for i in U: eps[i] = w
            for i in S11: eps[i] = v11
            for i in S5: eps[i] = s
            eps[z] = t; y11.add(code(eps))
    E[105] = y7; E[165] = y11
    return E
t0 = time.time(); rows = []; N = 1 << M; full = N - 1
for z, T13, comp in kinds():
    if comp[3] == 2: continue                      # both elements of U in the five of 13: 17392, not here
    E = sets_of(z, T13); tot = sum(len(v) for v in E.values()); assert tot == 17394 and len(set().union(*E.values())) == 17394
    Fs = {}
    for d, S in E.items():
        f = np.zeros(N); f[np.array(sorted(S), dtype=np.int64)] = 1; Fs[d] = wht(f)
    Fall = sum(Fs.values()); total = np.rint(wht(Fall * Fall) / N).astype(np.int64)
    diag = np.rint(wht(sum(F * F for F in Fs.values())) / N).astype(np.int64); off = total - diag
    for a in (total, off): a[0] = a[full] = 10 ** 9
    k = int(np.argmin(off)); kt = int(np.argmin(total))
    rows.append((int(off[k]), int(diag[k]), int(total[kt]), z, T13, comp, k))
print('kinds with 17394: %d; %.0f s' % (len(rows), time.time() - t0))
print('least total overlap over the patterns, by kind (overlap: kinds): %s' % sorted(Counter(r[2] for r in rows).items()))
print('least OFF-diagonal overlap over the patterns, by kind (overlap: kinds): %s' % sorted(Counter(r[0] for r in rows).items()))
for r in sorted(rows)[:10]:
    chi = ''.join('-' if (r[6] >> i) & 1 else '+' for i in range(M))
    print('   off the diagonal %d, on it %d there: z = %d, the five of 13 %s %s; pattern %s' % (r[0], r[1], r[3], r[4], r[5], chi))
