"""R1264, test of Fact 5 on multisets of five elements on Z_n, n = 3^K * m: every bad signing (all 32 signings, every divisor,
lib20.elem_vecs) either has five equal signs and is bad only at d with v_3(d) < j_T (or T has no split level), or has sum
+-3, T has 3-split (3,1,1) or (3,2), and it is bad only at d with v_3(d) = v_T (j_T for (3,1,1); the split level of the
class of three for (3,2)); at most 6 of the second kind.  ASSERTED for every multiset.  usage: t_fact5.py SEED SECONDS"""
import sys, time, random
import numpy as np
import t_pairs22 as tp
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
S5 = tp.SG[5]; s5 = S5.sum(axis=1); stats = {}
MODS = [(3, 1), (4, 1), (3, 5), (2, 35), (3, 7), (2, 5), (2, 25), (3, 35), (2, 55)]
n_all = 0; n_S = 0; n_N = 0
while time.time() - t0 < secs:
    K, m = rng.choice(MODS); n = 3 ** K * m; r = rng.random()
    if r < 0.4: T = [rng.randrange(n) for _ in range(5)]
    elif r < 0.8:
        res = tp.digits(rng, 5, K, False)
        if rng.random() < 0.5: res = [x if rng.random() < 0.7 else res[0] for x in res]
        T = tp.lift(rng, res, K, m)
    else:
        base = 3 ** rng.randint(0, K - 1); b2 = 3 ** rng.randint(0, K - 1)
        T = rng.choice([[0, 0, 0, base, 2 * base], [0, b2 * 3 * base, 2 * b2 * 3 * base, base, base], [0, 0, 0, 0, base]])
        T = [(t + (n // m) * rng.randrange(m)) % n if m > 1 and rng.random() < 0.3 else t % n for t in T]
    bs = tp.bad_all(T, n); j, cls = tp.split(T, n); sp = tuple(len(c) for c in cls)
    vT = None
    if sp == (3, 1, 1): vT = j
    if sp == (3, 2):
        C3 = [T[i] for i in cls[0]]; vT = tp.split(C3, n)[0]
    kindS = np.zeros(32, dtype=bool)
    for d, s in bs.items():
        v = tp.v3(d)
        for i in np.nonzero(s)[0]:
            if abs(int(s5[i])) == 5:
                assert j is None or v < j, ('five equal signs bad at a level from j_T on', T, n, d)
                n_N += 1
            else:
                assert abs(int(s5[i])) == 3 and sp in ((3, 1, 1), (3, 2)) and v == vT, ('kind (S) fails', T, n, d, sp, int(s5[i]), v, vT)
                kindS[i] = True
    assert int(kindS.sum()) <= 6
    n_S += int(kindS.sum()); n_all += 1
    stats[sp] = max(stats.get(sp, 0), int(kindS.sum()))
print('multisets of five elements checked (all assertions held): %d in %.0f s; with signings of kind (S): largest number by 3-split %s; (signing, divisor) cases of kind (N) seen: %d; signings of kind (S) seen: %d' % (n_all, time.time() - t0, sorted(stats.items()), n_N, n_S))
