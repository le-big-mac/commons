# second look, Proposition E': the sub-case |Z0_11| = 3774 with X_13 not empty (situation (e2)): exact counts, at most 946112
import random
from rf_exact import Counter
from rf_tests import level1, classes, general, M
C = Counter(M)
rnd = random.Random(81)
best = 0
n_done = 0
for rep in range(24):
    S3 = [0, 1]
    S13 = list(range(2, 13))            # the eleven single elements of 13
    ten = list(range(13, 23))           # the class of ten of 13 = the ten single elements of 11
    s = S13[:]; rnd.shuffle(s)
    S5 = s[:4]; S7 = s[4:10]            # S_5, S_7 inside S^13, so T_11 = S^13 + S_3 holds S_3, S_5, S_7
    res = {3: level1(rnd, 3, [i for i in range(M) if i not in S3]),
           5: level1(rnd, 5, [i for i in range(M) if i not in S5]),
           7: level1(rnd, 7, [i for i in range(M) if i not in S7]),
           11: level1(rnd, 11, S3 + S13),
           13: classes(rnd, 13, [ten, S3] + [[i] for i in S13])}
    o = [i for i in range(M) if i not in S3 + S5]; rnd.shuffle(o)
    if rep % 3 != 2:
        res[17] = level1(rnd, 17, S3 + S5 + o[:1])
    if rep % 2 == 0:
        res[19] = level1(rnd, 19, rnd.sample(range(M), 5))
    if rep % 4 == 1:
        res[23] = rnd.sample(range(23), 23)
    B, n = general(res)
    tot, least = C.count(B, n, by_least=True)
    assert tot <= 946112, ('above 946112', tot, B, n)
    assert least.get(3 * 11 * 13, 0) == 2, least      # the two signings of X_13 are new at 3*11*13
    best = max(best, tot)
    n_done += 1
print('Proposition E-prime, X_13 not empty: %d multisets of the situation (e2) with S_5, S_7 inside S^13 (so |Z0_11| = 3774), with and without 17, 19, 23; ASSERTED: at most 946112, and exactly two signings have 3*11*13 as their least divisor; the largest count met: %d' % (n_done, best))
