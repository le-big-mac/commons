# Tests of Theorem 2 by exact counts (referee's own).  usage: rb_kind.py SEED FAMILY SECONDS
#  FAMILY 'jh'    : systems of the kind on Z_4849845 for every (j, h), 0 <= j, h <= 3, REPS of each
#  FAMILY 'broken': (i) to (viii) with one of them changed
import sys, time, random
import rb_cnt as C
import rb_build as Bd

seed = int(sys.argv[1])
family = sys.argv[2]
limit = float(sys.argv[3])
rng = random.Random(seed)
t0 = time.time()
M = 21
PR = (3, 5, 7, 11, 13, 17, 19)


def plan(j, h):
    """index sets before the random relabelling: S3, S5, S7, T11, T13, T17, T19"""
    S3 = [0, 1]
    S5 = [2, 3, 4, 5]
    Y = [6, 7, 8, 9, 10]
    R = list(range(11, 21))  # the ten single elements of 11
    Z = rng.sample(Y, j) + rng.sample(R, 3 - j)
    T19 = rng.sample(Y, h) + rng.sample(S3 + S5 + R, 3 - h)
    T17 = rng.sample(range(M), 5)
    S7 = rng.sample(Y + R, 6)
    return dict(S3=S3, S5=S5, S7=S7, T11=S3 + S5 + Y, T13=S3 + S5 + Z, T17=T17, T19=T19)


def relabel(pl):
    perm = list(range(M))
    rng.shuffle(perm)
    return {k: sorted(perm[i] for i in v) for k, v in pl.items()}


def big_blocks(T):
    return [sorted(T)] + [[i] for i in range(M) if i not in T]


def build_level1(blocks_by_prime):
    res = [Bd.level1(blocks_by_prime[p], p, rng) for p in PR]
    return Bd.crt(res, list(PR))


def check_M(a, tag):
    """the exact W, Z_q against Proposition M1's number and the formula of M2 (c), (d); Bad = W u Z_q"""
    assert a['setting'], tag
    assert a['W'] == 246246 + 924 * a['disjoint'], (tag, a['W'])
    assert a['union'] == a['count'] and a['other_outside_union'] == 0, tag
    for q in Bd.BIG:
        assert a['Z'][q] == a['formula'][q], (tag, q, a['Z'][q], a['formula'][q])


if family == 'jh':
    reps = 0
    met = {}
    while time.time() - t0 < limit:
        reps += 1
        for j in range(4):
            for h in range(4):
                pl = relabel(plan(j, h))
                blocks = {3: Bd.single_blocks(pl['S3']), 5: Bd.single_blocks(pl['S5']), 7: Bd.single_blocks(pl['S7']),
                          11: big_blocks(pl['T11']), 13: big_blocks(pl['T13']), 17: big_blocks(pl['T17']), 19: big_blocks(pl['T19'])}
                B, n = build_level1(blocks)
                a = Bd.analyse(B, n)
                check_M(a, (j, h))
                jh = Bd.theorem2_data(B, n, a['S'])
                assert jh == (j, h), (jh, j, h)
                want = 248462 - j * (j + 1) - 2 * h
                assert a['count'] == want, ("REFUTATION of the count formula", B, n, a['count'], want)
                assert a['Z'] == {11: 994, 13: 272, 17: 20, 19: 6}
                met[(j, h)] = met.get((j, h), 0) + 1
                if reps == 1:
                    print("  (j, h) = (%d, %d): count %d = 248462 - %d; by the least divisor %s" % (j, h, a['count'], j * (j + 1) + 2 * h, a['least']))
                    if (j, h) in ((0, 0), (0, 1), (1, 0)):
                        print("     the multiset: %s" % B)
                    sys.stdout.flush()
    print("seed %d, family jh: %d systems of the kind on Z_4849845, %d of each (j, h); in every one: the structures read from the multiset give (i) to (viii) and the planned (j, h); |W| = 247170; |Z_q| exact = 994, 272, 20, 6 = the formula of M2 (c), (d); Bad = W u Z_11 u Z_13 u Z_17 u Z_19; count == 248462 - j(j+1) - 2h (all asserted); seconds %.0f"
          % (seed, sum(met.values()), reps, time.time() - t0))

