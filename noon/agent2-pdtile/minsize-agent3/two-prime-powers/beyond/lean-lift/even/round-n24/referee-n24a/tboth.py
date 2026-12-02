"""Referee n24a, 1 December 2026: one multiset of twenty-four elements on Z_1001 with signings of the kind 11 AND of the kind 13
(so "13 ... never beside it" holds only under the four full groups of (A7)).  7 = (18,1^6); 13 = (12,1^12) with its twelve
single elements in the class of eighteen; 11 = (14,1^10) with its ten single elements in the class of eighteen."""
from cntref import analyse, union, kinds, crt, structure
r7 = [0] * 18 + [1, 2, 3, 4, 5, 6]
r13 = list(range(1, 13)) + [0] * 12
r11 = list(range(1, 11)) + [0] * 14
B = [crt([a, b, c], [7, 11, 13]) for a, b, c in zip(r7, r11, r13)]
res, live = analyse(B, 1001); kq = kinds(res, live, True); A = union(list(res.values()))
print('B =', sorted(B)); print('structures at 7, 11, 13:', structure(B, 7, 1), structure(B, 11, 1), structure(B, 13, 1))
print('|A| =', len(A), ' kinds:', {q: len(s) for q, s in kq.items()}, ' by divisor:', {d: len(s) for d, s in res.items()})
assert len(kq[11]) > 0 and len(kq[13]) > 0 and len(A) <= 2016
print('asserted: A_11 and A_13 both non-empty, |A| <= 2016')
