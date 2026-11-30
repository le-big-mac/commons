"""R16b, after the referee's report: the referee's multiset of twenty elements on Z_1001 with the kinds 11 and 13 together,
counted by lib18.bad_at at every divisor: the bad signings by least divisor; and its sub-multisets of eighteen elements
(all 190 ways to leave out two elements): the largest number of signings outside F0 bad at some divisor > 1 and at no
power of 7 (T18's Lemma N18 (a): at most 6 + 2 = 8)."""
import numpy as np, itertools
from collections import Counter
import lib18
B = [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]; n = 1001
tot, first = lib18.count(B, n, ret_first=True)
by = Counter(first[first > 0].tolist())
print('twenty elements on Z_1001:', B); print('   bad signings: %d; by least divisor: %s' % (tot, {d: 2 * c for d, c in sorted(by.items())}))
assert tot == 184782 and 2 * by[1] == 184756 and 2 * by[77] == 20 and 2 * by[91] == 6 and len(by) == 3
print('   asserted: 184782 in all, 184756 with sum 0, 20 at 77 (kind 11), 6 at 91 (kind 13), none at a power of 7: the sum 26 of Lemma E20 (11), (13) is met')
S = lib18.signs(18); s = S.sum(axis=1, dtype=np.int64); best = (-1, None)
for a, b in itertools.combinations(range(20), 2):
    A = [x for t, x in enumerate(B) if t not in (a, b)]
    m77 = lib18.bad_at(A, 77, S) & (s != 0); m91 = lib18.bad_at(A, 91, S) & (s != 0); m7 = lib18.bad_at(A, 7, S) & (s != 0); mo = (lib18.bad_at(A, 11, S) | lib18.bad_at(A, 13, S) | lib18.bad_at(A, 143, S) | lib18.bad_at(A, 1001, S)) & (s != 0)
    ex = 2 * int(((m77 | m91 | mo) & ~m7).sum())
    assert ex <= 8 and (ex == 0 or not m7.any())
    if ex > best[0]: best = (ex, (a, b), 2 * int(m77.sum()), 2 * int(m91.sum()))
print('   its 190 sub-multisets of eighteen: the largest number of signings outside F0 bad at no power of 7 is %d (leaving out the elements at places %s: %d at 77, %d at 91); asserted: at most 8 everywhere' % (best[0], best[1], best[2], best[3]))
