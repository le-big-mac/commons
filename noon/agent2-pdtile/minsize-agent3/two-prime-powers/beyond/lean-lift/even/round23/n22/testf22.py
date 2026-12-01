"""N22: Lemma F22 and Lemma S22 (ii) against exact counts (cnt22.bad_sets: every divisor).
MODE f: multisets in which two levels l < l' of 7 are live.  On a modulus with 49 (l = 1, l' = 2) level l is one of
the seven lists of step (3) of the proof of Lemma F22 that have no element outside the full group, or, one time in
five, any list of seven sizes of at least 2 with sum 22 and a class of at least seven.  On a modulus with 343 (l = 2,
l' = 3; the elements outside the full group are a second class modulo 7) it is one of the twelve lists of step (3).
The class K of at least seven elements holds a full group at level l'; the other classes are mostly unsplit there; the
residues modulo 5 are biased toward what a signing needs (pairs congruent, a class of five spread over the five
classes, the single elements of K congruent, its other elements spread over the other classes).
Asserted for each multiset with exactly the levels l, l' live: the signings bad at some d with 7^(l') | d number at
most 128; if there is one, B is one full group (10,2^6) or (7,5,2^5) at level l; none of them has sum 0; and no
signing is bad at a d with 7^(l') | d and 5 not dividing d.
MODE s: multisets on a modulus with 121 in which the first two levels of 11 are live ((12,1^10) modulo 11, and the
class of twelve holds a full group modulo 121).  Asserted: no signing is bad at any d with 121 | d.
usage: testf22.py SECONDS SEED MODE q1,q2,..."""
import sys, time, random
from collections import Counter
import numpy as np
import cnt22, build22
SEC = float(sys.argv[1]); SEED = int(sys.argv[2]); MODE = sys.argv[3]; MODS = [int(x) for x in sys.argv[4].split(',')]
rng = random.Random(SEED); n = 1
for q in MODS: n *= q
DEEP = 343 in MODS
LISTS = [((10, 2, 2, 2, 2, 2, 2), ()), ((9, 3, 2, 2, 2, 2, 2), ()), ((8, 4, 2, 2, 2, 2, 2), ()), ((8, 3, 3, 2, 2, 2, 2), ()), ((7, 5, 2, 2, 2, 2, 2), ()), ((7, 4, 3, 2, 2, 2, 2), ()),
         ((7, 3, 3, 3, 2, 2, 2), ()), ((8, 2, 2, 2, 2, 2, 2), (2,)), ((7, 3, 2, 2, 2, 2, 2), (2,)), ((7, 2, 2, 2, 2, 2, 2), (3,)), ((2, 2, 2, 2, 2, 2, 2), (8,)), ((3, 2, 2, 2, 2, 2, 2), (7,))]
