# What the placements with a union that is not heavy give WITHOUT T20's Remark R1 (a referee's remark there):
# |N'(A)| <= min(2076, K(a) + 932 + 92 + 26 + 2) by T20's Lemma C20 ((7), (11), (13), (17)) and Lemma N20 (c).
from itertools import product
import rformulas as rf
E = 382096; TARGET = 501954
V4 = [v for v in product(range(5), repeat=5) if sum(v) == 4]
worst = 0; worst_r1 = 0
for s in rf.N24:
    best = (-1, None); best_r1 = (-1, None)
    for z in V4:
        if any(z[t] > s[t] for t in range(5)) or rf.even_proper(s, z): continue
        a = tuple(s[t] - z[t] for t in range(5))
        nb0 = min(2076, rf.K(a) + 932 + 92 + 26 + 2)
        best = max(best, (nb0, z)); best_r1 = max(best_r1, (rf.nb(a), z))
    tot = E + 36 * 2226 + 6 * best[0] + rf.N24[s]; tot1 = E + 36 * 2226 + 6 * best_r1[0] + rf.N24[s]
    worst = max(worst, tot); worst_r1 = max(worst_r1, tot1)
    print(s, ': without Remark R1: largest bound for |N\'(A)|', best[0], 'z =', best[1], '; sum with 36*2226 and N24\'s number', tot, '(%+d)' % (tot - TARGET), '| with Remark R1:', best_r1[0], tot1, '(%+d)' % (tot1 - TARGET))
    assert tot <= TARGET
print('largest sum of a placement with a union that is not heavy: without Remark R1', worst, '(%d below)' % (TARGET - worst), '; with it', worst_r1, '(%d below)' % (TARGET - worst_r1))
# the list (8,4,4,4,4): the placements with both unions heavy, by the value of F (the text's part 3 (1))
from collections import Counter
s = (8,4,4,4,4); cnt = Counter(); nboth = 0; other = 0
for y in V4:
    for z in V4:
        if any(y[t] + z[t] > s[t] for t in range(5)): continue
        if rf.even_proper(s, y) and rf.even_proper(s, z):
            nboth += 1; cnt[rf.F(s, y, z)] += 1
        else: other += 1
print('(8,4,4,4,4): placements with both unions heavy:', nboth, '; by F:', sorted(cnt.items(), reverse=True), '; other placements:', other)
assert sorted(cnt.items(), reverse=True) == [(8194, 1), (2944, 4), (2048, 8), (1920, 24), (1792, 30), (896, 12), (0, 42)]
