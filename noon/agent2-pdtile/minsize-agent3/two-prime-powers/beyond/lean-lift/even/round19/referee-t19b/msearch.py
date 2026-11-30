# msearch.py MODE SEED SECONDS -- referee: a search in the MODEL (the sets of Propositions M1 and M2 as stated; no
# count from the definition here).  Configurations: S_3, S_5, S_7 (any sets of 2, 4, 6 elements) and at each of
# 11, 13, 17, 19 a structure (single elements, T-pieces, U-pieces) or none.  From random starts, exchanges of two
# elements (in the structure of one prime, or in and out of one S_p) are kept when the count does not fall.
# In every configuration visited the statements of my part are asserted on the model's sets.
# MODE near: walks of one to eight exchanges from configurations with (iv) to (vi) (no climbing).  MODE any: no restriction.  MODE nd: S_3, S_5, S_7 never pairwise disjoint.  MODE top: starts near the top structures.
import sys
import time
import random
import rt19 as R
import zmine

MODE, SEED, SECONDS = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(SEED)
t0 = time.time()
ALL = list(range(19))
STRUCT = {q: [s for s in zmine.structures(q)] for q in (11, 13, 17, 19)}
VAL = {q: {s: zmine.values(q, *s)[5] for s in STRUCT[q]} for q in (11, 13, 17, 19)}
RANK = {q: sorted(STRUCT[q], key=lambda s: -VAL[q][s]) for q in (11, 13, 17, 19)}


def rand_struct(q):
    r = rng.random()
    if r < 0.1:
        return None
    if MODE == 'top' or r < 0.55:
        k, T, U = RANK[q][min(int(rng.expovariate(0.9)), len(RANK[q]) - 1)]
    else:
        k, T, U = rng.choice(STRUCT[q])
    a = rng.sample(ALL, 19)
    pos = 0
    Tp, Up = [], []
    for t in T:
        Tp.append(frozenset(a[pos:pos + t]))
        pos += t
    for u in U:
        Up.append(frozenset(a[pos:pos + u]))
        pos += u
    return (1, frozenset(a[pos:]), Tp, Up)


def rand_S():
    while True:
        if MODE == 'nd' or rng.random() < 0.3:
            S = {3: frozenset(rng.sample(ALL, 2)), 5: frozenset(rng.sample(ALL, 4)), 7: frozenset(rng.sample(ALL, 6))}
        else:
            a = rng.sample(ALL, 12)
            S = {3: frozenset(a[:2]), 5: frozenset(a[2:6]), 7: frozenset(a[6:])}
        if MODE != 'nd' or not disjoint(S):
            return S


def disjoint(S):
    return not (S[3] & S[5] or S[3] & S[7] or S[5] & S[7])


def swap_struct(st, x, y):
    a, sg, Tp, Up = st
    f = lambda s: frozenset((y if e == x else (x if e == y else e)) for e in s)
    return (a, f(sg), [f(t) for t in Tp], [f(u) for u in Up])


def move(S, Q):
    S, Q = dict(S), dict(Q)
    r = rng.random()
    if r < 0.35:
        p = rng.choice((3, 5, 7))
        x = rng.choice(sorted(S[p]))
        y = rng.choice([e for e in ALL if e not in S[p]])
        S[p] = (S[p] - {x}) | {y}
    elif r < 0.97:
        q = rng.choice([q for q in (11, 13, 17) if Q[q] is not None] or [19])
        if Q[q] is not None:
            x, y = rng.sample(ALL, 2)
            Q[q] = swap_struct(Q[q], x, y)
    else:
        q = rng.choice((11, 13, 17, 19))
        Q[q] = rand_struct(q)
    return S, Q


stat = {'configurations': 0, 'starts': 0, 'disjoint': 0, 'not disjoint': 0}
best = {}
best_nd = {}
maxz = {'d11': 0, 'd13': 0, 'n11': 0, 'n13': 0, 17: 0, 19: 0, 'u4d': 0, 'u4n': 0}
second = {'d11': 0, 'd13': 0}
seen65524 = {'a': 0, 'b': 0}
n65526 = 0
by_absent = {'no 17': 0, 'no 13': 0, 'no 11': 0, 'no 11, no 13': 0, 'no 13, no 17': 0, 'no 11, no 17': 0, 'none of 11, 13, 17': 0}


def model(S, Q):
    """as rt19.model_count, and the sum of the sizes of the sets F_q(P; v, e) for each q"""
    disj = disjoint(S)
    Zs, psum = {}, {}
    for q in (11, 13, 17, 19):
        z = set()
        n = 0
        for s in R.Zq_parts(Q[q], S).values():
            z |= s
            n += len(s)
        Zs[q] = z
        psum[q] = n     # F(P; v, e) and F(P; -v, -e) are negatives of each other: each normalised index stands in two parts
    U = Zs[11] | Zs[13] | Zs[17] | Zs[19]
    out = sum(1 for i in U if not R.in_W(i, S, disj))
    return 64922 + 252 * disj + 2 * out, {q: 2 * len(Zs[q]) for q in Zs}, 2 * len(U), Zs, psum


