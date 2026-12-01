"""Referee: (1) a multiset of the row (12,6,4) with |N'(B)| = 8204 (met by rowtest.py on Z_315) lifted to Z_3465 with its
eleven pairs in the eleven classes modulo 11: is N22's 8206 attained inside the row?  (2) my lift of the planner's
multiset, every place of the five pairs of Y u Z modulo 25 counted before; here the same on a modulus with 49
(the classes of 7 kept), to see that nothing is added."""
import row22
from w16 import crt_list

B315 = [3, 12, 84, 90, 138, 142, 155, 156, 161, 214, 223]
print('the multiset with 8204 on Z_315:')
row22.analyse([b for b in B315 for _ in (0, 1)], 315, want_hist=True)
print('lifted to Z_3465, pairs in the eleven classes modulo 11:')
B = [row22.crt(p, 315, a, 11) for p, a in zip(B315, range(11)) for _ in (0, 1)]
r = row22.analyse(B, 3465, want_hist=True)
print('modulo 5:', sorted([sum(1 for b in B if b % 5 == c) for c in range(5)], reverse=True), 'modulo 7:', sorted([sum(1 for b in B if b % 7 == c) for c in range(7)], reverse=True))
