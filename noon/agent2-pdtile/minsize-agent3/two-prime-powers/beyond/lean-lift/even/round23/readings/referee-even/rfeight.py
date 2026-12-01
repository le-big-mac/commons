# Referee: recount of the reader's multiset on Z_38798760 = 8 * 4849845 with the referee's own counter,
# its reductions, and the bound 2|A| - X(chi) for its own lowest digit.
import sys, time
import numpy as np
import rfcount as rc
import rf23 as r

B = [1869000, 3888720, 6416520, 7261800, 8940120, 9216480, 9597588, 10577280, 12558546, 16633680, 18073440, 21609000,
     22496760, 22666644, 23652720, 24552000, 24690120, 26971945, 29074320, 32186280, 32660265, 35327292, 35565530]
L = 4849845
t0 = time.time()
for k in (3, 2, 1, 0):
    n = (1 << k) * L
    Bk = [b % n for b in B]
    sets = r.bad_sets(Bk, n, key='k%d' % k)
    u = np.unique(np.concatenate(list(sets.values())))
    by2 = {}
    for d, s in sets.items():
        j = 0
        while d % 2 == 0:
            d //= 2
            j += 1
        by2.setdefault(j, []).append(s)
    lev = {j: len(np.unique(np.concatenate(v))) for j, v in sorted(by2.items())}
    print('on Z_%d = %s: %d bad signings of %d; divisors with a bad signing: %d; signings bad at some 2^j e, by j: %s; %.0f s' % (
        n, rc.factor(n), len(u), 1 << len(B), len(sets), lev, time.time() - t0), flush=True)
    if k == 0:
        X, A, lab = r.X_all(sets)
        rs = [b % 8 for b in B]
        print('residues modulo 8: %s' % rs)
        for j in range(3):
            c = sum(1 << i for i in range(23) if (rs[i] >> j) & 1)
            print('   digit %d: pattern %s: X = %d; bound 2*%d - X = %d' % (j, r.pat(c), int(X[c]), len(u), 2 * len(u) - int(X[c])))
        inner = np.ones(r.N, dtype=bool)
        inner[0] = inner[r.ALL] = False
        vals, cnts = np.unique(X[inner], return_counts=True)
        print('   least X over all patterns that are not constant: %d; least values (value, patterns): %s' % (int(vals[0]), list(zip(vals[:5].tolist(), cnts[:5].tolist()))))
