"""Referee n24a, 1 December 2026: Lemma F24 (a) against counts on Z_245 (and Z_1715 with first live level 2 is NOT done).
Level 1 of 7 is one full group of seven classes of at least two elements (all of B), a class of seven to twelve elements;
level 2 inside the classes at random; the residues modulo 5 follow the classes modulo 49 (so that slices can vanish).
L'(B) = the signings (sum 0 included) bad at some d with 49 | d (d = 49 or 245) when level 2 is live.
ASSERTED: |L'(B)| is at most the number of the structure of level 1 in the list of ten (0 for every other structure).
usage: tf24a.py SEED SECONDS"""
import sys, time, random
import numpy as np
from cntref import bad_set, union, crt, structure, live_levels

TEN = {((7, 7, 2, 2, 2, 2, 2), 0): 384, ((7, 5, 4, 2, 2, 2, 2), 0): 384, ((9, 5, 2, 2, 2, 2, 2), 0): 384, ((10, 4, 2, 2, 2, 2, 2), 0): 384, ((12, 2, 2, 2, 2, 2, 2), 0): 384}
rnd = random.Random(int(sys.argv[1])); SEC = float(sys.argv[2]); T0 = time.time(); N = 245
def comp(total, parts, least):
    s = [least] * parts
    for _ in range(total - least * parts): s[rnd.randrange(parts)] += 1
    return sorted(s, reverse=True)
n = 0; nlive = 0; met = {}; fails = 0
while time.time() - T0 < SEC:
    t = rnd.random()
    if t < 0.6: L = rnd.choice([k[0] for k in TEN])
    else:
        big = rnd.randint(7, 12); L = tuple(sorted([big] + comp(24 - big, 6, 2), reverse=True))
    digs = rnd.sample(range(7), 7); r49 = []; r5 = []
    for c, s in enumerate(L):
        if s >= 7 and rnd.random() < 0.8:
            sizes = [s - 6] + [1] * 6 if rnd.random() < 0.6 else comp(s, 7, 1)
        elif rnd.random() < 0.8: sizes = [s]
        else: sizes = comp(s, 2, 1)
        d2 = rnd.sample(range(7), len(sizes)); base5 = rnd.randrange(5)
        for z, d in zip(sizes, d2):
            r49 += [digs[c] + 7 * d] * z
            u = rnd.random()
            if z == 5 and u < 0.7: r5 += rnd.sample(range(5), 5)
            elif u < 0.85: r5 += [base5] * z
            else: r5 += [rnd.randrange(5) for _ in range(z)]
    B = [crt([a, b], [49, 5]) for a, b in zip(r49, r5)]; n += 1
    live = live_levels(B, N)[7]
    if live != [1, 2]: continue
    nlive += 1
    Lp = union([bad_set(B, d, outside_f0=False) for d in (49, 245)])
    key = structure(B, 7, 1); key = (key[0][0], key[1]); bound = TEN.get(key, 0)
    met[key] = max(met.get(key, 0), len(Lp))
    if len(Lp) > bound:
        fails += 1; print('REFUTATION: structure', key, '|L\'| =', len(Lp), '> ', bound, 'B =', sorted(B), flush=True)
print('Lemma F24 (a), modulus 245, seed %s, %.0f s: %d multisets, %d with the levels 1 and 2 of 7 live; asserted for each of these: |L\'(B)| (sum 0 included) at most the number of its structure (384 for the five structures without other elements, 0 for every other); refutations: %d' % (sys.argv[1], time.time() - T0, n, nlive, fails))
print('   the largest |L\'| met, by structure (those with a number other than 0):', {str(k): v for k, v in sorted(met.items()) if v})
print('   structures met:', len(met))
