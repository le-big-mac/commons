# Who has 248460 (the referee's offer): two further families beside (j, h) = (1, 0), (0, 1).
#  (c) (i) to (vi), (viii) and the level of 17 with structure ((3,3,1^15); 0): count == 248460 - j(j+1) - 2h
#  (d) (i) to (vii) and the level of 19 with structure ((1^19); 2), the two outside elements u, u' in one class modulo 19^2:
#      count == 248460 - j(j+1) - 2|{u, u'} n Y|;   with u, u' in two classes: |Z_19| = 0, count == 248456 - j(j+1)
# usage: rb_who.py SEED SECONDS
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


num = {}
n60 = {}
it = 0
while time.time() - t0 < limit:
    kind = ('c', 'd', 'd', 'd2')[it % 4]
    it += 1
    j = rng.choice([0, 0, 1, 2, 3])
    h = rng.choice([0, 0, 1, 2, 3])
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
    mods = list(PR)
    res = {}
    if kind == 'c':
        t = rng.sample(range(M), 6)
        blocks[17] = [t[:3], t[3:]] + [[i] for i in range(M) if i not in t]
        want = 248460 - j * (j + 1) - 2 * h
        wantZ = {11: 994, 13: 272, 17: 18, 19: 6}
    else:
        hh = rng.choice([0, 0, 1, 2])
        u = rng.sample(Y, hh) + rng.sample(S3 + S5 + R, 2 - hh)
        c1, c2 = rng.sample(range(19), 2)
        labs = list(range(19))
        rng.shuffle(labs)
        r = [None] * M
        for lab, i in zip(labs, [i for i in range(M) if i not in u]):
            r[i] = c1 + 19 * lab
        if kind == 'd':
            lab = rng.randrange(19)
            r[u[0]] = c2 + 19 * lab
            r[u[1]] = c2 + 19 * lab
            want = 248460 - j * (j + 1) - 2 * hh
            wantZ = {11: 994, 13: 272, 17: 20, 19: 4}
        else:
            l1, l2 = rng.sample(range(19), 2)
            r[u[0]] = c2 + 19 * l1
            r[u[1]] = c2 + 19 * l2
            want = 248456 - j * (j + 1)
            wantZ = {11: 994, 13: 272, 17: 20, 19: 0}
        res[19] = r
        mods[6] = 361
    rr = [res[p] if p in res else Bd.level1(blocks[p], p, rng) for p in PR]
    B, n = Bd.crt(rr, mods)
    a = Bd.analyse(B, n)
    assert a['setting'] and a['disjoint'] and a['W'] == 247170
    assert a['union'] == a['count'] and a['other_outside_union'] == 0
    assert a['Z'] == wantZ and a['Z'] == a['formula'], (kind, a['Z'], a['formula'])
    assert a['count'] == want, (kind, j, h, a['count'], want, B, n)
    num[kind] = num.get(kind, 0) + 1
    n60[kind] = n60.get(kind, 0) + (a['count'] == 248460)
print("seed %d: family (c), the level of 17 with ((3,3,1^15); 0): %d multisets, count == 248460 - j(j+1) - 2h in every one (asserted), 248460 met %d times; family (d), the level of 19 with ((1^19); 2), the two outside elements in one class: %d multisets, count == 248460 - j(j+1) - 2|{u,u'} n Y| (asserted), 248460 met %d times; the two outside elements in two classes: %d multisets, |Z_19| = 0 and count == 248456 - j(j+1) (asserted); seconds %.0f"
      % (seed, num.get('c', 0), n60.get('c', 0), num.get('d', 0), n60.get('d', 0), num.get('d2', 0), time.time() - t0))