def evaluate(S, Q):
    global n65526
    cnt, zsz, u4, Zs, psum = model(S, Q)
    assert psum == zsz, ('the sets F_q(P; v, e) of one q are not pairwise disjoint', psum, zsz, S, Q)
    st = {'S': S, 'Q': Q}
    c = R.conditions(st)
    disj = c['iv']
    stat['configurations'] += 1
    stat['disjoint' if disj else 'not disjoint'] += 1
    info = (cnt, zsz, c, S, Q)
    assert cnt <= 65526, ('ABOVE 65526 in the model', info)
    assert zsz[11] <= 278 and zsz[13] <= 76 and zsz[17] <= 6 and zsz[19] <= 2, ('(Z0)', info)
    assert (zsz[17] == 6) == c['vii'] and zsz[17] in (0, 4, 6), ('(Z17)', info)
    u3 = 2 * len(Zs[11] | Zs[13] | Zs[19])
    if disj:
        assert zsz[11] <= 272 and ((zsz[11] == 272) == c['v']) and (c['v'] or zsz[11] <= 258), ('(Z11)', info)
        assert zsz[13] <= 76 and ((zsz[13] == 76) == c['vi']) and (c['vi'] or zsz[13] <= 70), ('(Z13)', info)
        assert u3 <= 346 and u4 <= 352, ('(Zu)', info)
        maxz['d11'] = max(maxz['d11'], zsz[11])
        maxz['d13'] = max(maxz['d13'], zsz[13])
        maxz['u4d'] = max(maxz['u4d'], u4)
        if not c['v']:
            second['d11'] = max(second['d11'], zsz[11])
        if not c['vi']:
            second['d13'] = max(second['d13'], zsz[13])
        best[cnt] = best.get(cnt, 0) + 1
    else:
        assert cnt <= 65284, ('not disjoint above 65284', info)
        assert cnt <= 65278, ('referee: not disjoint above 65278', info)
        maxz['n11'] = max(maxz['n11'], zsz[11])
        maxz['n13'] = max(maxz['n13'], zsz[13])
        maxz['u4n'] = max(maxz['u4n'], u4)
        best_nd[cnt] = best_nd.get(cnt, 0) + 1
    maxz[17] = max(maxz[17], zsz[17])
    maxz[19] = max(maxz[19], zsz[19])
    all8 = c['iv'] and c['v'] and c['vi'] and c['vii'] and c['viii']
    assert (cnt == 65526) == all8, ('Theorem 2 iff', info)
    n65526 += all8
    q17 = Q[17]
    s17b = q17 is not None and len(q17[1]) == 17 and len(q17[3]) == 1 and len(q17[3][0]) == 2
    fam_a = c['iv'] and c['v'] and c['vi'] and c['vii'] and not c['viii']
    fam_b = c['iv'] and c['v'] and c['vi'] and c['viii'] and s17b
    assert (cnt == 65524) == (fam_a or fam_b), ('referee: the list for 65524', info)
    if fam_a:
        seen65524['a'] += 1
    if fam_b:
        seen65524['b'] += 1
    n11, n13, n17 = Q[11] is None, Q[13] is None, Q[17] is None
    if n17:
        assert cnt <= 65520, ('no level of 17', info)
        by_absent['no 17'] = max(by_absent['no 17'], cnt)
    if n13:
        assert cnt <= 65452, ('no level of 13', info)
        by_absent['no 13'] = max(by_absent['no 13'], cnt)
    if n11:
        assert cnt <= 65258, ('no level of 11', info)
        by_absent['no 11'] = max(by_absent['no 11'], cnt)
    if n11 and n13:
        by_absent['no 11, no 13'] = max(by_absent['no 11, no 13'], cnt)
    if n13 and n17:
        by_absent['no 13, no 17'] = max(by_absent['no 13, no 17'], cnt)
    if n11 and n17:
        by_absent['no 11, no 17'] = max(by_absent['no 11, no 17'], cnt)
    if n11 and n13 and n17:
        by_absent['none of 11, 13, 17'] = max(by_absent['none of 11, 13, 17'], cnt)
    return cnt


def top_start():
    """a configuration with (iv) to (vi), with or without (viii), with ((3,1^16); 0) or ((1^17); 2) at 17"""
    S3, S5 = {0, 1}, {2, 3, 4, 5}
    rest = list(range(6, 19))
    rng.shuffle(rest)
    free11, others = rest[:3], rest[3:]
    z = rng.choice(others) if rng.random() < 0.6 else rng.choice(free11)
    S = {3: frozenset(S3), 5: frozenset(S5), 7: frozenset(rng.sample(rest, 6))}
    T11, T13 = frozenset(S3 | S5 | set(free11)), frozenset(S3 | S5 | {z})
    a = rng.sample(ALL, 3)
    if rng.random() < 0.75:
        q17 = (1, frozenset(ALL) - frozenset(a), [frozenset(a)], [])
    else:
        q17 = (2, frozenset(ALL) - frozenset(a[:2]), [], [frozenset(a[:2])])
    Q = {11: (1, frozenset(ALL) - T11, [T11], []), 13: (1, frozenset(ALL) - T13, [T13], []), 17: q17,
         19: (1, frozenset(ALL), [], []) if rng.random() < 0.5 else None}
    return S, Q


