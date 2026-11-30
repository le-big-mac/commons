# recs.py -- the three records of the brief's free runs: the pieces, and the conditions of Remark R20'' (asserted in row20.pieces)
import time
import row20
fails = []
for n, B in [(2835, [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]),
             (8505, [1025, 1025, 1265, 1265, 2672, 2672, 2828, 2828, 3914, 3914, 4493, 4493, 4846, 4846, 4881, 4881, 5072, 5072, 7319, 7319]),
             (14175, [1579, 1579, 1795, 1795, 4042, 4042, 6490, 6490, 8966, 8966, 10348, 10348, 10348, 10348, 10401, 10401, 10612, 10612, 11569, 11569]),
             # T20's multiset with two single elements (its search C, from its output s-C-9-2-big.out)
             (19845, [1662, 1662, 2925, 2925, 9060, 9639, 9639, 10253, 10253, 11895, 14676, 14676, 15328, 15328, 18621, 18621, 19587, 19587, 19749, 19749]),
             # the multiset at 34434 that my own search met
             (2835, [36, 36, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598, 2684, 2684])]:
    t0 = time.time()
    o = row20.pieces(B, n, fails, "record")
    f7 = row20.one_full_group(B, n, 7)
    P, P2 = o['B'][16:18], o['B'][18:20]
    print("Z_%d: Bad outside F_0 %d = T %d + S %d + W %d + N' %d (sum %d); X_W %d, s_C %d, 3-split of C %s; N'(A) %d, N'(A') %d; 5: %s; 7: %s; P = %s, P' = %s, modulo 5: %s %s, modulo 7: %s %s; P and P' fill a class of 5: %s; %.1f s"
          % (n, o['BAD'], o['T'], o['S'], o['W'], o['NP'], o['sumpieces'], o['XW'], o['sC'], o['splitC'], o['nA'], o['nA2'], o['s5'], f7[:2] if f7 else None,
             P, P2, [b % 5 for b in P], [b % 5 for b in P2], [b % 7 for b in P], [b % 7 for b in P2], o.get('PP2fill'), time.time() - t0), flush=True)
print("failures:", len(fails))
