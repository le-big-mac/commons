# t_m19.py MODE SEED SECONDS -- referee: multisets in the setting M built from configurations, counted exactly from
# the definition (rt19.exact) and held against the statements of my part (chk19.check asserts them).
# MODE thm2: the eight conditions of Theorem 2, each of (iv) to (viii) failing alone and two at a time, in several ways.
# MODE overlap: the single elements of 3, 5, 7 overlapping in every way (by the sizes of the intersections), with as
#               much as fits put into the class of nine of 11 and the class of seven of 13.
# MODE random: random structures at 11, 13, 17, 19 (level 1 or 2; elements outside the full group; U-pieces of one).
import sys
import time
import random
from itertools import combinations, product
import rt19 as R
import chk19
import zmine

MODE, SEED, SECONDS = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(SEED)
t0 = time.time()
ALL = list(range(19))


def lvl(p=0.2):
    return 2 if rng.random() < p else 1


def top(T):
    return (lvl(), [x for x in ALL if x not in T], [frozenset(T)], [])


def realise(S, Q):
    parts = []
    for p in (3, 5, 7):
        extra = 1 if (p == 3 and rng.random() < 0.1) or (p == 5 and rng.random() < 0.05) else 0
        parts.append(R.res_single(p, lvl(), S[p], rng, extra))
    for q in (11, 13, 17, 19):
        if Q[q] is not None:
            a, sg, Tp, Up = Q[q]
            if Up:
                a = 2
            parts.append(R.res_q(q, a, list(sg), Tp, Up, rng))
    return R.build(parts)


VARS = {'iv': ['57', '37', '35', '57in11', '357'],
        'v': ['cut5', 'cut3', '73', '7u2', 'absent', '55', 's7'],
        'vi': ['cut5', 'cut3', '53', 'absent', '5u2'],
        'vii': ['22', '17u2', '2u1', 'absent'],
        'viii': ['zin11']}


