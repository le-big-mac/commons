"""N22: Remark R16 and Lemma N22 (e) against exact counts.
MODE r16: multisets of SIXTEEN elements on the modulus given; asserted for each: at most 10 signings outside sum 0 are
bad at a divisor prime to 15 (cnt22.bad_sets over the divisors prime to 5).  Families: few classes modulo each prime
(half in pairs); 7 with (4,2^6), (3,3,2^5), (10,1^6), (8,3,1^5), (6,5,1^5) or (4,4,2^4); 11 with ((6,1^10); 0); 13 with ((4,1^12); 0).
MODE e: multisets of twenty-two elements on a modulus prime to 7; asserted for each: (a) <= 2 and |N'| <= 7694.
Families: a heavy list at 5 (two times in three (6,4,4,4,4)), 11 with (2^11) or (12,1^10) or few classes, 13 with
((10,1^12)) or few classes.
usage: testr16.py SECONDS SEED MODE q1,q2,..."""
import sys, time, random
from collections import Counter
import numpy as np
import cnt22, build22
SEC = float(sys.argv[1]); SEED = int(sys.argv[2]); MODE = sys.argv[3]; MODS = [int(x) for x in sys.argv[4].split(',')]
rng = random.Random(SEED); n = 1
for q in MODS: n *= q
def few(p, m):
    k = rng.randint(1, min(p, 13)); cl = rng.sample(range(p), min(k, p))
    l = [rng.choice(cl) for _ in range((m + 1) // 2)]; return [l[t // 2] for t in range(m)] if rng.random() < 0.5 else [rng.choice(cl) for _ in range(m)]
HEAVY = [(6, 4, 4, 4, 4), (6, 6, 4, 4, 2), (8, 4, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (10, 4, 4, 2, 2), (12, 4, 2, 2, 2), (10, 6, 2, 2, 2), (8, 8, 2, 2, 2), (14, 2, 2, 2, 2)]
t0 = time.time(); k = 0; mx = Counter(); arg = None
while time.time() - t0 < SEC:
    lists = []
    if MODE == 'r16':
        for q in MODS:
            u = rng.random()
            if q == 7 and u < 0.35: lists.append(build22.from_sizes(rng.choice(((4, 2, 2, 2, 2, 2, 2), (3, 3, 2, 2, 2, 2, 2), (10, 1, 1, 1, 1, 1, 1), (8, 3, 1, 1, 1, 1, 1), (6, 5, 1, 1, 1, 1, 1), (4, 4, 2, 2, 2, 2))), 7, rng, 16))
            elif q == 11 and u < 0.5: lists.append(build22.from_sizes((6,) + (1,) * 10, 11, rng, 16))
            elif q == 13 and u < 0.4: lists.append(build22.from_sizes((4,) + (1,) * 12, 13, rng, 16))
            else: lists.append(few(q, 16))
        B = build22.build(lists, MODS)[0]; k += 1
        divs = [d for d in cnt22.divisors(n) if d % 5]
        bs = cnt22.bad_sets(B, n, divs); tot = np.zeros_like(bs[1])
        for d in divs:
            if d > 1: tot |= bs[d]
        c = 2 * int((tot & ~bs[1]).sum())
        assert c <= 10, (B, c)
        if c > mx['a16']: mx['a16'] = c; arg = B
    else:
        assert n % 7 != 0
        for q in MODS:
            u = rng.random()
            if q == 5: lists.append(build22.from_sizes(HEAVY[0] if u < 0.66 else rng.choice(HEAVY), 5, rng))
            elif q == 11 and u < 0.4: lists.append(build22.from_sizes((2,) * 11, 11, rng))
            elif q == 11 and u < 0.7: lists.append(build22.from_sizes((12,) + (1,) * 10, 11, rng))
            elif q == 13 and u < 0.6: lists.append(build22.from_sizes((10,) + (1,) * 12, 13, rng))
            else: lists.append(few(q, 22))
        B = build22.build(lists, MODS)[0]; k += 1
        res, bs = cnt22.analyse(B, n)
        assert res['a'] <= 2 and res['Nprime'] <= 7694, (B, res)
        for key in ('Nprime', 'a', 'N11', 'N13'):
            if key in res and res[key] > mx[key]: mx[key] = res[key]
if MODE == 'r16':
    print('Remark R16, modulus %d, seed %d, %.0f s: %d multisets of sixteen elements; asserted for each: at most 10 signings outside sum 0 are bad at a divisor prime to 15; no assertion failed; the largest number met: %d, at %s' % (n, SEED, time.time() - t0, k, mx['a16'], arg))
else:
    print('Lemma N22 (e), modulus %d (prime to 7), seed %d, %.0f s: %d multisets of twenty-two elements; asserted for each: (a) <= 2 and |N\'| <= 7694; no assertion failed; largest values met: %s' % (n, SEED, time.time() - t0, k, dict(mx)))
