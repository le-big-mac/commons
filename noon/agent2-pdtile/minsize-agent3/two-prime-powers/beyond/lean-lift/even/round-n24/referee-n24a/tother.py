"""Referee n24a, 1 December 2026: the three lists of 7 below the four full groups ((8,6,2^5), (10,4,2^5), (12,2^6)), for which
the text proves |A(B)| <= 2016 only: how far above the number of the list does |A(B)| go?  (For (8,6,2^5) the argument of
"the four full groups" applies word for word: at most 8 more.)  The same families as mode four of tref.py.
usage: tother.py other MODULUS SEED SECONDS"""
import sys, time
from tref import *
from cntref import analyse, union, kinds, structure
LISTS = [(8, 6, 2, 2, 2, 2, 2), (10, 4, 2, 2, 2, 2, 2), (12, 2, 2, 2, 2, 2, 2)]
top = {L: 0 for L in LISTS}; num = {L: 0 for L in LISTS}; ex_seen = {L: set() for L in LISTS}; n = 0
while time.time() - T0 < SECONDS:
    B, L, res, desc = make(rnd, LISTS); rs, live = analyse(B, N, with5=False); n += 1
    A = union(list(rs.values())); l = live[7][0]; p7 = len(rs[7 ** l]); assert p7 == PURE7[L], (L, p7)
    ex = len(A) - p7; num[L] += 1; ex_seen[L].add(ex)
    if ex > top[L]:
        top[L] = ex
        if ex > 8: print('ABOVE 8:', L, 'excess', ex, {q: len(s) for q, s in kinds(rs, live, True).items()}, desc, 'B =', sorted(B), flush=True)
    if len(A) > 2016: refute('|A| = %d > 2016' % len(A), B)
    if L == LISTS[0] and ex > 8: refute('(8,6,2^5): excess %d > 8' % ex, B)
print('lists below the four, modulus %d, seed %d, %.0f s: %d multisets; |A(B)| minus the number of the list, the largest met and the values met:' % (N, SEED, time.time() - T0, n))
for L in LISTS: print('   ', L, ':', num[L], 'multisets; largest excess', top[L], '; values', sorted(ex_seen[L]))
print('refutations:', len(bad))
