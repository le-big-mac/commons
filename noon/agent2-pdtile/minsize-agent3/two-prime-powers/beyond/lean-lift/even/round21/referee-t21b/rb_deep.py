# Theorem 2's count with (i) to (viii) on moduli with squares of primes: the single structures at level 2, or at level 1
# with the large class split again at level 2 (further live levels of 3, 5, 7; a second live level of 11).
# usage: rb_deep.py SEED SECONDS      (referee's own)
import sys, time, random
import rb_cnt as C
import rb_build as Bd

seed = int(sys.argv[1])
limit = float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
M = 21
PR = (3, 5, 7, 11, 13, 17, 19)


def big_blocks(T):
    return [sorted(T)] + [[i] for i in range(M) if i not in T]


met = {}
modes = {}
second11 = 0
live2 = {}
n_sys = 0
while time.time() - t0 < limit:
    j = rng.randrange(4)
    h = rng.randrange(4)
    S3 = [0, 1]
    S5 = [2, 3, 4, 5]
    Y = [6, 7, 8, 9, 10]
    R = list(range(11, 21))
    Z = rng.sample(Y, j) + rng.sample(R, 3 - j)
    T19 = rng.sample(Y, h) + rng.sample(S3 + S5 + R, 3 - h)
    T17 = rng.sample(range(M), 5)
    S7 = rng.sample(Y + R, 6)
    blocks = {3: Bd.single_blocks(S3), 5: Bd.single_blocks(S5), 7: Bd.single_blocks(S7), 11: big_blocks(S3 + S5 + Y),
              13: big_blocks(S3 + S5 + Z), 17: big_blocks(T17), 19: big_blocks(T19)}
    Q = rng.sample(PR, rng.choice([1, 2, 2, 3]))
    if rng.random() < 0.5 and 11 not in Q:
        Q[0] = 11
    res = []
    mods = []
    for p in PR:
        lab = Bd.level1(blocks[p], p, rng)
        if p not in Q:
            res.append(lab)
            mods.append(p)
            continue
        mode = rng.choice(['structure at level 2', 'large class split at level 2'])
        if mode == 'structure at level 2':
            c = rng.randrange(p)
            r = [c + p * lab[i] for i in range(M)]
        else:
            big = blocks[p][0]
            if len(big) >= p and rng.random() < 0.7:
                # every class of the second level occupied: a further live level
                digs = list(range(p)) + [rng.randrange(p) for _ in range(len(big) - p)]
                rng.shuffle(digs)
            else:
                digs = [rng.randrange(p) for _ in big]
            dig = {i: rng.randrange(p) for i in range(M)}
            for i, x in zip(big, digs):
                dig[i] = x
            r = [lab[i] + p * dig[i] for i in range(M)]
        modes[(p, mode)] = modes.get((p, mode), 0) + 1
        res.append(r)
        mods.append(p * p)
    B, n = Bd.crt(res, mods)
    a = Bd.analyse(B, n)
    assert a['setting'] and a['disjoint']
    assert a['W'] == 247170, a['W']
    assert a['union'] == a['count'] and a['other_outside_union'] == 0
    for q in Bd.BIG:
        assert a['Z'][q] == a['formula'][q], (q, a['Z'][q], a['formula'][q])
    assert a['Z'] == {11: 994, 13: 272, 17: 20, 19: 6}, a['Z']
    jh = Bd.theorem2_data(B, n, a['S'])
    assert jh == (j, h), (jh, j, h)
    want = 248462 - j * (j + 1) - 2 * h
    assert a['count'] == want, ("REFUTATION of the count formula", B, n, a['count'], want)
    for p in PR:
        lv = C.live_levels(B, p, n)
        if len(lv) > 1:
            live2[p] = live2.get(p, 0) + 1
    met[(j, h)] = met.get((j, h), 0) + 1
    n_sys += 1
print("seed %d: %d multisets with (i) to (viii) on moduli 4849845 times one to three of its primes; modes %s; two live levels of a prime: %s; (j, h) met: %s; in every one: |W| = 247170, exact |Z_q| = 994, 272, 20, 6 = the formula, Bad = W u Z_q, count == 248462 - j(j+1) - 2h (all asserted); seconds %.0f"
      % (seed, n_sys, sorted(modes.items()), sorted(live2.items()), sorted(met.items()), time.time() - t0))
