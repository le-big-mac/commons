# NUM-B: second test of the rows: the same counter and generator (nb_rows_test.py), and in addition, signing by signing,
# the step of the proof "(eps|C_s, -eps|C_t) lies in N of the two classes together": for every eps in II(B) and every pair of
# classes with at most eight elements together (even number), the two sums of signs are equal ((8.2), (8.4), (8.6), (8.8));
# for a pair with ten elements together the sums differ for at most 2 * 2^(rest) ... (not asserted);
# and for (a,b,1): with the single element u, sigma(C_b) = eps(u) when b + 1 <= 8 is even.
# usage: nb_rows_test2.py SEED SECONDS
import sys, time, random
import numpy as np
src = open('nb_rows_test.py').read()
src = src[:src.rindex('main()')]
g = {}
exec(src, g)
ROWS, NB = g['ROWS'], g['NB']
SG = g['SG']


def class_sums(B, mod):
    """for each class modulo mod: int16 array [h, l] of the sum of the signs on the class"""
    out = {}
    for c in sorted(set(b % mod for b in B)):
        ind = np.array([1 if b % mod == c else 0 for b in B], dtype=np.int64)
        lo = SG @ ind[1:12]
        hi = SG @ ind[12:23] + ind[0]
        out[c] = (hi[:, None] + lo[None, :]).astype(np.int16)
    return out


def main():
    seed = int(sys.argv[1]); secs = float(sys.argv[2])
    rng = random.Random(seed)
    MODS = [(9, (5,)), (9, (7,)), (9, (5, 7)), (3, (5, 7)), (3, (5, 7, 11)), (9, (5, 11)), (3, (5,)), (3, (7,)), (3, (5, 11))]
    FOCUS = [r for r in sorted(ROWS) if len(r) == 3]
    t0 = time.time(); cnt = 0; fails = 0; met = {}; pairs_checked = {}; nII = 0; best = {}
    while time.time() - t0 < secs:
        sp = FOCUS[cnt % len(FOCUS)] if rng.random() < 0.7 else rng.choice([(19, 3, 1), (17, 3, 3), (15, 5, 3), (17, 5, 1), (15, 7, 1), (19, 2, 2), (17, 4, 2), (15, 6, 2), (15, 4, 4), (18, 4, 1)])
        cnt += 1
        p3, others = rng.choice(MODS)
        n = p3
        for q in others: n *= q
        B = g['gen'](rng, sp, p3, others)
        j0, got = g['first_split'](B, n)
        if got not in ROWS or len(got) != 3: continue
        name, cII, cIII, crow = ROWS[got]
        Nset = np.zeros((2048, 2048), dtype=bool); IIset = Nset.copy(); IIIset = Nset.copy()
        for d in g['divisors'](n):
            bd = g['bad_at'](B, d); k = g['v3'](d)
            if k < j0: Nset |= bd
            elif k == j0: IIset |= bd
            else: IIIset |= bd
        a = 2 * int(IIset.sum()); tot = 2 * int((Nset | IIset | IIIset).sum())
        ok = 2 * int(Nset.sum()) <= NB and a <= cII and 2 * int(IIIset.sum()) <= cIII and tot <= crow
        cs = class_sums(B, 3 ** j0)
        keys = list(cs)
        sizes = {c: sum(1 for b in B if b % 3 ** j0 == c) for c in keys}
        for i in range(3):
            for j in range(i + 1, 3):
                s, t = keys[i], keys[j]
                if (sizes[s] + sizes[t]) % 2 == 0 and sizes[s] + sizes[t] <= 8:
                    viol = int((IIset & (cs[s] != cs[t])).sum())
                    key = tuple(sorted((sizes[s], sizes[t]), reverse=True))
                    pairs_checked[key] = pairs_checked.get(key, 0) + (1 if a else 0)
                    if viol: ok = False
        if got == (17, 3, 3) and a:
            # the rule used: outside "three equal sums" at most 3 * 2178 signings
            big = [c for c in keys if sizes[c] == 17][0]; sm = [c for c in keys if sizes[c] == 3]
            uneq = 2 * int((IIset & (cs[big] != cs[sm[0]])).sum())
            best['(17,3,3): II outside three equal sums'] = max(best.get('(17,3,3): II outside three equal sums', 0), uneq)
            if uneq > 3 * 2178: ok = False
        if not ok:
            fails += 1
            print('FAILURE', got, n, B, flush=True)
        met[got] = met.get(got, 0) + 1; nII += a > 0
        best[got] = max(best.get(got, 0), a)
    print('seed', seed, 'seconds', round(time.time() - t0), ': multisets counted exactly:', sum(met.values()), '; rows of three classes met:', len(met), 'of', len(FOCUS),
          '; with II not empty:', nII, '; FAILURES:', fails)
    print('ASSERTED in each: the columns and the row; for every signing of II and every pair of classes with an even number of at most eight elements together: equal sums of signs; '
          'for (17,3,3): II outside "three equal sums" at most 3 * 2178')
    print('pairs of class sizes checked, with the number of multisets with II not empty:', sorted(pairs_checked.items()))
    print('largest II met:', sorted(((v, k) for k, v in best.items() if isinstance(k, tuple)), reverse=True)[:8], '; ', {k: v for k, v in best.items() if isinstance(k, str)})


main()
