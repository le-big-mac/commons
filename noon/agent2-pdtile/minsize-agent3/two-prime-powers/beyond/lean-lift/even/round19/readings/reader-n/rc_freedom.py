"""Item 2 of the brief, the freedoms that a list of kinds might forget: the LEVEL at which a structure stands, further
splitting above that level, and further primes (19, 23) in the modulus.  For random kinds of my list (rc_kinds, mode T2):
a multiset with the eight conditions is built in each variant, its bad signings are counted from the definition
(rc_lib, exact, every divisor), and the set is compared, signing by signing, with the set that the kind alone gives
(the nine sets as conditions on signs).  For some, lifts to twice the modulus are counted from the definition too and
compared with 2*count - overlap.
usage: rc_freedom.py SEED NKINDS"""
import sys, time, random, json
import numpy as np
import rc_lib as L
import rc_kinds as K

M = 19
seed, nk = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(seed)
kinds, total = K.list_kinds('T2')
keys = sorted(kinds)


def crt_list(reslist, mods):
    out = []
    for j in range(M):
        b, n = K.crt([r[j] for r in reslist], mods)
        out.append(b)
    return out, n


def variant(B0, name):
    n0 = 255255
    ps = [3, 5, 7, 11, 13, 17]
    if name.startswith('above:'):          # random digits above level 1 at the primes named
        e = 1
        for p in name.split(':')[1].split('.'):
            e *= int(p)
        return [b + n0 * rng.randrange(e) for b in B0], n0 * e
    if name.startswith('level2:'):         # the structure moved to level 2 at the primes named (one class modulo p)
        up = [int(p) for p in name.split(':')[1].split('.')]
        res, mods = [], []
        for p in ps:
            if p in up:
                c = rng.randrange(p)
                res.append([c + p * (b % p) for b in B0])
                mods.append(p * p)
            else:
                res.append([b % p for b in B0])
                mods.append(p)
        return crt_list(res, mods)
    if name.startswith('more:'):           # further primes: 19d (nineteen classes), 19r (random), 19o (one class), 23r
        res, mods = [[b % p for b in B0] for p in ps], list(ps)
        for w in name.split(':')[1].split('.'):
            q, how = int(w[:-1]), w[-1]
            if how == 'd':
                perm = list(range(q))
                rng.shuffle(perm)
                r = perm[:M]
            elif how == 'r':
                r = [rng.randrange(q) for _ in range(M)]
            else:
                c = rng.randrange(q)
                r = [c] * M
            res.append(r)
            mods.append(q)
        return crt_list(res, mods)
    raise ValueError(name)


VARS = ['above:3', 'above:5.7', 'above:11.13.17', 'above:3.5.7.11.13.17', 'level2:3', 'level2:5.7', 'level2:3.5.7', 'level2:11.13',
        'level2:17', 'level2:3.5.7.11.13.17', 'more:19d', 'more:19r', 'more:19o', 'more:23r', 'more:19r.23r', 'more:19d.23r']
t00 = time.time()
nall = nbad = nlift = nliftbad = 0
for rep in range(nk):
    i = rng.randrange(len(keys))
    X, z, T, size = kinds[keys[i]]
    B0, n0 = K.build(X, z, T, 'T2', rng)
    sets = K.described(X, z, T, 'T2')
    un = np.zeros(1 << M, dtype=bool)
    for s in sets.values():
        un |= s
    for name in ([VARS[rep % len(VARS)], VARS[(rep * 7 + 3) % len(VARS)]]):
        t0 = time.time()
        B, n = variant(B0, name)
        mask, per = L.bad_mask(B, n)
        eq = bool(np.array_equal(mask, un))
        nall += 1
        nbad += not eq
        rec = {'kind': i, 'variant': name, 'n': n, 'divisors': len(L.divisors(n)), 'B': B, 'count': int(mask.sum()),
               'equal_to_the_set_of_the_kind': eq, 'divs': {str(d): int(per[d].size) for d in sorted(per)}}
        if len(L.divisors(n)) <= 150:
            ov = L.overlaps(mask)
            ov2 = ov.copy()
            ov2[0] = ov2[K.ALL1] = 1 << 40
            ts = [int(np.argmin(ov2)), rng.randrange(1, K.ALL1)]
            rec['lifts'] = []
            for t in ts:
                m2, p2 = L.bad_mask(K.lift(B, n, t), 2 * n)
                ok = int(m2.sum()) == 2 * int(mask.sum()) - int(ov[t])
                nlift += 1
                nliftbad += not ok
                rec['lifts'].append([t, int(m2.sum()), 2 * int(mask.sum()) - int(ov[t]), ok])
        rec['sec'] = round(time.time() - t0, 1)
        print(json.dumps(rec))
        sys.stdout.flush()
print('SUMMARY: %d multisets in the variants; bad set different from the set of the kind: %d; lifts counted from the definition: '
      '%d, different from 2*count - overlap: %d; %.0f s' % (nall, nbad, nlift, nliftbad, time.time() - t00))