def designed(var):
    S3, S5 = {0, 1}, {2, 3, 4, 5}
    rest = list(range(6, 19))
    rng.shuffle(rest)
    free11, others = rest[:3], rest[3:]
    T11 = S3 | S5 | set(free11)
    v = var['iv']
    if v == 'ok':
        S7 = set(rng.sample(rest, 6))
    elif v == '57':
        k = rng.randint(1, 4)
        S7 = set(rng.sample(sorted(S5), k)) | set(rng.sample(rest, 6 - k))
    elif v == '37':
        k = rng.randint(1, 2)
        S7 = set(rng.sample(sorted(S3), k)) | set(rng.sample(rest, 6 - k))
    elif v == '35':
        k = rng.randint(1, 2)
        S3 = set(rng.sample(sorted(S5), k)) | ({0} if k == 1 else set())
        S7 = set(rng.sample(rest, 6))
    elif v == '57in11':
        S7 = set(rng.sample(sorted(S5) + free11, 6))
    elif v == '357':
        S7 = {0, 2} | set(rng.sample(rest, 4))
    S = {3: frozenset(S3), 5: frozenset(S5), 7: frozenset(S7)}
    Q = {}
    v = var['v']
    if v == 'ok':
        Q[11] = top(T11)
    elif v == 'cut5':
        T = (T11 - {rng.choice([2, 3, 4, 5])}) | {rng.choice(others)}
        Q[11] = top(T)
    elif v == 'cut3':
        T = (T11 - {rng.choice([0, 1])}) | {rng.choice(others)}
        Q[11] = top(T)
    elif v == '73':
        T7 = frozenset({0, 1, 2, 3, 4, 5, free11[0]})
        T3 = frozenset(rng.sample(others, 3))
        Q[11] = (lvl(), [x for x in ALL if x not in T7 | T3], [T7, T3], [])
    elif v == '7u2':
        T7 = frozenset({0, 1, 2, 3, 4, 5, free11[0]})
        U2 = frozenset(rng.sample(others, 2))
        Q[11] = (2, [x for x in ALL if x not in T7 | U2], [T7], [U2])
    elif v == 'absent':
        Q[11] = None
    elif v == '55':
        a = rng.sample(ALL, 10)
        Q[11] = (lvl(), [x for x in ALL if x not in a], [frozenset(a[:5]), frozenset(a[5:])], [])
    elif v == 's7':
        # the class of nine holds S_3 and S_7 if they are disjoint (the 258 of Lemma Z), else S_7 and three others
        T = set(S[7]) | (set(S[3]) if not S[3] & S[7] else set())
        pool = [x for x in ALL if x not in T]
        rng.shuffle(pool)
        T |= set(pool[:9 - len(T)])
        Q[11] = top(T)
    T11now = Q[11][2][0] if Q[11] is not None and len(Q[11][2]) == 1 and len(Q[11][2][0]) == 9 else frozenset(T11)
    outside = [x for x in range(6, 19) if x not in T11now]
    inside = [x for x in range(6, 19) if x in T11now]
    z = rng.choice(outside) if var['viii'] == 'ok' or not inside else rng.choice(inside)
    T13 = {0, 1, 2, 3, 4, 5, z}
    v = var['vi']
    if v == 'ok':
        Q[13] = top(T13)
    elif v == 'cut5':
        Q[13] = top((T13 - {rng.choice([2, 3, 4, 5])}) | {rng.choice([x for x in range(6, 19) if x != z])})
    elif v == 'cut3':
        Q[13] = top((T13 - {rng.choice([0, 1])}) | {rng.choice([x for x in range(6, 19) if x != z])})
    elif v == '53':
        T5 = frozenset({2, 3, 4, 5, z})
        T3 = frozenset({0, 1, rng.choice([x for x in range(6, 19) if x != z])})
        Q[13] = (lvl(), [x for x in ALL if x not in T5 | T3], [T5, T3], [])
    elif v == 'absent':
        Q[13] = None
    elif v == '5u2':
        T5 = frozenset({2, 3, 4, 5, z})
        U2 = frozenset({0, 1})
        Q[13] = (2, [x for x in ALL if x not in T5 | U2], [T5], [U2])
    v = var['vii']
    if v == 'ok':
        Q[17] = top(rng.sample(ALL, 3))
    elif v == '22':
        a = rng.sample(ALL, 4)
        Q[17] = (lvl(), [x for x in ALL if x not in a], [frozenset(a[:2]), frozenset(a[2:])], [])
    elif v == '17u2':
        a = rng.sample(ALL, 2)
        Q[17] = (2, [x for x in ALL if x not in a], [], [frozenset(a)])
    elif v == '2u1':
        a = rng.sample(ALL, 3)
        Q[17] = (2, [x for x in ALL if x not in a], [frozenset(a[:2])], [frozenset(a[2:])])
    elif v == 'absent':
        Q[17] = None
    Q[19] = (lvl(0.1), ALL, [], []) if rng.random() < 0.5 else None
    return S, Q


def top_conf(viii, j, zin7):
    """the conditions (iv) to (vii), with (viii) or without; j of the three elements of T_11 outside S_3, S_5 are
    single elements of 7; z is a single element of 7 or not; T_17 any three elements"""
    S3, S5 = {0, 1}, {2, 3, 4, 5}
    rest = list(range(6, 19))
    rng.shuffle(rest)
    free11, others = rest[:3], rest[3:]
    if viii:
        z, pool = others[0], others[1:]
    else:
        z, pool = free11[0], others
    f = [x for x in free11 if x != z]
    need_f = j - (1 if (not viii and zin7) else 0)
    if need_f < 0 or need_f > len(f):
        return None
    S7 = set(rng.sample(f, need_f)) | ({z} if zin7 else set())
    k = 6 - len(S7)
    if k > len(pool) or k < 0:
        return None
    S7 |= set(rng.sample(pool, k))
    S = {3: frozenset(S3), 5: frozenset(S5), 7: frozenset(S7)}
    Q = {11: top(S3 | S5 | set(free11)), 13: top(S3 | S5 | {z}), 17: top(rng.sample(ALL, 3)),
         19: (lvl(0.1), ALL, [], []) if rng.random() < 0.5 else None}
    return S, Q


