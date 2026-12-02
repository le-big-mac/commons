"""N24, after the referees' reports: built multisets, each expectation ASSERTED (counts by cnt24).
(1) referee n24a's six multisets for Lemma F24 (a) (its run-f24b.out), counted here; (2) the form ((3,2^10); 1) of 11 on Z_847;
(3) referee n24a's multiset on Z_1001 with the kinds 11 and 13 together; (4) fifteen elements with (9,1^6) at 7 and (5,1^10) at 11;
(5) 13.17.19 = 4199: no signing outside sum 0 (offer (b)); (6) the form ((3,2^10); 1) again with (6,6,4,4,4) at 5."""
import random
import numpy as np
import cnt24, tab24
from build24 import from_sizes, two_level, build, show
rng = random.Random(2415)
F24 = [(((7, 5, 4, 2, 2, 2, 2), 0), 245, 1, 384, [0, 1, 5, 5, 35, 50, 55, 55, 70, 99, 100, 100, 100, 100, 105, 140, 148, 150, 150, 175, 197, 200, 200, 210]),
       (((2, 2, 2, 2, 2, 2, 2), 10), 1715, 2, 256, [0, 0, 1, 35, 35, 50, 295, 344, 350, 350, 385, 385, 540, 687, 700, 700, 785, 1050, 1050, 1275, 1373, 1400, 1400, 1520]),
       (((5, 2, 2, 2, 2, 2, 2), 7), 1715, 2, 256, [0, 35, 35, 50, 295, 343, 350, 350, 385, 385, 540, 686, 700, 700, 785, 1029, 1030, 1050, 1050, 1275, 1372, 1400, 1400, 1520]),
       (((7, 2, 2, 2, 2, 2, 2), 5), 1715, 2, 256, [0, 1, 35, 35, 245, 344, 350, 350, 385, 385, 490, 687, 700, 700, 735, 980, 1030, 1050, 1050, 1225, 1373, 1400, 1400, 1470]),
       (((7, 5, 2, 2, 2, 2, 2), 2), 1715, 2, 256, [0, 7, 35, 35, 245, 350, 385, 385, 490, 693, 700, 700, 735, 980, 1030, 1030, 1036, 1050, 1050, 1225, 1379, 1400, 1400, 1470]),
       (((10, 2, 2, 2, 2, 2, 2), 2), 1715, 2, 256, [35, 35, 245, 343, 350, 350, 385, 385, 490, 686, 700, 700, 735, 980, 1029, 1030, 1030, 1050, 1050, 1225, 1372, 1400, 1400, 1470])]
for key, n, l, want, B in F24:
    assert cnt24.live_levels(B, 7, 3 if n == 1715 else 2) == [l, l + 1]; st = cnt24.structure(B, 7, l); assert st == ((key[0],), key[1]), st
    q = 7 ** (l + 1); bs = cnt24.bad_sets(B, n, [1] + [d for d in cnt24.divisors(n) if d % q == 0]); L = np.zeros_like(bs[1])
    for d in bs:
        if d > 1: L |= bs[d]
    v = 2 * int(L.sum()); assert v == want == tab24.F24B[key], (key, v)
    print('Lemma F24 (a), referee n24a\'s multiset, structure (%s; %d) at the first live level %d of 7 on Z_%d: %d signings bad at a divisor with 7^%d; the number of the list: %d (met: asserted)' % (tab24.short(key[0]), key[1], l, n, v, l + 1, tab24.F24B[key]), flush=True)
for k in range(2):
    B, n = build([from_sizes((4, 4, 4, 4, 4, 2, 2), 7, rng), two_level((23, 1), {0: (3,) + (2,) * 10}, 11, rng)], [7, 121]); r, bs = cnt24.analyse(B, n)
    assert cnt24.structure(B, 11, 2) == (((3,) + (2,) * 10,), 1) and r['a'] == 2048 and r.get('a11', 0) == 0 and r.get('N11', 0) == 0
    print('the form ((3,2^10); 1) at the second level of 11 with (4,4,4,4,4,2,2) at 7 on Z_847: (a) = %d, no signing of the kind 11 (asserted)' % r['a'], flush=True)
B = [0, 0, 0, 0, 0, 0, 7, 77, 143, 147, 154, 286, 287, 294, 429, 434, 572, 574, 581, 715, 721, 858, 861, 868]; r, bs = cnt24.analyse(B, 1001)
assert r['a11'] == 252 and r['a13'] == 70; print('referee n24a\'s multiset on Z_1001: |A_11| = %d and |A_13| = %d in one multiset (asserted); (a) = %d' % (r['a11'], r['a13'], r['a']), flush=True)
c7 = rng.sample(range(7), 7); c11 = rng.sample(range(11), 11); l7 = [c7[0]] * 9 + c7[1:]; l11 = [c11[0]] * 5 + c11[1:]; rng.shuffle(l11)
B, n = build([l7, l11], [7, 11]); v = cnt24.count_all(B, n); assert v >= 272
print('fifteen elements with (9,1^6) at 7 and (5,1^10) at 11 on Z_77: %d bad signings (at least 252 + 20 = 272: asserted)' % v, flush=True)
k = 0
for t in range(120):
    lists = []
    for q in (13, 17, 19):
        if rng.random() < 0.6:
            sizes = [24 - (q - 1)] + [1] * (q - 1)
            for _ in range(rng.choice((0, 0, 1, 2))): sizes[0] -= 1; sizes[rng.randrange(1, q)] += 1
            cls = rng.sample(range(q), q); l = []
            for c, s in zip(cls, sizes): l += [c] * s
            if rng.random() < 0.5: rng.shuffle(l)
        else:
            cl = rng.sample(range(q), rng.randint(1, 6)); l = [rng.choice(cl) for _ in range(24)]
        lists.append(l)
    B, n = build(lists, [13, 17, 19]); bs = cnt24.bad_sets(B, n)
    for d in bs:
        if d > 1: assert not (bs[d] & ~bs[1]).any(), (d, B)
    k += 1
print('Proposition B24 (referee n24a\'s offer (b)), modulus 4199 = 13.17.19: %d multisets of twenty-four elements with big classes and single elements at 13, 17, 19; asserted for each: every signing bad at a divisor above 1 has sum 0; no assertion failed' % k)
print('all asserted')
