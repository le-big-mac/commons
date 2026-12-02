# Referee u22a: Statement 3 (III) (a) read literally ("if eta is bad at some d with 5^i | d, eta is bad at 5^i") on a modulus
# divisible by 3: a multiset on Z_1155 = Z_(3*5*7*11), one full group (6,6,4,4,2) at 5, with a signing eta in N'(A)
# (bad at 77, sum 4) that is bad at 15 and NOT at 5.  Built by the Chinese remainder theorem; counted by ucount.py.
import numpy as np
import ucount as U
rng = np.random.default_rng(3)
names = ['s0', 's1', 's2', 's3', 's4', 's5', 's6', 's7', 's8', 's9', 'u1', 'u2', 'u3', 't1', 't2', 't3', 't4', 't5', 't6', 'w1', 'w2', 'w3']
sign = {x: (1 if x[0] in 'su' else -1) for x in names}
# modulo 11: the ten s in ten classes 1..10, t in class 0, u_k and w_k with s_k
m11 = {'s%d' % k: k + 1 for k in range(10)}
for k in range(1, 7):
    m11['t%d' % k] = 0
for k in (1, 2, 3):
    m11['u%d' % k] = m11['s%d' % k]
    m11['w%d' % k] = m11['s%d' % k]
# modulo 7: s at 0, t_j at j, u_k and w_k together
m7 = {'s%d' % k: 0 for k in range(10)}
for k in range(1, 7):
    m7['t%d' % k] = k
for k, c in ((1, 3), (2, 5), (3, 1)):
    m7['u%d' % k] = c
    m7['w%d' % k] = c
# modulo 5: classes E (four, sum -4), Q (two, sum 2), F (four, sum 2), C1 and C2 (six, sum 2)
cls = {0: ['t1', 't2', 't3', 't4'], 1: ['s0', 's4'], 2: ['s5', 's6', 's7', 't5'], 3: ['s8', 's9', 's1', 'u1', 't6', 'w1'],
       4: ['s2', 'u2', 's3', 'u3', 'w2', 'w3']}
m5 = {x: c for c, xs in cls.items() for x in xs}
# modulo 3: every class modulo 5 has the slice 2 at a cube root of unity
m3 = {'s0': 0, 's4': 0, 't1': 1, 't2': 1, 't3': 2, 't4': 2, 's5': 0, 's6': 0, 's7': 1, 't5': 1,
      's8': 0, 's9': 0, 's1': 1, 't6': 1, 'u1': 2, 'w1': 2, 's2': 0, 's3': 0, 'u2': 1, 'w2': 1, 'u3': 2, 'w3': 2}
n = 1155
A = []
for x in names:
    v = 0
    for q, r in ((3, m3[x]), (5, m5[x]), (7, m7[x]), (11, m11[x])):
        m = n // q
        v += r * m * pow(m, -1, q)
    A.append(v % n)
sg = [sign[x] for x in names]
assert sg[0] == 1
print('A =', A, 'on Z_%d' % n)
print('classes modulo 5 (sizes):', sorted([sum(1 for a in A if a % 5 == c) for c in range(5)], reverse=True),
      '; sums of the planned signing on them:', [sum(s for a, s in zip(A, sg) if a % 5 == c) for c in range(5)], '; sum of all signs', sum(sg))
divs, mask, sig, rej = U.count_all(A, n, rng)
ix = sum((1 << (k - 1)) for k in range(1, 22) if sg[k] < 0)
D = [d for t, d in enumerate(divs) if (int(mask[ix]) >> t) & 1]
print('the planned signing is bad exactly at the divisors', D, 'of 1155 (exact count; candidates rejected: %d)' % rej)
print('bad at 15:', 15 in D, '; bad at 5:', 5 in D, '; bad at a divisor > 1 prime to 3 (so in N\'):', [d for d in D if d % 3], '; D(eta) =', [d for d in D if d % 3])
fc = U.float_check(A, n)
ex = {d: int(((mask >> np.uint64(t)) & np.uint64(1)).sum()) for t, d in enumerate(divs)}
print('floating-point count of the bad signings at every divisor equal to the exact one:', fc == ex)
# how many signings of N'(A) are bad at some d with 5 | d, 3 | d and not at 5
t5 = divs.index(5)
inN = np.zeros(len(mask), dtype=bool)
for t, d in enumerate(divs):
    if d % 3:
        inN |= ((mask >> np.uint64(t)) & np.uint64(1)).astype(bool)
inN &= (sig != 0)
at5 = ((mask >> np.uint64(t5)) & np.uint64(1)).astype(bool)
hit = np.zeros(len(mask), dtype=bool)
for t, d in enumerate(divs):
    if d % 5 == 0 and d % 3 == 0:
        hit |= ((mask >> np.uint64(t)) & np.uint64(1)).astype(bool)
print("signings of N'(A) that are bad at some d with 15 | d and not at 5:", 2 * int((inN & hit & ~at5).sum()), "; |N'(A)| =", 2 * int(inN.sum()))
