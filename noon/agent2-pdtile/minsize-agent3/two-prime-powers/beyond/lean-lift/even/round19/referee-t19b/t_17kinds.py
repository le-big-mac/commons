# t_17kinds.py SEED REPEATS -- referee, second look: the two kinds of "structure ((1^17); 2)" at 17.
# (i) to (vi) hold, (viii) holds or fails; at the second level of 17 seventeen single elements in the full group and
# two elements outside it:
#   A: the two in ONE class modulo 17^2 (one U-piece of two elements);
#   B: the two in one class modulo 17 and in two classes modulo 17^2 (two U-pieces of one element, one group);
#   C: the two in two classes modulo 17 (two U-pieces of one element, two groups).
# Counted exactly from the definition (rt19.exact through chk19.check, which also asserts its clauses; its list for
# 65524 asks for one U-piece of two elements).  The kind is READ from the multiset before it is printed.
import sys
import random
import rt19 as R
import chk19

SEED, REP = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(SEED)
ALL = list(range(19))


def build(kind, viii):
    S3, S5 = {0, 1}, {2, 3, 4, 5}
    rest = list(range(6, 19))
    rng.shuffle(rest)
    free11, others = rest[:3], rest[3:]
    z = rng.choice(others) if viii else rng.choice(free11)
    S = {3: frozenset(S3), 5: frozenset(S5), 7: frozenset(rng.sample(rest, 6))}
    T11, T13 = frozenset(S3 | S5 | set(free11)), frozenset(S3 | S5 | {z})
    parts = [R.res_single(p, 1, S[p], rng) for p in (3, 5, 7)]
    parts.append(R.res_q(11, 1, [x for x in ALL if x not in T11], [T11], [], rng))
    parts.append(R.res_q(13, 1, [x for x in ALL if x not in T13], [T13], [], rng))
    x, y = rng.sample(ALL, 2)
    labels = list(range(17))
    rng.shuffle(labels)
    c0, c1, c2 = rng.sample(range(17), 3)
    l1, l2 = rng.sample(range(17), 2)
    res = [None] * 19
    it = iter(labels)
    for e in ALL:
        if e not in (x, y):
            res[e] = c0 + 17 * next(it)
    if kind == 'A':
        res[x] = res[y] = c1 + 17 * l1
    elif kind == 'B':
        res[x], res[y] = c1 + 17 * l1, c1 + 17 * l2
    else:
        res[x], res[y] = c1 + 17 * l1, c2 + 17 * l2
    parts.append((res, 289))
    if rng.random() < 0.5:
        parts.append(R.res_q(19, 1, ALL, [], [], rng))
    return R.build(parts)


for kind in 'ABC':
    for viii in (True, False):
        counts, z17, seen = set(), set(), set()
        for _ in range(REP):
            B, n = build(kind, viii)
            st = R.read(B, n)
            a, sg, Tp, Up = st['Q'][17]
            c = R.conditions(st)
            assert c['iv'] and c['v'] and c['vi'] and c['viii'] == viii and not c['vii']
            assert a == 2 and len(sg) == 17 and not Tp and sum(len(u) for u in Up) == 2
            groups = len(set(B[e] % 17 for u in Up for e in u))
            seen.add((len(Up), groups))
            want = {'A': (1, 1), 'B': (2, 1), 'C': (2, 2)}[kind]
            assert (len(Up), groups) == want
            rec = chk19.check(B, n)
            counts.add(rec['count'])
            z17.add(rec['Z'][17])
        print('kind %s (U-pieces, groups of the two outside elements: %s), (viii) %s: %d multisets, counts %s, |Z_17| %s'
              % (kind, sorted(seen), 'holds' if viii else 'fails', REP, sorted(counts), sorted(z17)))
print('in every one: level 2 of 17 live with seventeen single elements and two elements outside the full group; every clause of chk19 asserted; no failure')
