"""R1284: the weights of Lemma S1284 and Lemma S1284+ on the unions alone, by exact counts (r1284lib).
 twelve: a multiset A of twelve elements on a modulus prime to 3, cut into Y (eight) and Z (four) in several ways.
   ASSERTED: |N'(A)| in {0, 4, 6, 8}; W_Y(A, Z) = sum over theta in N'(A) of C(12, (12 + tau)/2) <= 6336, and
   W_Y <= 5544 unless |N'(A)| = 8; if |N'(A)| = 8 every signing of N'(A) has sum +-10 and tau != 0 (the step of
   Lemma S1284 for S_Y).
 sixteen: a multiset A of sixteen elements on a modulus prime to 3, cut into X (twelve) and Z (four) in several ways.
   ASSERTED: |N'(A)| <= 136; every signing of A outside F_0 that is bad at a power of 5 has sum +-10 (the sum is
   divisible by 5); Wt(A, Z) = sum over eta' in N'(A) of C(8, (8 + tau)/2) <= 7728 (so <= 8260); for one full group
   (4,4,4,2,2) or (6,4,2,2,2) on Z_5: Wt = 7168 exactly if Z is a class of four of the first, or lies in the class
   of six of the second, and less otherwise.
usage: t_weights.py twelve|sixteen|twelve-built seed seconds   (twelve-built: the structures with |N'| = 4 or 6)"""
import sys, random, time
from math import comb
import numpy as np
import r1284lib as L


def nprime(A, m, sg):
    acc = np.zeros(len(sg), dtype=bool); acc5 = np.zeros(len(sg), dtype=bool)
    for d in L.divisors(m):
        if d == 1: continue
        b = L.bad_at([a % d for a in A], d, sg)
        acc |= b
        if d in (5, 25, 125): acc5 |= b
    nz = sg.sum(axis=1) != 0
    return acc & nz, acc5 & nz