def schedule_thm2():
    conds = ['iv', 'v', 'vi', 'vii', 'viii']
    base = {c: 'ok' for c in conds}
    out = [('all eight', dict(base))]
    for c in conds:
        for v in VARS[c]:
            d = dict(base)
            d[c] = v
            out.append(('%s:%s' % (c, v), d))
    for c1, c2 in combinations(conds, 2):
        for v1 in VARS[c1]:
            for v2 in VARS[c2]:
                d = dict(base)
                d[c1], d[c2] = v1, v2
                out.append(('%s:%s+%s:%s' % (c1, v1, c2, v2), d))
    return out


def overlap_types():
    out = []
    for a in range(0, 3):
        for b in range(0, 3):
            for c in range(0, 5):
                for t in range(0, min(a, b, c) + 1):
                    if a + b - t > 2 or a + c - t > 4 or b + c - t > 6:
                        continue
                    if a == b == c == 0:
                        continue
                    out.append((a, b, c, t))
    return out


def overlap_sets(a, b, c, t):
    """S_3, S_5, S_7 with |S3 & S5| = a, |S3 & S7| = b, |S5 & S7| = c, triple t"""
    it = iter(rng.sample(ALL, 19))
    n = lambda k: [next(it) for _ in range(k)]
    x357 = n(t)
    x35 = n(a - t)
    x37 = n(b - t)
    x57 = n(c - t)
    S3 = x357 + x35 + x37 + n(2 - (a + b - t))
    S5 = x357 + x35 + x57 + n(4 - (a + c - t))
    S7 = x357 + x37 + x57 + n(6 - (b + c - t))
    return {3: frozenset(S3), 5: frozenset(S5), 7: frozenset(S7)}


def fill(core, size):
    core = set(core)
    pool = [x for x in ALL if x not in core]
    rng.shuffle(pool)
    return core | set(pool[:size - len(core)])


def overlap_confs(S):
    """every choice of whole sets that fit into the class of nine of 11 and the class of seven of 13"""
    out = []
    subs = [(3, 5, 7), (3, 5), (3, 7), (5, 7), (3,), (5,), (7,)]
    c11 = [s for s in subs if len(frozenset().union(*[S[p] for p in s])) <= 9]
    c13 = [s for s in subs if len(frozenset().union(*[S[p] for p in s])) <= 7]
    for s11 in c11:
        for s13 in c13:
            T11 = fill(frozenset().union(*[S[p] for p in s11]), 9)
            T13 = fill(frozenset().union(*[S[p] for p in s13]), 7)
            Q = {11: top(T11), 13: top(T13), 17: top(rng.sample(ALL, 3)), 19: (1, ALL, [], []) if rng.random() < 0.5 else None}
            out.append(('in T_11: %s; in T_13: %s' % (s11, s13), Q))
    return out


STRUCT = {q: zmine.structures(q) for q in (11, 13, 17, 19)}
GOOD = {q: [s for s in STRUCT[q] if zmine.values(q, *s)[5] > 0] for q in (11, 13, 17, 19)}


def random_conf():
    r = rng.random()
    if r < 0.6:
        a = rng.sample(ALL, 12)
        S = {3: frozenset(a[:2]), 5: frozenset(a[2:6]), 7: frozenset(a[6:])}
    else:
        tp = rng.choice(overlap_types())
        S = overlap_sets(*tp)
    Q = {}
    for q in (11, 13, 17, 19):
        if rng.random() < 0.12:
            Q[q] = None
            continue
        k, T, U = rng.choice(GOOD[q]) if rng.random() < 0.75 else rng.choice(STRUCT[q])
        pieces = [['T', t, set()] for t in T] + [['U', u, set()] for u in U]
        where = {}
        fav = [p for p in (3, 5, 7) if rng.random() < 0.7]
        rng.shuffle(fav)
        for p in fav:
            homes = set(where[x] for x in S[p] if x in where)
            if len(homes) > 1:
                continue
            new = [x for x in S[p] if x not in where]
            cands = [i for i, pc in enumerate(pieces) if pc[1] - len(pc[2]) >= len(new) and (not homes or i in homes)]
            if not cands:
                continue
            i = rng.choice(cands) if rng.random() < 0.5 else max(cands, key=lambda i: pieces[i][1])
            for x in new:
                pieces[i][2].add(x)
                where[x] = i
        pool = [x for x in ALL if x not in where]
        rng.shuffle(pool)
        for pc in pieces:
            while len(pc[2]) < pc[1]:
                pc[2].add(pool.pop())
        assert len(pool) == k
        Q[q] = (lvl(), pool, [frozenset(pc[2]) for pc in pieces if pc[0] == 'T'], [frozenset(pc[2]) for pc in pieces if pc[0] == 'U'])
    return S, Q


