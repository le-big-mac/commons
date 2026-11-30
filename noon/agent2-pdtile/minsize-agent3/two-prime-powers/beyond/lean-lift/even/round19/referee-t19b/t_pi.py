# t_pi.py SEED SECONDS -- referee, second look: Proposition 3' (the sixteen values 65174 + u(Pi)) asserted from exact
# counts.  For a random set Pi of the primes 11, 13, 17, 19 a multiset in the setting M on a modulus whose primes among
# these four are exactly Pi: half of them with the best structures at the primes of Pi, half with one or two things
# spoiled (z inside T_11, a set cut, S_7 overlapping S_5, another structure at 17).  Counted exactly from the definition
# (chk19.check, which also asserts its clauses).  ASSERTED: count <= 65174 + u(Pi).
import sys
import time
import random
import rt19 as R
import chk19

SEED, SECONDS = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(SEED)
t0 = time.time()
ALL = list(range(19))


def u(Pi):
    if 11 in Pi and 13 in Pi:
        return 346 + 6 * (17 in Pi)
    if 11 in Pi:
        return 272 + 6 * (17 in Pi)
    return 76 * (13 in Pi) + 6 * (17 in Pi) + 2 * (19 in Pi)


def build(Pi, spoil):
    S3, S5 = {0, 1}, {2, 3, 4, 5}
    rest = list(range(6, 19))
    rng.shuffle(rest)
    free11, others = rest[:3], rest[3:]
    z = rng.choice(others)
    S7 = set(rng.sample(rest, 6))
    T11, T13 = S3 | S5 | set(free11), S3 | S5 | {z}
    T17 = set(rng.sample(ALL, 3))
    q17 = None
    for s in spoil:
        if s == 'z':
            T13 = S3 | S5 | {rng.choice(free11)}
        elif s == 'cut11':
            T11 = (T11 - {rng.choice(sorted(S3 | S5))}) | {rng.choice(others)}
        elif s == 'cut13':
            T13 = (T13 - {rng.choice(sorted(S3 | S5))}) | {rng.choice([x for x in rest if x not in T13])}
        elif s == 'S7':
            S7 = set(rng.sample(sorted(S5) + free11, 6))
        elif s == '17':
            a = rng.sample(ALL, 4)
            q17 = (1, [x for x in ALL if x not in a], [frozenset(a[:2]), frozenset(a[2:])], [])
    S = {3: frozenset(S3), 5: frozenset(S5), 7: frozenset(S7)}
    parts = [R.res_single(p, rng.choice((1, 1, 1, 2)), S[p], rng) for p in (3, 5, 7)]
    if 11 in Pi:
        parts.append(R.res_q(11, rng.choice((1, 1, 2)), [x for x in ALL if x not in T11], [frozenset(T11)], [], rng))
    if 13 in Pi:
        parts.append(R.res_q(13, rng.choice((1, 1, 2)), [x for x in ALL if x not in T13], [frozenset(T13)], [], rng))
    if 17 in Pi:
        if q17 is None:
            q17 = (1, [x for x in ALL if x not in T17], [frozenset(T17)], [])
        parts.append(R.res_q(17, q17[0], q17[1], q17[2], q17[3], rng))
    if 19 in Pi:
        parts.append(R.res_q(19, 1, ALL, [], [], rng))
    return R.build(parts)


SUBSETS = [tuple(q for i, q in enumerate((11, 13, 17, 19)) if m >> i & 1) for m in range(16)]
SPOILS = ['z', 'cut11', 'cut13', 'S7', '17']
n = {Pi: 0 for Pi in SUBSETS}
mx = {Pi: 0 for Pi in SUBSETS}
total = 0
done = False
while not done:
    for Pi in SUBSETS:
        if time.time() - t0 > SECONDS:
            done = True
            break
        spoil = [] if rng.random() < 0.5 else rng.sample(SPOILS, rng.randint(1, 2))
        B, mod = build(Pi, spoil)
        assert tuple(q for q in (11, 13, 17, 19) if mod % q == 0) == Pi
        rec = chk19.check(B, mod)
        assert rec['M']
        assert rec['count'] <= 65174 + u(Pi), ('Proposition 3\x27: above 65174 + u', Pi, rec['count'], B, mod)
        n[Pi] += 1
        mx[Pi] = max(mx[Pi], rec['count'])
        total += 1
print('seed %d, %d s: multisets in the setting M: %d; in every one count <= 65174 + u(Pi) asserted, and every clause of chk19' % (SEED, SECONDS, total))
for Pi in SUBSETS:
    print('  Pi = %s: %d multisets, largest count met %d, 65174 + u(Pi) = %d, met: %s' % (list(Pi), n[Pi], mx[Pi], 65174 + u(Pi), mx[Pi] == 65174 + u(Pi)))
print('sets Pi whose value was met: %d of %d' % (sum(1 for Pi in SUBSETS if mx[Pi] == 65174 + u(Pi)), len(SUBSETS)))
