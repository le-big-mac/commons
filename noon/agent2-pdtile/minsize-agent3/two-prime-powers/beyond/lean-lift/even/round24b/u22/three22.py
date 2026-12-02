"""U22, after the reports: referee u22a's multiset on Z_1155 (a modulus divisible by 3): Statement 3 (III) (a) without "prime to 3" fails.
Exact sets by cnt22.bad_sets for every divisor of 1155.  N' = sum not 0 and bad at some d > 1 prime to 3."""
import numpy as np
import cnt22
A = [441, 343, 399, 609, 126, 567, 777, 217, 273, 483, 563, 124, 554, 715, 1045, 605, 935, 187, 748, 563, 124, 554]; n = 1155
from collections import Counter
print('classes modulo 5:', sorted(Counter(b % 5 for b in A).values(), reverse=True))
divs = cnt22.divisors(n); bs = cnt22.bad_sets(A, n, divs); F0 = bs[1].ravel()
p3 = [d for d in divs if d > 1 and d % 3]; npr = np.zeros_like(F0)
for d in p3: npr |= bs[d].ravel()
npr &= ~F0
m15 = np.zeros_like(F0)
for d in divs:
    if d % 15 == 0: m15 |= bs[d].ravel()
bad5 = bs[5].ravel()
print("|N'| = %d; signings of N' bad at some multiple of 15 and not at 5: %d" % (2 * int(npr.sum()), 2 * int((npr & m15 & ~bad5).sum())))
# the referee's signing: + on the first thirteen elements as listed, - on the last nine (first sign +: index bits of the elements 1..21)
h1 = 10; h2 = 11
I = 0; J = 0
for t in range(h1):
    if 1 + t >= 13: I |= 1 << t
for t in range(h2):
    if 1 + h1 + t >= 13: J |= 1 << t
row = cnt22.sign_rows(22, h1, np.array([I]), np.array([J]))[0]
assert (row[:13] == 1).all() and (row[13:] == -1).all()
print('the signing + on the first thirteen, - on the last nine: sum %d; bad exactly at %s; in N\': %s; bad at 5: %s' % (int(row.sum()), [d for d in divs if bs[d][I, J]], bool(npr.reshape(bs[1].shape)[I, J]), bool(bs[5][I, J])))
