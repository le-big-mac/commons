# Referee: (1) the counts 252, 262, 265 of Remark L996' (signings of N(X u Z) with six signs + on X);
# (2) the structures of the family on Z_15015; (3) nine times the record of eighteen with four 1 and two 2 on Z_25515.
import numpy as np
from collections import Counter
from rcount import subset_codes, split3
from t1842 import check

def crt(rs, ms):
    n = 1
    for m in ms:
        n *= m
    x = 0
    for r, m in zip(rs, ms):
        q = n // m
        x += r * q * pow(q, -1, m)
    return x % n

res = {5: ([0, 0, 1, 2, 3, 4], [0] * 9), 7: ([1, 2, 3, 4, 5, 6], [0] * 9), 11: ([1, 2, 3, 4, 5, 6], [0] * 5 + [7, 8, 9, 10]),
       13: ([1, 2, 3, 4, 5, 6], [0] * 3 + [7, 8, 9, 10, 11, 12])}
for primes in ((5, 7), (5, 7, 11), (5, 7, 11, 13)):
    n = 3
    for p in primes:
        n *= p
    X = [crt([0] + [res[p][0][i] for p in primes], [3] + list(primes)) for i in range(6)]
    Z = [crt([2] + [res[p][1][k] for p in primes], [3] + list(primes)) for k in range(9)]
    N = subset_codes(X + Z, n, lambda d: d % 3 != 0)          # normalised: the first element (in X) has +
    allplus = int(((N & 63) == 0).sum())                      # the six elements of X all +
    # the largest number over ALL parts on X
    cnt = Counter((N & 63).tolist())
    print('Z_%d: |N(X u Z)| = %d; with six signs + on X: %d; the largest number with one given part on X: %d; 1202 times it: %d'
          % (n, 2 * len(N), allplus, max(cnt.values()), 1202 * max(cnt.values())))

B = [140, 385, 1715, 1855, 3006, 3009, 3430, 4005, 5005, 5005, 5005, 5390, 6860, 8010, 8013, 8435, 8470, 10010, 10010, 10010, 10150, 11725,
     13017, 13475]
j0, cl = split3(B, 15015)
for c in cl:
    S = [B[i] for i in c]
    print('class of', len(S), 'modulo 3:', S[0] % 3, '; class sizes modulo 5, 7, 11, 13:',
          [tuple(sorted(Counter(v % p for v in S).values(), reverse=True)) for p in (5, 7, 11, 13)])
for a, b in ((0, 2), (1, 2)):
    S = [B[i] for i in cl[a] + cl[b]]
    print('union of the classes of', len(cl[a]), 'and', len(cl[b]), ': class sizes modulo 5, 7, 11, 13:',
          [tuple(sorted(Counter(v % p for v in S).values(), reverse=True)) for p in (5, 7, 11, 13)])

A0 = [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381]
out, fails = [], []
check([9 * a for a in A0] + [1] * 4 + [2] * 2, 25515, 'nine times the record of eighteen with four 1 and two 2, Z_25515', out, fails)
print('failures:', len(fails))
