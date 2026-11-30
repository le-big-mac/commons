# The fourth case of Theorem 1: the setting M with S_3, S_5, S_7 NOT pairwise disjoint; exact counts (referee's own).
# usage: rb_over.py SEED SECONDS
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
    assert len(set(T)) == len(T)
    return [sorted(T)] + [[i] for i in range(M) if i not in T]


def targeted(kind):
    S3 = [0, 1]
    S5 = [2, 3, 4, 5]
    if kind in ('A1', 'A2', 'A3', 'A4'):
        # S_3 apart, S_5 and S_7 with t common elements, all inside T_11; T_13 = S_3 + S_5 + Z with Z outside T_11
        t = int(kind[1])
        S7 = S5[:t] + list(range(6, 12 - t))
        union = S3 + S5 + list(range(6, 12 - t))
        rest = [i for i in range(M) if i not in union]
        fill = rng.sample(rest, 11 - len(union))
        T11 = union + fill
        out11 = [i for i in range(M) if i not in T11]
        T13 = S3 + S5 + rng.sample(out11, 3)
        T19 = rng.sample(S3 + S5 + out11, 3)
        T17 = rng.sample(out11, 5)
    elif kind == 'B4':
        # S_5 inside S_7; T_13 = S_3 + S_7 + one element outside T_11
        S7 = S5 + [6, 7]
        T11 = S3 + S7 + rng.sample(range(8, M), 3)
        out11 = [i for i in range(M) if i not in T11]
        T13 = S3 + S7 + rng.sample(out11, 1)
        T19 = rng.sample(S3 + S5 + out11, 3)
        T17 = rng.sample(out11, 5)
    elif kind == 'B3':
        # three common elements; T_13 = S_3 + S_5 + S_7
        S7 = S5[:3] + [6, 7, 8]
        T13 = S3 + S5 + [6, 7, 8]
        T11 = T13 + rng.sample(range(9, M), 2)
        out11 = [i for i in range(M) if i not in T11]
        T19 = rng.sample(S3 + S5 + out11, 3)
        T17 = rng.sample(out11, 5)
    elif kind == 'C':
        # S_7 meets both S_3 and S_5: only (3,5) is admissible
        S7 = [0, 2] + rng.sample(range(6, M), 4)
        T11 = S3 + S5 + rng.sample(range(6, M), 5)
        out11 = [i for i in range(M) if i not in T11]
        T13 = S3 + S5 + rng.sample(out11, 3)
        T19 = rng.sample(S3 + S5 + out11, 3)
        T17 = rng.sample(range(M), 5)
    else:
        # random: overlaps at random, classes mostly around the sets
        S3 = rng.sample(range(M), 2)
        S5 = rng.sample(range(M), 4)
        while True:
            S7 = rng.sample(sorted(set(S3 + S5)), rng.choice([1, 1, 2, 3, 4]))
            S7 = S7 + rng.sample([i for i in range(M) if i not in S7], 6 - len(S7))
            if set(S3) & set(S5) or set(S3) & set(S7) or set(S5) & set(S7):
                break
        u = list(dict.fromkeys(S3 + S5 + S7))
        if len(u) <= 11 and rng.random() < 0.7:
            T11 = u + rng.sample([i for i in range(M) if i not in u], 11 - len(u))
        else:
            T11 = rng.sample(range(M), 11)
        w = list(dict.fromkeys(S3 + S5))
        if len(u) <= 9 and rng.random() < 0.4:
            T13 = u + rng.sample([i for i in range(M) if i not in u], 9 - len(u))
        elif rng.random() < 0.7:
            T13 = w + rng.sample([i for i in range(M) if i not in w], 9 - len(w))
        else:
            T13 = rng.sample(range(M), 9)
        T19 = rng.sample(range(M), 3)
        T17 = rng.sample(range(M), 5)
    return dict(S3=S3, S5=S5, S7=S7, T11=T11, T13=T13, T17=T17, T19=T19)


kinds = ['A1', 'A3', 'B4', 'random', 'random', 'random', 'random', 'random']
best = {}
num = {}
it = 0
top = 0
while time.time() - t0 < limit:
    kind = kinds[it % len(kinds)]
    it += 1
    pl = targeted(kind)
    perm = list(range(M))
    rng.shuffle(perm)
    pl = {k: sorted(perm[i] for i in v) for k, v in pl.items()}
    blocks = {3: Bd.single_blocks(pl['S3']), 5: Bd.single_blocks(pl['S5']), 7: Bd.single_blocks(pl['S7']),
              11: big_blocks(pl['T11']), 13: big_blocks(pl['T13']), 17: big_blocks(pl['T17']), 19: big_blocks(pl['T19'])}
    res = [Bd.level1(blocks[p], p, rng) for p in PR]
    B, n = Bd.crt(res, list(PR))
    a = Bd.analyse(B, n)
    assert a['setting'] and not a['disjoint'], kind
    assert a['W'] == 246246, (kind, a['W'])
    assert a['union'] == a['count'] and a['other_outside_union'] == 0, kind
    for q in Bd.BIG:
        assert a['Z'][q] == a['formula'][q], (kind, q, a['Z'][q], a['formula'][q])
    assert a['Z'][11] <= 1020 and a['Z'][13] <= 278 and a['Z'][17] <= 20 and a['Z'][19] <= 6
    assert a['Z'][11] <= 1014, ("above the referee's sharper number for Z_11", B, n)
    assert a['count'] <= 247570, ("REFUTATION of the fourth case", B, n, a['count'])
    assert a['count'] <= 247556, ("above the referee's offer O1", B, n, a['count'])
    plain = a['W'] + sum(a['Z'].values())
    num[kind] = num.get(kind, 0) + 1
    rec = (a['count'], plain, tuple(a['Z'][q] for q in Bd.BIG), tuple(tuple(a['adm'][q]) for q in Bd.BIG), B, n)
    if kind not in best or rec[0] > best[kind][0]:
        best[kind] = rec
    top = max(top, a['count'])
for kind in dict.fromkeys(kinds):
    if kind in best:
        r = best[kind]
        print("  kind %s (%d multisets): largest count %d; plain sum 246246 + sum |Z_q| = %d; |Z_q| = %s; admissible pairs at 11, 13, 17, 19: %s\n      multiset %s on Z_%d"
              % (kind, num[kind], r[0], r[1], r[2], r[3], r[4], r[5]))
print("seed %d: %d multisets in the setting M with S_3, S_5, S_7 not pairwise disjoint; in every one: |W| = 246246, exact |Z_q| = the formula of M2 (c), (d), Bad = W u Z_q, |Z_11| <= 1014, |Z_13| <= 278, count <= 247570, and count <= 247556 (the referee's offer) (all asserted); the largest count met: %d; seconds %.0f"
      % (seed, sum(num.values()), top, time.time() - t0))
