# Referee's count for Fact W8, T16's Lemma S8 and R866's Lemma L8 on multisets of eight elements.
# usage: w8r.py all N        every multiset of eight elements of Z_N that contains 0
#        w8r.py random N SEED NREP
import sys, time, random, itertools
import numpy as np
from rlib86 import divisors, v3, forms, signs, sums, split_level, three_split, crt

W8 = {(6, 2): 40, (4, 4): 36, (6, 1, 1): 30, (4, 2, 2): 24, (5, 3): 20, (3, 3, 2): 8, (7, 1): 0, (5, 2, 1): 0, (4, 3, 1): 0}
S8M = {(6, 2): 40, (5, 3): 6, (4, 3, 1): 0, (4, 2, 2): 24, (3, 3, 2): 4}
SPLITS = list(W8)


def main():
    mode, n = sys.argv[1], int(sys.argv[2])
    t0 = time.time()
    k = v3(n)
    divs = divisors(n)
    FR = {d: forms(list(range(n)), d) for d in divs}
    S = signs(8)
    s8 = sums(8)
    zero = s8 == 0
    st = {sp: {'multisets': 0, 'max w': 0, 'max O': 0, 'max O+w': 0} for sp in SPLITS}
    nosplit = 0
    twolevels = 0

    def check(Y):
        nonlocal nosplit, twolevels
        j = split_level(Y, n)
        if j is None:
            nosplit += 1
            return
        sp = three_split(Y, n)
        idx = np.array(Y)
        lev = [np.zeros(256, dtype=bool) for _ in range(k + 1)]
        for d in divs:
            lev[v3(d)] |= ~((S @ FR[d][idx]).any(axis=1))
        ge = np.zeros(256, dtype=bool)
        for v in range(j, k + 1):
            ge |= lev[v]
        lo = np.zeros(256, dtype=bool)
        for v in range(0, j):
            lo |= lev[v]
        w = int((ge & zero).sum())
        O = (ge | lo) & ~zero
        nO = int(O.sum())
        r = st[sp]
        r['multisets'] += 1
        r['max w'] = max(r['max w'], w)
        r['max O'] = max(r['max O'], nO)
        r['max O+w'] = max(r['max O+w'], nO + w)
        # Fact W8
        assert w <= W8[sp], ('Fact W8', Y, sp, w)
        if sp == (4, 4):
            assert nO == 0, ('Fact W8, (4,4)', Y)
        # T16's Lemma S8
        assert nO <= 8 and not (lo & ~zero).any(), ('S8', Y)
        if sp in ((7, 1), (4, 4), (5, 2, 1)):
            assert nO == 0, ('S8, O empty', Y, sp)
        if sp in S8M:
            assert w <= S8M[sp], ('S8, M', Y, sp, w)
        if sp == (6, 2):
            assert nO <= 4
        if sp == (6, 1, 1):
            assert nO + w <= 8
        if sp in ((4, 3, 1), (3, 3, 2)):
            assert nO <= 6
        if nO:
            assert 2 * w + 22 * nO <= 224
            # R866's Lemma L8
            levs = set()
            for i in np.nonzero(O)[0]:
                ls = [v for v in range(k + 1) if lev[v][i]]
                assert len(ls) == 1 and ls[0] >= j, ('L8: one level', Y, ls)
                levs.add(ls[0])
            m = min(levs)
            gm = np.zeros(256, dtype=bool)
            for v in range(m, k + 1):
                gm |= lev[v]
            assert int((gm & zero).sum()) <= (16 if sp == (6, 2) else 24), ('L8: at or above m', Y)
            if sp == (6, 2):
                assert len(levs) == 1 and m > j
            else:
                assert w <= 24, ('w_Y <= 24 with O, not (6,2)', Y, sp, w)
            if len(levs) > 1:
                assert sp == (3, 3, 2), ('two levels outside (3,3,2)', Y, sp)
                twolevels += 1

    if mode == 'all':
        cnt = 0
        for rest in itertools.combinations_with_replacement(range(n), 7):
            check([0] + list(rest))
            cnt += 1
        print('Z_%d: every multiset of eight elements that contains 0: %d (%d without a split level)' % (n, cnt, nosplit))
    else:
        seed, nrep = int(sys.argv[3]), int(sys.argv[4])
        rng = random.Random(seed)
        M = n // 3 ** k
        cnt = 0
        while cnt < nrep and time.time() - t0 < 600:
            sp = rng.choice(SPLITS)
            j = rng.randint(1, k)
            pool = [rng.randrange(M) for _ in range(rng.choice([1, 1, 2, 2, 3, 5]))]
            digits = rng.sample([0, 1, 2], len(sp))
            Y = []
            for size, dg in zip(sp, digits):
                pairs = size % 2 == 0 and rng.random() < 0.6
                nat = size // 2 if pairs else size
                p0 = rng.choice([0.2, 0.5, 0.8, 1.0])
                for _ in range(nat):
                    hi = 0
                    for t in range(j, k):
                        if rng.random() > p0:
                            hi += rng.randint(0, 2) * 3 ** t
                    r3 = (dg * 3 ** (j - 1) + hi) % 3 ** k
                    Y += [crt([(r3, 3 ** k), (rng.choice(pool), M)])] * (2 if pairs else 1)
            check(Y)
            cnt += 1
        print('Z_%d seed %d: %d random multisets of eight elements, the 3-split drawn first' % (n, seed, cnt))
    for sp in SPLITS:
        print('   %-10s %s   (Fact W8: %d)' % (sp, st[sp], W8[sp]))
    print('   multisets with signings of O on two levels: %d; every assertion held (Fact W8, Lemma S8, Lemma L8); %d s' % (twolevels, time.time() - t0))


main()
