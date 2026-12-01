"""N22: Remark D against exact counts.  Multisets of twenty-two elements that lie in one class modulo 5^(i-1), have at
least two classes modulo 5^i, one of them of exactly one element (the two forms met in the setting M of twenty-three:
(18,1,1,1,1) and (19,1,1,1); and others with a class of one element); the other primes: 7 with (16,1^6), (17,1^5) or
few classes, 11 and 13 with one big class and single elements or few classes.  Asserted for each: no signing outside
"sum 0" is bad at a power of 5, and |N'| <= 3898.
usage: testd22.py SECONDS SEED q1,q2,..."""
import sys, time, random
from collections import Counter
import cnt22, build22
SEC = float(sys.argv[1]); SEED = int(sys.argv[2]); MODS = [int(x) for x in sys.argv[3].split(',')]
rng = random.Random(SEED); n = 1
for q in MODS: n *= q
def few(p):
    k = rng.randint(1, min(p, 13)); cl = rng.sample(range(p), min(k, p)); return [rng.choice(cl) for _ in range(22)]
def big(p, extra):
    """one class of 22 - (p - 1) - extra elements, p - 1 other classes, one of them with 1 + extra elements"""
    sizes = [22 - (p - 1) - extra] + [1 + extra] + [1] * (p - 2)
    return build22.from_sizes(tuple(sizes), p, rng) if min(sizes) >= 1 else few(p)
FIVE = [(18, 1, 1, 1, 1), (19, 1, 1, 1), (17, 2, 1, 1, 1), (16, 3, 1, 1, 1), (15, 4, 1, 1, 1), (14, 5, 1, 1, 1), (12, 6, 2, 1, 1), (10, 5, 3, 3, 1), (20, 1, 1), (11, 6, 4, 1), (9, 6, 4, 2, 1), (13, 4, 2, 2, 1)]
t0 = time.time(); k = 0; mx = Counter(); arg = {}; forms = Counter()
while time.time() - t0 < SEC:
    lists = []
    for q in MODS:
        if q in (5, 25):
            s = rng.choice(FIVE[:2]) if rng.random() < 0.6 else rng.choice(FIVE); forms[s] += 1; l = build22.from_sizes(s, 5, rng)
            if q == 25:          # a second level of 5: the classes modulo 5 are split again, into few classes
                k2 = rng.randint(1, 5); l = [a + 5 * rng.randrange(k2) for a in l]
            lists.append(l)
        elif q in (7, 11, 13, 17, 19) and rng.random() < 0.7: lists.append(big(q, rng.choice((0, 0, 0, 1, 2, 3))))
        else: lists.append(few(q))
    B = build22.build(lists, MODS)[0]; res, bs = cnt22.analyse(B, n); k += 1
    assert res['pure5'] == 0 and res['N5'] == 0 and res['Nprime'] <= 3898, (B, res)
    for key in ('Nprime', 'N7', 'N11', 'N13', 'N17', 'N19'):
        if key in res and res[key] > mx[key]: mx[key] = res[key]; arg[key] = B
print('Remark D, modulus %d, seed %d, %.0f s: %d multisets of twenty-two elements with a class of exactly one element modulo 5; asserted for each: no signing outside sum 0 is bad at a power of 5, and |N\'| <= 3898; no assertion failed' % (n, SEED, time.time() - t0, k))
print('  classes modulo 5 used:', dict(forms)); print('  largest values met:', dict(mx))
for key in ('Nprime',):
    print('  largest', key, mx[key], 'at', arg[key])