def few(p, m=22):
    k = rng.randint(1, min(p, 6)); cl = rng.sample(range(p), k)
    l = [rng.choice(cl) for _ in range((m + 1) // 2)]; return [l[t // 2] for t in range(m)] if rng.random() < 0.6 else [rng.choice(cl) for _ in range(m)]
def gen_f():
    if DEEP: g, outside = rng.choice(LISTS)
    elif rng.random() < 0.8: g, outside = rng.choice(LISTS[:7])
    else:
        while True:
            g = tuple(sorted([rng.randint(2, 10) for _ in range(7)], reverse=True))
            if sum(g) == 22 and g[0] >= 7: break
        outside = ()
    perm7 = rng.sample(range(7), 7); r5 = rng.sample(range(5), 5)
    classes = [(0, perm7[t], s) for t, s in enumerate(g)] + [(1, rng.randrange(7), s) for s in outside]      # (top digit, class digit, size)
    big = max(s for _a, _b, s in classes)
    res7 = []; m5 = []
    for top, c, s in classes:
        if s == big and s >= 7:
            digits = rng.sample(range(7), 7) + [rng.randrange(7) for _ in range(s - 7)]
            if s > 7 and rng.random() < 0.7: digits = digits[:7] + [digits[0]] * (s - 7)            # sizes (s - 6, 1^6)
            cnt = Counter(digits); j = 0
            for d in digits:
                res7.append((top, c, d))
                if cnt[d] == 1: m5.append(r5[4] if rng.random() < 0.9 else rng.randrange(5))
                else:
                    m5.append(r5[j % 4] if rng.random() < 0.8 else rng.randrange(5)); j += 1
        else:
            d = rng.randrange(7)
            for j in range(s): res7.append((top, c, d if rng.random() < 0.9 else rng.randrange(7)))
            if s == 2:
                r = rng.randrange(5); m5 += [r, r if rng.random() < 0.9 else rng.randrange(5)]
            elif s == 5 and rng.random() < 0.7: m5 += rng.sample(range(5), 5)
            elif s == 4 and rng.random() < 0.6: m5 += [rng.randrange(5)] * 4
            else: m5 += [rng.randrange(5) for _ in range(s)]
    lists = []
    for q in MODS:
        if q == 49: lists.append([c + 7 * d for top, c, d in res7])
        elif q == 343: lists.append([top + 7 * c + 49 * d for top, c, d in res7])
        elif q == 5: lists.append(m5)
        else: lists.append(few(q))
    return build22.build(lists, MODS)[0]
def gen_s():
    c11 = rng.sample(range(11), 11); dig = rng.sample(range(11), 11) + [rng.randrange(11)]
    m121 = [c11[0] + 11 * d for d in dig] + [c + 11 * rng.randrange(11) for c in c11[1:]]
    lists = []
    for q in MODS:
        if q == 121: lists.append(m121)
        else: lists.append(few(q))
    return build22.build(lists, MODS)[0]
t0 = time.time(); k = 0; both = 0; nonempty = 0; largest = 0; structs = Counter()
while time.time() - t0 < SEC:
    B = gen_f() if MODE == 'f' else gen_s(); k += 1
    if MODE == 'f': p, lo, hi = (7, 2, 3) if DEEP else (7, 1, 2)
    else: p, lo, hi = 11, 1, 2
    live = cnt22.live_levels(B, p, hi)
    if live != [lo, hi]: continue
    both += 1
    divs = [d for d in cnt22.divisors(n) if d % p ** hi == 0]
    bs = cnt22.bad_sets(B, n, divs + [1]); F0 = bs[1]
    tot = np.zeros_like(F0)
    for d in divs: tot |= bs[d]
    c = 2 * int(tot.sum())
    if MODE == 's':
        assert c == 0, (B, c)
        continue
    groups = Counter(b % p ** (lo - 1) for b in B)
    cl = tuple(sorted(Counter(b % p ** lo for b in B).values(), reverse=True)); structs[(len(groups), cl)] += 1
    assert c <= 128, (B, c)
    assert not (tot & F0).any(), B
    for d in divs:
        if d % 5: assert not bs[d].any(), (B, d)
    if c:
        nonempty += 1; largest = max(largest, c)
        assert len(groups) == 1 and cl in ((10, 2, 2, 2, 2, 2, 2), (7, 5, 2, 2, 2, 2, 2)), (B, cl, c)
if MODE == 'f':
    print('Lemma F22, modulus %d, seed %d, %.0f s: %d multisets built, %d of them with exactly the levels %d and %d of 7 live; asserted for each of these: at most 128 signings bad at some d with 7^%d | d; none of sum 0; none at a d prime to 5; if there is one, B is one full group (10,2^6) or (7,5,2^5) at level %d; no assertion failed; %d multisets had such signings, the largest number %d' % (n, SEED, time.time() - t0, k, both, lo, hi, hi, lo, nonempty, largest))
    print('  (number of classes modulo 7^%d, classes modulo 7^%d) met, most frequent first:' % (lo - 1, lo), structs.most_common(14))
else:
    print('Lemma S22 (ii), modulus %d, seed %d, %.0f s: %d multisets built, %d of them with the first two levels of 11 live; asserted for each of these: no signing is bad at any d with 121 | d; no assertion failed' % (n, SEED, time.time() - t0, k, both))
