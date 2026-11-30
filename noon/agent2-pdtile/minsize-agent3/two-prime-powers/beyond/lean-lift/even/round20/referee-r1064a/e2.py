# referee (E2): the FORM of the least divisor (5^i or 7^l * 5^i) on the two structures of N' of ten elements (N1's proof of Lemma N): (a) one full group (2,2,2,2,2) at a level of 5,
# (b) one full group (4,1^6) at a level of 7 whose four, with one of the six, are a full group (1^5) at a level of 5;
# on moduli 3^K * 35 * q with a further factor q, the residues modulo q from small sets; some elements moved at random.
import sys, time, random
import math
import numpy as np
import rf, tp
forms = {}
def crtl(rs, ms):
    x, M = 0, 1
    for r, m in zip(rs, ms):
        for t in range(m):
            if (x + M * t) % m == r % m: x += M * t; break
        M *= m
    return x
if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time(); stats = {}; cnt = 0; kinds = {}
    while time.time() - t0 < secs:
        K = rng.choice([0, 1, 1, 2]); q = rng.choice([1, 1, 5, 7, 11, 13, 25, 49, 55, 77]); kind = rng.choice('ab')
        lev5 = 2 if q % 5 == 0 and rng.random() < 0.5 else 1; lev7 = 2 if q % 7 == 0 and rng.random() < 0.5 else 1
        ms = [3 ** K, 5, 7, q]; n = 3 ** K * 35 * q; ds = rf.divisors(n)
        pal = [rng.randrange(q) for _ in range(rng.choice([1, 1, 2, 3]))]
        r3 = [rng.randrange(3 ** K) for _ in range(10)]
        if rng.random() < 0.5: r3 = [rng.choice(r3[:2]) for _ in range(10)]
        if kind == 'a':
            r5 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]; r7 = [rng.choice([0, 0, 1, rng.randrange(7)]) for _ in range(10)]
            if rng.random() < 0.3: r7 = [0, 1, 2, 3, 4, 5, 6, 0, 0, 0]; rng.shuffle(r7)
        else:
            c = rng.randrange(5); oth = [x for x in range(5) if x != c]; t7 = rng.randrange(7); six = [x for x in range(7) if x != t7]
            r5 = oth + [c] * 6; r7 = [t7] * 4 + six
        rq = [rng.choice(pal) for _ in range(10)]
        X = [crtl([a, b, c7, d], ms) for a, b, c7, d in zip(r3, r5, r7, rq)]
        for _ in range(rng.choice([0, 0, 1, 2])):
            i = rng.randrange(10); X[i] = (X[i] + rng.choice([35, 5 * q, 7 * q, 3 ** K * 5, 3 ** K * 7, rng.randrange(n)])) % n
        f = tp.facts(X, n, ds); tp.check_ten(f, n, ds, stats); cnt += 1
        for i in np.nonzero(f['Npset'])[0]:
            D = [d for d in ds if d % 3 and f['bt'][d][i]]; g = 0
            for d in D: g = math.gcd(g, d)
            fg = dict(rf.factor(g)); assert g in D and set(fg) <= {5, 7} and 5 in fg, ('E2 form', X, n, g)
            forms[tuple(sorted(fg.items()))] = forms.get(tuple(sorted(fg.items())), 0) + 1
        if f['Np']: kinds[kind] = kinds.get(kind, 0) + 1
    print('least divisors met, as lists of (prime, exponent), with the number of signings:', forms)
    print('(U10) on built multisets of ten elements: %d checked in %d s, all assertions held; with N\' not empty by structure: %s; sets with N\' not empty %s; signings of N\' bad at more than one divisor prime to 3: %s; largest |N\'| %s' % (cnt, time.time() - t0, kinds, stats.get('U10_sets'), stats.get('U10_multi'), stats.get('Np_max')))
