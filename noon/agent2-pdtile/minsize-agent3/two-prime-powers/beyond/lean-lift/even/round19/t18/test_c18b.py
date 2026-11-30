"""T18: Lemma C18 and Lemma N18 (a) at the primes 11 and 13 on multisets built for them (the random builder of
test_c18.py met no signing with largest prime 11 or 13).  Exact (lib18.bad_at).  The same sets and the same
assertions as in test_c18.py: X11 <= 26, X13 <= 8, X7 <= 254, NP <= 544, and for the divisors prime to 5:
A7 <= 32, A11 <= 6, A13 <= 2, A <= 32.  Each multiset is also counted after a random change of one element."""
import random
import numpy as np
import lib18
rng = random.Random(7)
A = lib18.signs(18); SUM = A.sum(axis=1, dtype=np.int64)
def lp(d):
    p = 1
    for q in (5, 7, 11, 13):
        if d % q == 0: p = q
    return p
def analyse(B, n):
    bad = {d: lib18.bad_at(B, d, A) & (SUM != 0) for d in lib18.divisors(n) if d > 1}
    z = np.zeros(len(A), dtype=bool); NP = z.copy(); P5 = z.copy(); s7 = z.copy(); s11 = z.copy(); p7 = z.copy(); a711 = z.copy(); aall = z.copy()
    for d, b in bad.items():
        NP |= b
        if lp(d) == 5: P5 |= b
        if lp(d) <= 7: s7 |= b
        if lp(d) <= 11: s11 |= b
        if d % 5:
            aall |= b
            if lp(d) == 7: p7 |= b
            if lp(d) <= 11: a711 |= b
    c = lambda v: 2 * int(v.sum())
    v = dict(NP=c(NP), P5=c(P5), X7=c(s7 & ~P5), X11=c(s11 & ~s7), X13=c(NP & ~s11), A7=c(p7), A11=c(a711 & ~p7), A13=c(aall & ~a711), A=c(aall))
    assert v['P5'] <= 512 and v['X7'] <= 254 and v['X11'] <= 26 and v['X13'] <= 8 and v['NP'] <= 544 and v['A7'] <= 32 and v['A11'] <= 6 and v['A13'] <= 2 and v['A'] <= 32, (B, n, v)
    return v
def crt(n, res):
    x = 0
    for q, r in res.items():
        x = (x + (n // q) * pow(n // q, -1, q) * r) % n
    return x
NAMED = [
 ('11 with ((8,1^10);0), the nine elements (5,1^4) at 5 and (3,1^6) at 7', 385,
   [dict([(11, 0), (5, a), (7, b)]) for a, b in zip([0, 0, 0, 0, 1, 2, 3, 4], [0, 0, 1, 2, 3, 4, 5, 6])] + [dict([(11, k), (5, 0), (7, 0)]) for k in range(1, 11)]),
 ('11 with ((8,1^10);0), the nine elements (5,1^4) at 5', 55,
   [dict([(11, 0), (5, a)]) for a in [0, 0, 0, 0, 1, 2, 3, 4]] + [dict([(11, k), (5, 0)]) for k in range(1, 11)]),
 ('11 with ((8,1^10);0), the nine elements (3,1^6) at 7', 77,
   [dict([(11, 0), (7, b)]) for b in [0, 0, 1, 2, 3, 4, 5, 6]] + [dict([(11, k), (7, 0)]) for k in range(1, 11)]),
 ('13 with ((6,1^12);0), the seven elements (1^7) at 7 and (3,1^4) at 5', 455,
   [dict([(13, 0), (7, b), (5, a)]) for a, b in zip([0, 0, 1, 2, 3, 4], [1, 2, 3, 4, 5, 6])] + [dict([(13, k), (7, 0), (5, 0)]) for k in range(1, 13)]),
 ('13 with ((6,1^12);0), the seven elements (1^7) at 7', 91,
   [dict([(13, 0), (7, b)]) for b in [1, 2, 3, 4, 5, 6]] + [dict([(13, k), (7, 0)]) for k in range(1, 13)]),
 ('11 with ((6,3,1^9);0) at divisors of 7: the seven and the four', 77,
   [dict([(11, 0), (7, b)]) for b in [1, 2, 3, 4, 5, 6]] + [dict([(11, 1), (7, b)]) for b in [0, 0, 0]] + [dict([(11, k), (7, 0)]) for k in range(2, 11)]),
]
for name, n, B in (("the first report's multiset on Z_77 (no live level of 11)", 77, [0, 0, 0, 0, 11, 11, 11, 11, 22, 22, 33, 33, 44, 44, 55, 55, 66, 66]),
                   ("the first report's multiset on Z_91 (no live level of 13)", 91, [0, 0, 0, 0, 13, 13, 13, 13, 26, 26, 39, 39, 52, 52, 65, 65, 78, 78]),
                   ("the first report's ((9,4,1^5);0) at 7 on Z_35", 35, [0, 2, 5, 9, 10, 15, 15, 15, 15, 15, 15, 15, 15, 15, 16, 20, 23, 25]),
                   ("the first report's ((12,1^6);0) at 7 on Z_35", 35, [0, 1, 5, 8, 10, 15, 15, 15, 15, 15, 15, 15, 15, 20, 22, 25, 29, 30]),
                   ("the first report's (4,4,4,4,2) at 5 with (4,4,2^5) at 7 on Z_35", 35, [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 17, 17, 18, 18, 33, 33, 34, 34])):
    v = analyse(B, n); assert v['X7'] <= 252
    print('%s: %s' % (name, ', '.join('%s %d' % kv for kv in v.items())), flush=True)
for name, n, res in NAMED:
    B = [crt(n, r) for r in res]; assert len(B) == 18
    v = analyse(B, n); print('%s, on Z_%d: %s' % (name, n, ', '.join('%s %d' % kv for kv in v.items())), flush=True)
    worst = dict(v)
    for _ in range(12):
        B2 = list(B); B2[rng.randrange(18)] = rng.randrange(n); v2 = analyse(B2, n)
        for k in v2: worst[k] = max(worst[k], v2[k])
    print('    largest over it and twelve changes of one element: %s' % ', '.join('%s %d' % kv for kv in worst.items()), flush=True)
print('all assertions passed')
