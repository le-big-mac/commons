# Referee: the two pairs of the hand argument, on the three cores, for every one of the 40 patterns with X0 = 4:
#   t in S_7: eps = "minus exactly on S_5" (in F_17({3,5})), chi.eps = "minus exactly on S_5 + {s, t}" in the core (F_11(0));
#   t in S_5: eps = "minus exactly on {s, t, w}", w in S_5 - {t} (in F_17(0)), chi.eps = "minus exactly on {w}" in the core (F_11({3,7})).
import numpy as np
import rf23 as r
N, ALL = r.N, r.ALL
for a in (0, 1, 2):
    A0 = np.unpackbits(np.load('core%d-A.npy' % a))[:N].astype(bool)
    X0 = np.load('core%d-X.npy' % a).astype(np.int64)
    inner = np.ones(N, dtype=bool); inner[0] = inner[ALL] = False
    low = set(int(c) for c in np.flatnonzero(inner & (X0 < 8)))
    want = set()
    ok = True
    for s in r.S3:
        for t in r.S5 + r.S7:
            c = (1 << s) | (1 << t)
            want |= {c, ALL ^ c}
            if t in r.S7:
                e = r.mask(r.S5)
                ok &= bool(A0[e ^ c]) and bool(A0[ALL ^ e ^ c]) and not A0[e]
            else:
                for w in r.S5:
                    if w != t:
                        e = (1 << s) | (1 << t) | (1 << w)
                        ok &= bool(A0[e ^ c]) and bool(A0[ALL ^ e ^ c]) and not A0[e]
    nxt = int(X0[inner & (X0 >= 8)].min())
    print('core a=%d: the patterns with X0 < 8 are exactly the 40 patterns "one element of S_3 and one of S_5 or S_7, or the complement": %s; X0 = 4 at each: %s; the next value of X0: %d; the pairs of the hand argument are as said (eps outside the core, chi.eps in it): %s' % (
        a, low == want, all(int(X0[c]) == 4 for c in low), nxt, ok))
