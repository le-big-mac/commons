"""T20, after the reports: the referees' named multisets counted by fast20 (exact, all 2^20 signings)."""
import numpy as np, fast20, lib20
def lp(d):
    p = 0; q = 3
    while d > 1:
        if d % q == 0: p = q; d //= q
        else: q += 2
    return p
for name, n, B in (("the first referee's multiset with both kinds", 1001, [0, 0, 133, 140, 143, 280, 286, 420, 427, 429, 567, 572, 707, 714, 715, 847, 854, 858, 924, 994]),
                   ("the first referee's 1904 for (10,4,2,2,2)", 175, [1, 15, 26, 45, 50, 52, 53, 65, 76, 77, 78, 79, 105, 110, 125, 126, 130, 135, 154, 170]),
                   ("the first referee's 1840 for (12,2,2,2,2)", 175, [0, 28, 29, 50, 52, 55, 65, 76, 78, 95, 100, 100, 101, 110, 127, 130, 135, 140, 145, 154]),
                   ("the first referee's 26 at 13", 455, [0, 35, 40, 70, 105, 140, 157, 175, 196, 209, 210, 235, 245, 280, 315, 350, 365, 385, 420, 443])):
    bs = fast20.bad_sets(B, n); F0 = bs[1]; tot = np.zeros(len(F0), dtype=bool); low = np.zeros(len(F0), dtype=bool); byq = {}
    for d in bs:
        if d > 1: tot |= bs[d]
    for q in (5, 7, 11, 13):
        here = np.zeros(len(F0), dtype=bool)
        for d in bs:
            if d > 1 and lp(d) == q: here |= bs[d]
        byq[q] = 2 * int((here & ~low & ~F0).sum()); low |= here
    print('%s: Z_%d %s' % (name, n, sorted(B)))
    print('   |N\'| = %d; classes modulo 5: %s, 25: %s, 7: %s, 11: %s, 13: %s' % (2 * int((tot & ~F0).sum()), lib20.classes(B, 5), lib20.classes(B, 25), lib20.classes(B, 7), lib20.classes(B, 11), lib20.classes(B, 13)))
    print('   outside F_0, by divisor (not disjoint): %s; first at largest prime q (X_q): %s' % ({d: 2 * int((bs[d] & ~F0).sum()) for d in bs if d > 1 and (bs[d] & ~F0).any()}, byq))