def gen_built12(rng):
    """twelve elements with N' of 4 or 6 signings, by the structures of Lemma N12's statement:
    (a) on Z_25: the groups (3,1,1,1,1) and (1,1,1,1,1); (b) on Z_25: a group (2,2,2,2,2) and two further elements in
    one subclass of another group; (c) on Z_35: a class of eight modulo 5 that is (2,1,1,1,1,1,1) modulo 7 and four
    single classes modulo 5 in the class of the two modulo 7 (twelve equal signs are bad at 35); about one in three
    with one residue redrawn"""
    kind = rng.choice('abc')
    if kind == 'a':
        m = 25; A = [0 + 5 * t for t in (0, 0, 0, 1, 2, 3, 4)] + [1 + 5 * t for t in (0, 1, 2, 3, 4)]
    elif kind == 'b':
        m = 25; A = [0 + 5 * t for t in (0, 0, 1, 1, 2, 2, 3, 3, 4, 4)] + [1 + 5 * rng.randrange(5)] * 2
    else:
        m = 35; A = []
        for r5, r7 in [(0, 0), (0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (1, 0), (2, 0), (3, 0), (4, 0)]:
            A.append(next(x for x in range(35) if x % 5 == r5 and x % 7 == r7))
    if rng.random() < 0.33: A[rng.randrange(12)] = rng.randrange(m)
    u = rng.choice([1, 2, 3, 4]) if m == 25 else 1; c = rng.randrange(m)
    A = [(u * a + c) % m for a in A]
    return m, A, [a % 5 for a in A]


def gen(k, rng):
    if k == 12 and BUILT: return gen_built12(rng)
    m = rng.choice([5, 5, 5, 25, 35, 35, 7, 175, 55] if k == 16 else [5, 5, 25, 35, 35, 7, 175, 55, 385])
    kind = rng.random()
    lists = {16: [[4, 4, 4, 2, 2], [6, 4, 2, 2, 2], [8, 2, 2, 2, 2], [4, 4, 4, 2, 2], [6, 4, 2, 2, 2]], 12: [[4, 2, 2, 2, 2]]}[k]
    if kind < 0.55 and m % 5 == 0:
        l = rng.choice(lists); cl = list(range(5)); rng.shuffle(cl)
        r5 = [cl[i] for i, s in enumerate(l) for _ in range(s)]
        if kind < 0.1:
            j = rng.randrange(k); r5[j] = rng.randrange(5)      # one element moved
    elif kind < 0.7 and m % 5 == 0:
        # odd structures: two groups on Z_25, or classes of odd sizes
        r5 = [rng.randrange(5) for _ in range(k)]
    else:
        r5 = [rng.choice([0, 0, 1, 2, 3, 4]) for _ in range(k)]
    A = []
    for i in range(k):
        x = 0; mod = 1
        if m % 5 == 0:
            q = 25 if m % 25 == 0 else 5
            r = r5[i] if q == 5 else r5[i] + 5 * (rng.randrange(5) if rng.random() < 0.5 else 0)
            x = r; mod = q
        for q in (7, 11):
            if m % q == 0:
                if rng.random() < 0.5: r = (i // 2) % q
                else: r = rng.choice([0, 0, 0, 1, 2, 3, 4, 5, 6][:q + 2]) % q
                for y in range(x, mod * q, mod):
                    if y % q == r: x = y; break
                mod *= q
        A.append(x)
    return m, A, r5


if __name__ == '__main__':
    which, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    k = {'twelve': 12, 'sixteen': 16, 'twelve-built': 12}[which]
    BUILT = which == 'twelve-built'
    rng = random.Random(seed); t0 = time.time(); sg = L.signs(k); tot = sg.sum(axis=1)
    wtab = {t: (comb(12, (12 + t) // 2) if k == 12 else comb(8, (8 + t) // 2)) for t in (-4, -2, 0, 2, 4)}
    wvec = np.zeros(9, dtype=np.int64)
    for t, v in wtab.items(): wvec[t + 4] = v
    cnt = 0; cuts = 0; best = (0, None); bestn = 0; byn = {}; exact = 0
    while time.time() - t0 < secs:
        m, A, r5 = gen(k, rng)
        np_, n5 = nprime(A, m, sg)
        nN = int(np_.sum()); cnt += 1; bestn = max(bestn, nN)
        if k == 12: assert nN in (0, 4, 6, 8), (m, A, nN)
        else: assert nN <= 136, (m, A, nN)
        assert (np.abs(tot[n5]) == 10).all(), ('sum of a signing bad at a power of 5', m, A)
        idx = np.flatnonzero(np_)
        if k == 12 and nN == 8: assert (np.abs(tot[idx]) == 10).all(), (m, A)
        sizes = sorted([r5.count(c) for c in set(r5)], reverse=True) if m in (5,) else None
        for trial in range(6):
            if trial == 0: Z = list(range(k - 4, k))
            elif trial == 1: Z = list(range(4))
            else: Z = rng.sample(range(k), 4)
            tau = -sg[idx][:, Z].sum(axis=1) if nN else np.zeros(0, dtype=np.int64)
            W = int(wvec[tau + 4].sum()) if nN else 0
            cuts += 1
            if k == 12:
                assert W <= 6336 and (W <= 5544 or nN == 8), (m, A, Z, W)
                if nN == 8: assert (tau != 0).all(), (m, A, Z)
            else:
                assert W <= 7728, (m, A, Z, W)
                if sizes in ([4, 4, 4, 2, 2], [6, 4, 2, 2, 2]):
                    zc = sorted(r5[z] for z in Z)
                    inside = zc[0] == zc[3] and r5.count(zc[0]) in ((4,) if sizes == [4, 4, 4, 2, 2] else (6,))
                    assert (W == 7168) == inside and W <= 7168, (m, A, Z, W, sizes)
                    exact += W == 7168
            key = nN
            if key not in byn or W > byn[key]: byn[key] = W
            if W > best[0]: best = (W, (m, A, Z))
    print('%s elements, seed %d: %d multisets, %d cuts, no assertion failed; largest |N\'| met: %d; largest weight met: %d at %s' % (which, seed, cnt, cuts, bestn, best[0], best[1]))
    if k == 16: print('   cuts of one full group (4,4,4,2,2) or (6,4,2,2,2) on Z_5 with weight 7168: %d' % exact)
    print('   largest weight by |N\'|: %s' % ', '.join('%d: %d' % kv for kv in sorted(byn.items())))
    print('%d s' % (time.time() - t0))