stats = {'multisets': 0, 'M': 0, 'disjoint': 0, 'not disjoint': 0, '65526': 0, '65524a': 0, '65524b': 0, 'level2': 0}
bykind = {}
maxnd = 0
maxz = {11: 0, 13: 0, 17: 0, 19: 0}
maxz_nd = {11: 0, 13: 0}
maxu4 = 0
counts = {}
structs = set()
condfail = {}


def run(tag, S, Q, strict=True):
    global maxnd, maxu4
    B, n = realise(S, Q)
    rec = chk19.check(B, n, strict)
    stats['multisets'] += 1
    f = R.factor(n)
    if any(f.get(q, 0) >= 2 for q in (3, 5, 7, 11, 13, 17, 19)):
        stats['level2'] += 1
    if not rec['M']:
        raise AssertionError(('built outside the setting M', tag))
    stats['M'] += 1
    stats['disjoint' if rec['disj'] else 'not disjoint'] += 1
    c = rec['cond']
    key = ''.join(k for k in ('iv', 'v', 'vi', 'vii', 'viii') if not c[k] and (k != 'viii' or (c['iv'] and c['v'] and c['vi'])))
    key = ' '.join(k for k in ('iv', 'v', 'vi', 'vii', 'viii') if not c[k] and (k != 'viii' or (c['iv'] and c['v'] and c['vi'])))
    condfail[key] = condfail.get(key, 0) + 1
    if rec['count'] == 65526:
        stats['65526'] += 1
    if rec['count'] == 65524:
        stats['65524' + rec['fam']] += 1
    for q in maxz:
        maxz[q] = max(maxz[q], rec['Z'][q])
    if rec['disj']:
        maxu4 = max(maxu4, rec['u4'])
    else:
        maxnd = max(maxnd, rec['count'])
        for q in maxz_nd:
            maxz_nd[q] = max(maxz_nd[q], rec['Z'][q])
    counts[rec['count']] = counts.get(rec['count'], 0) + 1
    for q in (11, 13, 17, 19):
        if Q[q] is not None:
            structs.add((q, len(Q[q][1]), tuple(sorted(len(t) for t in Q[q][2])), tuple(sorted(len(u) for u in Q[q][3]))))
    bykind.setdefault(tag, []).append(rec['count'])
    return rec


if MODE == 'thm2':
    sched = schedule_thm2()
    cycles = 0
    done = False
    while not done:
        for tag, var in sched:
            if time.time() - t0 > SECONDS:
                done = True
                break
            S, Q = designed(var)
            run(tag, S, Q)
        else:
            cycles += 1
    print('mode thm2, seed %d, %d s: whole cycles through the schedule of %d kinds (all eight; one condition failing: %d kinds; two: %d kinds): %d'
          % (SEED, SECONDS, len(sched), sum(len(v) for v in VARS.values()), len(sched) - 1 - sum(len(v) for v in VARS.values()), cycles))
    print('  counts met by kind (kind: sorted set of counts):')
    for tag, _ in sched:
        if tag in bykind:
            print('    %s: %d multisets, counts %s' % (tag, len(bykind[tag]), sorted(set(bykind[tag]))))
