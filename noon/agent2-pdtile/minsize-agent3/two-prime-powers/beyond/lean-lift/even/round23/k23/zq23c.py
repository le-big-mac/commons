"""Role K23, after the referee's report.  Two numbers of the report from my table (zq23.table): the largest |Z_13^0|
at the structure ((10,2,1^11); 0) of 13 (the report: 90) and the largest |Z_11| at the structure ((12,2,1^9); 0) of 11
(the report: 322), over all placements of S_3, S_5, S_7 as pairwise disjoint sets; and, for the middle bound of
Theorem 1, the largest |Z_13^0| over all structures of 13 other than ((11,1^12); 0)."""
import zq23
t13 = zq23.table(13); t11 = zq23.table(11)
a = max(t[0] for t in t13 if t[3] == (11, (10, 2), ()))
b = max(t[0] for t in t11 if t[3] == (9, (12, 2), ()))
c = max(t[0] for t in t13 if t[3] != (12, (11,), ()))
print('the largest |Z_13^0| at ((10,2,1^11); 0): %d; the largest |Z_11| at ((12,2,1^9); 0): %d; the largest |Z_13^0| at a structure of 13 other than ((11,1^12); 0): %d' % (a, b, c))
assert a == 90 and b == 322 and c == 816 and a + 2 <= 944
print('ASSERTED: 90, 322, 816; 90 + 2 <= 944')
