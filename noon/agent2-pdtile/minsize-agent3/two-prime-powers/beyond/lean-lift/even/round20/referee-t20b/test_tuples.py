# Referee's test of the pair/triple lemmas (P108, P126, P866, and T18's P106, P88) against exact counts.
# usage: test_tuples.py KIND SEED SECONDS
import sys, time, random
import exactlib as X
import buildcls as G

KINDS = {  # sizes, the lemma's number
    'p108': ((10, 8), 3504),
    'p126': ((12, 6), 3704),
    'p866': ((8, 6, 6), 5120),
    'p106': ((10, 6), 976),
    'p88': ((8, 8), 816),
    'p88s': ((8, 8), 752),     # the referee's own sharper number (report, section E)
    'p106s': ((10, 6), 928),   # the referee's own sharper number (report, section E)
    'p866s': ((8, 6, 6), 4544),   # the referee's own sharper number (report, section E)
}
kind, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
sizes, bound = KINDS[kind]
rng = random.Random(seed)
t0 = time.time()
MODS = [(2, False, False), (3, False, False), (4, False, False), (5, False, False),
        (2, True, False), (3, True, False), (4, True, False), (2, True, True), (3, True, True), (4, True, True), (5, True, True),
        (3, False, True), (5, True, False)]

def count(cls, depth, u5, u7):
    n = 3 ** depth * (5 if u5 else 1) * (7 if u7 else 1)
    Bs = [G.to_mod(c, depth, u5, u7) for c in cls]
    return X.tuples_common(Bs, n), n, Bs

# hand-made seeds: structures that the proofs' extreme cases name
def seeds():
    out = []
    # ten = N1's best ten (6,2,2) with the six as (2,2,2) one level up; eight / six split deeper
    ten = [(0, 4, 0), (6, 0, 0), (0, 3, 0), (3, 1, 0), (6, 3, 0), (3, 4, 0), (1, 2, 0), (1, 1, 0), (2, 2, 0), (2, 0, 0)]
    for lv in (1, 2, 3):
        e8 = [(0, 0, 0)] * 4 + [(3 ** lv, 0, 0)] * 2 + [(2 * 3 ** lv, 0, 0)] * 2
        e8b = [(0, 0, 0)] * 2 + [(3 ** lv, 0, 0)] * 2 + [(2 * 3 ** lv, 0, 0)] * 2 + [(0, 0, 0)] * 2
        e6 = [(0, 0, 0)] * 2 + [(3 ** lv, 0, 0)] * 2 + [(2 * 3 ** lv, 0, 0)] * 2
        e6c = [(0, 0, 0)] * 4 + [(3 ** lv, 0, 0)] + [(2 * 3 ** lv, 0, 0)]
        t12 = [(0, 0, 0)] * 8 + [(3 ** lv, 0, 0)] * 2 + [(2 * 3 ** lv, 0, 0)] * 2
        t10 = [(0, 0, 0)] * 6 + [(3 ** lv, 0, 0)] * 2 + [(2 * 3 ** lv, 0, 0)] * 2
        out.append({'ten': ten, 'e8': e8, 'e6': e6, 'e6c': e6c, 't12': t12, 't10': t10, 'lv': lv})
    return out

best = (-1, None)
ncount = 0
nstart = 0
bests = []
SEEDS = seeds()
while time.time() - t0 < secs:
    depth, u5, u7 = rng.choice(MODS)
    r = rng.random()
    if r < 0.25:
        sd = rng.choice(SEEDS)
        pick = {10: ['ten', 't10'], 8: ['e8'], 6: ['e6', 'e6c'], 12: ['t12']}
        cls = []
        for s in sizes:
            base = list(sd[rng.choice(pick[s])])
            # shift the split level of this class at random
            f = 3 ** rng.randrange(0, 3)
            cls.append([((t * f) % 3 ** 5, a, b) for t, a, b in base])
        depth = 5 if rng.random() < 0.5 else 4
        cls = [[(t % 3 ** depth, a, b) for t, a, b in c] for c in cls]
    else:
        cls = [G.gen_class(s, depth, rng) for s in sizes]
    c, n, Bs = count(cls, depth, u5, u7)
    ncount += 1
    nstart += 1
    assert c <= bound, ('LEMMA FAILS', kind, c, bound, n, Bs)
    cur = c
    for step in range(30):
        if time.time() - t0 > secs:
            break
        k = rng.randrange(len(cls))
        new = list(cls)
        new[k] = G.mutate(cls[k], depth, rng)
        c2, n2, Bs2 = count(new, depth, u5, u7)
        ncount += 1
        assert c2 <= bound, ('LEMMA FAILS', kind, c2, bound, n2, Bs2)
        if c2 >= cur:
            cls, cur, Bs, n = new, c2, Bs2, n2
    bests.append(cur)
    if cur > best[0]:
        best = (cur, (n, Bs))
        print('%s seed %d: new largest %d (lemma %d) at %s' % (kind, seed, cur, bound, best[1]), flush=True)
bests.sort(reverse=True)
print('%s sizes %s seed %d: %d starts, %d exact counts in %d seconds; NO ASSERTION FAILED; lemma number %d; largest met %d at %s'
      % (kind, sizes, seed, nstart, ncount, time.time() - t0, bound, best[0], best[1]))
print('   the ten largest ends of climbs:', bests[:10])
