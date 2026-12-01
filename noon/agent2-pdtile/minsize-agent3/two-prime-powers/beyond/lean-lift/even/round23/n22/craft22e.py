"""N22, after the second looks: the multiset of O23's Remark R7 (O23 as revised after the first reports) counted with my
counter: classes (4,3^6) modulo 7 and (18,1^4) modulo 5 on Z_35; asserted: 1458 signings outside sum 0, all bad first at 35."""
from collections import Counter
import cnt22
B = [28, 14, 0, 21, 22, 22, 22, 2, 2, 2, 17, 17, 17, 32, 32, 32, 12, 12, 12, 27, 27, 27]
cl = lambda q: tuple(sorted(Counter(b % q for b in B).values(), reverse=True))
res, bs = cnt22.analyse(B, 35)
assert cl(7) == (4, 3, 3, 3, 3, 3, 3) and cl(5) == (18, 1, 1, 1, 1)
assert res['Nprime'] == 1458 and res['N7'] == 1458 and res['pure5'] == 0 and res['pure7'] == 0, res
print("O23's Remark R7 multiset on Z_35, classes modulo 7 %s, modulo 5 %s: |N'| = |N_7| = %d (asserted), none bad at 5 or at 7 alone (asserted)  B = %s" % (cl(7), cl(5), res['N7'], B))
