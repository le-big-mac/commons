"""Referee r20ha, second look: the record multiset of the common brief on Z_467775, recounted by my own counter
(all 16777216 signings, every one of the divisors): the four pieces T, S, W, N'(B) and the number outside "sum 0".
usage: refrecord.py"""
import time
from refcount import check
B = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630,
     254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
n = 467775; t0 = time.time()
C = [x for x in B if x % 3 == 0]; P = [x for x in B if x % 3 == 1]; Pp = [x for x in B if x % 3 == 2]
r = check(C, P, Pp, n, 'record')
print('record on Z_%d: C = %s P = %s P\' = %s' % (n, C, P, Pp))
print('heavy: %s; placement II: %s; |T| = %d, |S| = %d, |W| = %d, |N\'(B)| = %d; outside sum 0: %d; with C(24,12) = %d: %d bad signings' % (
    r['heavyB'], r['II'], r['T'], r['S'], r['W'], r['Np'], r['out0'], r['F0'], r['out0'] + r['F0']))
print('A: %s' % r['A']); print('failed assertions: %d; %.0f s' % (len(r['fails']), time.time() - t0))
assert r['out0'] == 501954 and r['T'] == 335920 and r['S'] == 7714 and r['Np'] == 30928 and r['W'] == 127392 and r['out0'] + r['F0'] == 3206110
print('ASSERTED: 501954 = 335920 + 127392 + 7714 + 30928, and 3206110 in all')