if family == 'broken':
    kinds = ['17: (3,3,1^15)', '19: ((1^19);2) at level 2', '13: S_5 not in T_13', '11: S_5 not in T_11', '11: S_3,S_7 in T_11',
             '13: S_3,S_7 in T_13', '11: (9,3,1^9)', '13: (7,3,1^11)', '17: ((1^17);4) at level 2', '19: T_19 of 2, ((2,1^17);1) -> level 2',
             '11: (10,2,1^9)', '13: (8,2,1^11)', '17: (4,2,1^15)', '11: ((1^11);10) at level 2']
    best = {}
    ncount = 0
    worst = 0
    it = 0
    while time.time() - t0 < limit:
        kind = kinds[it % len(kinds)]
        it += 1
        j = rng.choice([0, 0, 0, 1])
        h = rng.choice([0, 0, 0, 1])
        pl = plan(j, h)
        mods = list(PR)
        blocks = {3: Bd.single_blocks(pl['S3']), 5: Bd.single_blocks(pl['S5']), 7: None,
                  11: big_blocks(pl['T11']), 13: big_blocks(pl['T13']), 17: big_blocks(pl['T17']), 19: big_blocks(pl['T19'])}
        special = {}
        Y = [6, 7, 8, 9, 10]
        R = list(range(11, 21))
        if kind == '17: (3,3,1^15)':
            t = rng.sample(range(M), 6)
            blocks[17] = [t[:3], t[3:]] + [[i] for i in range(M) if i not in t]
        elif kind == '19: ((1^19);2) at level 2':
            u = rng.sample(range(M), 2)
            special[19] = ('outside', u, None)
        elif kind == '17: ((1^17);4) at level 2':
            u = rng.sample(range(M), 4)
            special[17] = ('outside', u, rng.choice([[4], [2, 2]]))
        elif kind == '11: ((1^11);10) at level 2':
            u = rng.sample(range(M), 10)
            special[11] = ('outside', u, rng.choice([[10], [6, 4], [8, 2], [4, 4, 2]]))
        elif kind == '19: T_19 of 2, ((2,1^17);1) -> level 2':
            u = rng.sample(range(M), 3)
            special[19] = ('T2', u, None)
        elif kind == '13: S_5 not in T_13':
            T = pl['S3'] + rng.sample(pl['S5'], 3) + rng.sample(Y + R, 4)
            blocks[13] = big_blocks(T)
        elif kind == '11: S_5 not in T_11':
            T = pl['S3'] + rng.sample(pl['S5'], 3) + rng.sample(Y + R, 6)
            blocks[11] = big_blocks(T)
        elif kind == '11: S_3,S_7 in T_11':
            S7 = rng.sample(Y + R, 6)
            pl['S7'] = S7
            T = pl['S3'] + S7 + rng.sample([i for i in range(2, M) if i not in S7], 3)
            blocks[11] = big_blocks(T)
        elif kind == '13: S_3,S_7 in T_13':
            S7 = rng.sample(Y + R, 6)
            pl['S7'] = S7
            T = pl['S3'] + S7 + rng.sample([i for i in range(2, M) if i not in S7], 1)
            blocks[13] = big_blocks(T)
        elif kind in ('11: (9,3,1^9)', '11: (10,2,1^9)'):
            small = 3 if '9,3' in kind else 2
            T = pl['T11'][:10] if small == 2 else pl['T11'][:9]
            rest = [i for i in range(M) if i not in T]
            t2 = rng.sample(rest, small)
            blocks[11] = [T, t2] + [[i] for i in rest if i not in t2]
        elif kind in ('13: (7,3,1^11)', '13: (8,2,1^11)'):
            small = 3 if '7,3' in kind else 2
            T = pl['T13'][:7] if small == 3 else pl['T13'][:8]
            rest = [i for i in range(M) if i not in T]
            t2 = rng.sample(rest, small)
            blocks[13] = [T, t2] + [[i] for i in rest if i not in t2]
        elif kind == '17: (4,2,1^15)':
            t = rng.sample(range(M), 6)
            blocks[17] = [t[:4], t[4:]] + [[i] for i in range(M) if i not in t]
        blocks[7] = Bd.single_blocks(pl['S7'])
        res = []
        for p in PR:
            if p in special:
                what, u, split = special[p]
                r = [None] * M
                if what == 'outside':
                    # level 1: two classes; level 2: the class of the others is a full group of single elements
                    c1, c2 = rng.sample(range(p), 2)
                    rest = [i for i in range(M) if i not in u]
                    assert len(rest) == p
                    labs = list(range(p))
                    rng.shuffle(labs)
                    for lab, i in zip(labs, rest):
                        r[i] = c1 + p * lab
                    if split is None:
                        split = [len(u)]
                    labs2 = rng.sample(range(p), len(split))
                    pos = 0
                    for lab, s in zip(labs2, split):
                        for i in u[pos:pos + s]:
                            r[i] = c2 + p * lab
                        pos += s
                else:  # 'T2': level 1: classes (20, 1) ; level 2 inside the twenty: (2, 1^18)
                    c1, c2 = rng.sample(range(p), 2)
                    one = u[0]
                    pair = u[1:]
                    r[one] = c2 + p * rng.randrange(p)
                    rest = [i for i in range(M) if i != one and i not in pair]
                    labs = list(range(p))
                    rng.shuffle(labs)
                    for i in pair:
                        r[i] = c1 + p * labs[0]
                    for lab, i in zip(labs[1:], rest):
                        r[i] = c1 + p * lab
                res.append(r)
                mods[PR.index(p)] = p * p
            else:
                res.append(Bd.level1(blocks[p], p, rng))
        B, n = Bd.crt(res, mods)
        a = Bd.analyse(B, n)
        check_M(a, kind)
        jh = Bd.theorem2_data(B, n, a['S'])
        ncount += 1
        if jh is not None:
            want = 248462 - jh[0] * (jh[0] + 1) - 2 * jh[1]
            assert a['count'] == want, ("REFUTATION of the count formula", B, n, a['count'], want)
        else:
            assert a['count'] <= 248460, ("REFUTATION: 248462 or more without (i) to (viii)", B, n, a['count'])
        plain = a['W'] + sum(a['Z'].values())
        key = kind
        rec = (a['count'], plain, tuple(a['Z'][q] for q in Bd.BIG), jh, tuple(a['struct'][q] for q in Bd.BIG), B, n)
        if key not in best or rec[0] > best[key][0]:
            best[key] = rec
        worst = max(worst, a['count'])
    for key in kinds:
        if key in best:
            r = best[key]
            print("  %s: largest count %d (plain sum |W| + sum |Z_q| = %d; |Z_q| = %s; (j, h) by Theorem 2's reading: %s)\n      structures at 11, 13, 17, 19 (level, single elements, T-pieces, U-pieces): %s\n      multiset %s on Z_%d"
                  % (key, r[0], r[1], r[2], r[3], r[4], r[5], r[6]))
    print("seed %d, family broken: %d multisets in the setting M with pairwise disjoint S_3, S_5, S_7; in every one: |W| = 247170, exact |Z_q| = the formula of M2 (c), (d), Bad = W u Z_q, count <= 248460 unless (i) to (viii) hold and then count == 248462 - j(j+1) - 2h (all asserted); largest count %d; seconds %.0f"
          % (seed, ncount, worst, time.time() - t0))
