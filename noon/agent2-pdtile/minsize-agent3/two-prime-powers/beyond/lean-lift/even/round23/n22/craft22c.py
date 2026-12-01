"""N22: built multisets that are NOT heavy, to probe the crude sums 7998 (Lemma C22) and 3898 (Remark D) from below.
C12: ((4,4,4,4,4); 2) at the second level of 5, one full group (4,4,4,4,2,2,2) at 7, (2^11) at 11.
C13: one big class and single elements at 5, 7 and 11, nested as in the multisets with single elements at several primes:
     11: twelve and ten single elements; inside the twelve: the four single elements of 5 and the six of 7.
C14: the same with 13 in place of 11 (the class of ten of 13 is the four single elements of 5 and the six of 7).
C15: C13 with 13, 17, 19 added as far as they fit (13: its class of ten = the single elements of 5 and 7, its twelve single
     elements then hold the ten single elements of 11: not nested, so 13 is expected to add little).
Asserted: the bounds, and (since the second run) the counts of the first run: 4614, 3754, 3522, 3848."""
import random
from collections import Counter
import numpy as np
import cnt22, build22
rng = random.Random(23)
def show(name, lists, mods, bound, expect):
    B, n = build22.build(lists, mods); res, bs = cnt22.analyse(B, n)
    F0 = bs[1]; least = {}; seen = np.zeros_like(F0)
    for d in sorted(bs):
        if d == 1: continue
        new = bs[d] & ~F0 & ~seen; seen |= bs[d]
        if new.sum(): least[d] = 2 * int(new.sum())
    cl = {q: tuple(sorted(Counter(b % q for b in B).values(), reverse=True)) for q in mods}
    print(name, ' n =', n, ' B =', B); print('    classes:', cl); print('    counts:', {k: v for k, v in res.items() if k != 'live'}); print('    outside sum 0, by the least divisor:', least, flush=True)
    assert res['Nprime'] <= bound and res['Nprime'] == expect, (name, res)
    print('    asserted: |N\'| ==', expect)
    return res
# C12
m25 = [0 + 5 * t for t in range(5) for _ in range(4)] + [1 + 5 * 2] * 2
for k in range(2):
    show('C12-%d (not heavy; 4100 + 512 + 2 expected)' % k, [m25, build22.from_sizes((4, 4, 4, 4, 2, 2, 2), 7, rng), build22.from_sizes((2,) * 11, 11, rng)], [25, 7, 11], 7998, 4614)
# C13: elements 0..11 = the class of twelve of 11 (0..3: single elements of 5; 4..9: single elements of 7; 10, 11: in both big classes); 12..21: single elements of 11
m11 = [0] * 12 + list(range(1, 11))
m5 = [1, 2, 3, 4] + [0] * 18
m7 = [0] * 4 + [1, 2, 3, 4, 5, 6] + [0] * 12
r = show('C13 (single elements at 5, 7, 11)', [m5, m7, m11], [5, 7, 11], 3898, 3754)
# C14: 13 in place of 11: the class of ten of 13 = elements 0..9, twelve single elements 10..21
m13 = [0] * 10 + list(range(1, 13))
show('C14 (single elements at 5, 7, 13)', [m5, m7, m13], [5, 7, 13], 3898, 3522)
# C15: C13 with 13 (class of ten = elements 0..9), 17 (class of six = elements 4..9), 19 (class of four = elements 0..3)
m17 = [1, 2, 3, 4] + [0] * 6 + list(range(5, 17))
m19 = [0] * 4 + list(range(1, 19))
show('C15 (single elements at 5, 7, 11, with 13, 17, 19 added)', [m5, m7, m11, m13, m17, m19], [5, 7, 11, 13, 17, 19], 3898, 3848)
print('done')