def start278():
    """S_3 u S_5 u S_7 inside the class of nine of 11 (S_5 and S_7 share three or four elements), S_3 and S_5 inside
    the class of seven of 13: the configurations with |Z_11| = 278 and |Z_13| = 76"""
    S3, S5 = {0, 1}, {2, 3, 4, 5}
    rest = list(range(6, 19))
    rng.shuffle(rest)
    free11, others = rest[:3], rest[3:]
    z = rng.choice(others) if rng.random() < 0.5 else rng.choice(free11)
    S = {3: frozenset(S3), 5: frozenset(S5), 7: frozenset(rng.sample(sorted(S5) + free11, 6))}
    T11, T13 = frozenset(S3 | S5 | set(free11)), frozenset(S3 | S5 | {z})
    a = rng.sample(ALL, 3)
    Q = {11: (1, frozenset(ALL) - T11, [T11], []), 13: (1, frozenset(ALL) - T13, [T13], []),
         17: (1, frozenset(ALL) - frozenset(a), [frozenset(a)], []), 19: (1, frozenset(ALL), [], []) if rng.random() < 0.5 else None}
    return S, Q


if MODE == 'near278':
    n278 = 0
    c278 = {}
    while time.time() - t0 < SECONDS:
        S, Q = start278()
        c = evaluate(S, Q)
        c278[c] = c278.get(c, 0) + 1
        stat['starts'] += 1
        for _ in range(rng.randint(0, 5)):
            S2, Q2 = move(S, Q)
            if disjoint(S2):
                continue
            S, Q = S2, Q2
            evaluate(S, Q)
    print('  the starts (|Z_11| = 278, |Z_13| = 76, ((3,1^16); 0) at 17): counts %s' % sorted(c278.items(), reverse=True))


if MODE == 'near':
    while time.time() - t0 < SECONDS:
        S, Q = top_start()
        evaluate(S, Q)
        stat['starts'] += 1
        for _ in range(rng.randint(1, 8)):
            S, Q = move(S, Q)
            evaluate(S, Q)


while time.time() - t0 < SECONDS:
    S = rand_S()
    Q = {q: rand_struct(q) for q in (11, 13, 17, 19)}
    cur = evaluate(S, Q)
    stat['starts'] += 1
    stall = 0
    while stall < 150 and time.time() - t0 < SECONDS:
        S2, Q2 = move(S, Q)
        if MODE == 'nd' and disjoint(S2):
            continue
        c2 = evaluate(S2, Q2)
        if c2 >= cur:
            stall = 0 if c2 > cur else stall + 1
            S, Q, cur = S2, Q2, c2
        else:
            stall += 1

print('model search, mode %s, seed %d, %d s: starts %d, configurations %d (pairwise disjoint %d, not %d)'
      % (MODE, SEED, SECONDS, stat['starts'], stat['configurations'], stat['disjoint'], stat['not disjoint']))
print('  pairwise disjoint: the largest counts (count, configurations): %s' % sorted(best.items(), reverse=True)[:10])
print('  not pairwise disjoint: the largest counts: %s' % sorted(best_nd.items(), reverse=True)[:10])
print('  configurations with the eight conditions (65526): %d; with 65524: family (iv) to (vii) without (viii): %d, family (iv), (v), (vi), (viii) with ((1^17); 2): %d'
      % (n65526, seen65524['a'], seen65524['b']))
print('  the largest |Z_11|, |Z_13| when disjoint: %d, %d (when (v) fails: %d; when (vi) fails: %d); when not disjoint: %d, %d; |Z_17|: %d; |Z_19|: %d; the union of the four: disjoint %d, not disjoint %d'
      % (maxz['d11'], maxz['d13'], second['d11'], second['d13'], maxz['n11'], maxz['n13'], maxz[17], maxz[19], maxz['u4d'], maxz['u4n']))
print('  the largest counts when primes have no live level: %s' % by_absent)
print('  asserted in every configuration: count <= 65526; (Z0); (Z17); disjoint: (Z11), (Z13) with equality cases and second values, (Zu); not disjoint: <= 65284 and (referee) <= 65278; Theorem 2 iff; (referee) the list for 65524; (referee) the sets F_q(P; v, e) of one q are pairwise disjoint, so |Z_q| is the sum of their sizes; no level of 17: <= 65520, of 13: <= 65452, of 11: <= 65258; no failure')
