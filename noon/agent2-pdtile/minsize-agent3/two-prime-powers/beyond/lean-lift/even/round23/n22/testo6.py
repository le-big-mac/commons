"""N22, after the report: Proposition O6 (the referee's offer 6) against exact counts (cnt22.analyse; moduli prime to 5,
so |N'| = (a)).  Every multiset is one full group at the first level of 7 with one of the five lists of (A7).
Asserted for each: (a) <= pure7 + 2, where pure7 is the number of signings outside sum 0 bad at a power of 7, and pure7
is the list's number 512, 480, 450, 448, 420; and, in the modes g11, g13, r (the level of 11 or 13 is built with single
elements, so that neither (alpha) nor (beta) holds): (a) = pure7.
MODE g11 (modulus 7*11, or with further primes): 7 is (10,2^6) or (8,4,2^5) with big class K; the level of 11 is one full
  group with k >= 7 single elements inside K; the other elements go to the 11 - k other classes at random, with a bias
  toward what a signing would need (one element of every pair of 7 in one class; the rest of K spread).
MODE g13 (modulus 7*11*13): 7 is (10,2^6); the level of 13 has the ten elements of K as single elements and three more
  classes, biased toward one element of every pair in a class; 11 has few classes.
MODE r (modulus 7*121): as g11, but some elements lie outside the full group of 11 (a second class modulo 11).
MODE free: 7 is any of the five lists; the other primes have few classes, or one big class and single elements, or (2^11).
usage: testo6.py SECONDS SEED MODE q1,q2,..."""
import sys, time, random
from collections import Counter
import cnt22, build22
SEC = float(sys.argv[1]); SEED = int(sys.argv[2]); MODE = sys.argv[3]; MODS = [int(x) for x in sys.argv[4].split(',')]
rng = random.Random(SEED); n = 1
for q in MODS: n *= q
assert n % 5 != 0 and n % 7 == 0
SEVEN = {(4, 4, 4, 4, 2, 2, 2): 512, (6, 4, 4, 2, 2, 2, 2): 480, (6, 6, 2, 2, 2, 2, 2): 450, (8, 4, 2, 2, 2, 2, 2): 448, (10, 2, 2, 2, 2, 2, 2): 420}
def few(p, m=22):
    k = rng.randint(1, min(p, 13)); c = rng.sample(range(p), min(k, p))
    l = [rng.choice(c) for _ in range((m + 1) // 2)]; return [l[t // 2] for t in range(m)] if rng.random() < 0.5 else [rng.choice(c) for _ in range(m)]
def seven(lists):
    s = rng.choice(lists); cls = rng.sample(range(7), 7); l = []
    for c, sz in zip(cls, s): l += [c] * sz
    return s, l          # elements 0 .. s[0]-1 are the big class K; then the other classes in blocks
def spread(l7, kbig, p, k, outside=0):
    """residues modulo p: k single elements inside K (the first kbig elements); the others into the p - k other classes"""
    cls = rng.sample(range(p), p); res = [None] * 22
    for t in range(k): res[t] = cls[t]
    rest = cls[k:]; free = [t for t in range(22) if res[t] is None]
    # blocks of the other classes of 7
    blocks = {}
    for t in range(kbig, 22): blocks.setdefault(l7[t], []).append(t)
    wide = rng.sample(rest, min(len(rest), rng.choice((0, 1, 2, 2))))
    for c in wide:                     # one element of every other class of 7 that still has a free element
        for b in blocks.values():
            fr = [t for t in b if res[t] is None]
            if fr and rng.random() < 0.95: res[rng.choice(fr)] = c
    free = [t for t in range(22) if res[t] is None]; rng.shuffle(free)
    need = [c for c in rest if c not in set(x for x in res if x is not None)]
    for c in need:
        if free: res[free.pop()] = c
    for t in free: res[t] = rng.choice(rest) if rest else cls[0]
    return res
t0 = time.time(); cnt = 0; more = 0; seen = Counter(); mx = Counter()
while time.time() - t0 < SEC:
    lists = []
    if MODE in ('g11', 'r'):
        s, l7 = seven([(10, 2, 2, 2, 2, 2, 2), (8, 4, 2, 2, 2, 2, 2)]); k = rng.randint(7, s[0])
        l11 = spread(l7, s[0], 11, k)
        for q in MODS:
            if q == 7: lists.append(l7)
            elif q == 11: lists.append(l11)
            elif q == 121:
                out = set(rng.sample(range(k, 22), rng.choice((1, 2, 2, 3, 4, 6))))       # these lie outside the full group
                top = rng.sample(range(11), 2); sub = rng.randrange(11)
                lists.append([(top[1] + 11 * (sub if rng.random() < 0.8 else rng.randrange(11))) if t in out else (top[0] + 11 * l11[t]) for t in range(22)])
            else: lists.append(few(q))
    elif MODE == 'g13':
        s, l7 = seven([(10, 2, 2, 2, 2, 2, 2)])
        for q in MODS:
            if q == 7: lists.append(l7)
            elif q == 13: lists.append(spread(l7, 10, 13, 10))
            else: lists.append(few(q))
    else:
        s, l7 = seven(list(SEVEN))
        for q in MODS:
            u = rng.random()
            if q == 7: lists.append(l7)
            elif q == 11 and u < 0.2: lists.append(build22.from_sizes((2,) * 11, 11, rng))
            elif q in (11, 13, 17) and u < 0.6:
                big = 22 - (q - 1); lists.append(build22.from_sizes((big,) + (1,) * (q - 1), q, rng))
            else: lists.append(few(q))
    B = build22.build(lists, MODS)[0]; res, bs = cnt22.analyse(B, n); cnt += 1
    assert tuple(sorted(Counter(b % 7 for b in B).values(), reverse=True)) == s
    assert res['pure7'] == SEVEN[s] and res['a'] <= res['pure7'] + 2, (B, res, s)
    alpha = n % 11 == 0 and n % 121 != 0 and tuple(sorted(Counter(x % 11 for x in B).values())) == (2,) * 11      # (2^11) by chance
    if MODE != 'free' and not alpha: assert res['a'] == res['pure7'], (B, res, s)
    if res['a'] > res['pure7']: more += 1
    seen[s] += 1; mx[s] = max(mx[s], res['a'])
print('Proposition O6, mode %s, modulus %d, seed %d, %.0f s: %d multisets, each one full group of 7 with one of the five lists of (A7); asserted for each: pure7 is the number of its list and (a) <= pure7 + 2%s; no assertion failed; %d multisets had (a) = pure7 + 2; the largest (a) by list: %s' % (MODE, n, SEED, time.time() - t0, cnt, '' if MODE == 'free' else ', and here (a) = pure7', more, {str(k): v for k, v in sorted(mx.items(), reverse=True)}))