elif MODE == 'overlap':
    types = overlap_types()
    if len(sys.argv) > 4 and sys.argv[4] == 'rev':
        types.reverse()
    cycles = 0
    done = False
    while not done:
        for tp in types:
            S = overlap_sets(*tp)
            for tag, Q in overlap_confs(S):
                if time.time() - t0 > SECONDS:
                    done = True
                    break
                run('|S3&S5|=%d |S3&S7|=%d |S5&S7|=%d triple=%d; %s' % (tp + (tag,)), S, Q)
            if done:
                break
        else:
            cycles += 1
    print('mode overlap, seed %d, %d s: overlap types (sizes of the three intersections and of the triple one): %d; whole cycles: %d'
          % (SEED, SECONDS, len(types), cycles))
    best = sorted(((max(v), k) for k, v in bykind.items()), reverse=True)
    print('  the kinds with the largest counts:')
    for mx, k in best[:12]:
        print('    %d: %s' % (mx, k))
    bytype = {}
    for k, v in bykind.items():
        t = k.split(';')[0]
        bytype[t] = max(bytype.get(t, 0), max(v))
    print('  the largest count by overlap type:')
    for t in sorted(bytype, key=lambda t: -bytype[t]):
        print('    %d: %s' % (bytype[t], t))
elif MODE == 'nd278':
    sched = [('278: (vi) %s, (vii) %s, z %s' % (a, b, c), {'iv': '57in11', 'v': 'ok', 'vi': a, 'vii': b, 'viii': c})
             for a in ('ok', 'cut5', 'absent') for b in ('ok', '17u2', 'absent') for c in ('ok', 'zin11')]
    done = False
    while not done:
        for tag, var in sched:
            if time.time() - t0 > SECONDS:
                done = True
                break
            run(tag, *designed(var))
    print('mode nd278, seed %d, %d s: S_3 u S_5 u S_7 inside the class of nine of 11 (S_5 and S_7 share three or four elements)' % (SEED, SECONDS))
    for tag, _ in sched:
        if tag in bykind:
            print('    %s: %d multisets, counts %s' % (tag, len(bykind[tag]), sorted(set(bykind[tag]))))
elif MODE == 'top':
    types = [(v8, j, z7) for v8 in (True, False) for j in range(4) for z7 in (False, True)]
    cycles = 0
    done = False
    while not done:
        for (v8, j, z7) in types:
            if time.time() - t0 > SECONDS:
                done = True
                break
            cf = top_conf(v8, j, z7)
            if cf is None:
                continue
            rec = run('(viii) %s; %d of the three free elements of T_11 in S_7; z in S_7: %s' % ('holds' if v8 else 'fails', j, z7), *cf)
            assert rec['count'] == (65526 if v8 else 65524)
        else:
            cycles += 1
    print('mode top, seed %d, %d s: (iv) to (vii) hold; types (with or without (viii); how many of the three free elements of T_11 are single elements of 7; z a single element of 7 or not): whole cycles %d' % (SEED, SECONDS, cycles))
    for k in sorted(bykind):
        print('    %s: %d multisets, counts %s' % (k, len(bykind[k]), sorted(set(bykind[k]))))
else:
    while time.time() - t0 < SECONDS:
        S, Q = random_conf()
        run('random', S, Q)
    print('mode random, seed %d, %d s' % (SEED, SECONDS))
print('  multisets: %d, all in the setting M (read from the multiset): %d; S_3, S_5, S_7 pairwise disjoint: %d, not: %d; a prime to a power above the first in the modulus: %d'
      % (stats['multisets'], stats['M'], stats['disjoint'], stats['not disjoint'], stats['level2']))
print('  count 65526: %d; count 65524 with (iv) to (vii) and not (viii): %d; count 65524 with (iv), (v), (vi), (viii) and ((1^17); 2) at 17: %d; count 65524 otherwise: %d'
      % (stats['65526'], stats['65524a'], stats['65524b'], stats.get('65524', 0)))
print('  the largest |Z_q| met: %s; the largest union of the four when disjoint: %d; not disjoint: the largest count %d, the largest |Z_11|, |Z_13|: %s'
      % (maxz, maxu4, maxnd, maxz_nd))
print('  conditions of Theorem 2 that fail (read from the multiset; (viii) only where (iv), (v), (vi) hold): %s' % dict(sorted(condfail.items())))
print('  different (prime, number of single elements, sizes of T-pieces, sizes of U-pieces) built: %d' % len(structs))
print('  the largest counts met: %s' % sorted(counts.items(), reverse=True)[:8])
print('  every clause of chk19.ASSERTED was asserted in every multiset; no failure')
