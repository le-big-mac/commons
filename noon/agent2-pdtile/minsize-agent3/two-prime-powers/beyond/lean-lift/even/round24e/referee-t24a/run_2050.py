# Referee, second look: the author's multiset of part 3 for "2050 outside N" in Lemma L213 (i), recounted by mycount.py
import numpy as np
import mycount as mc
def crt(r3, r5):
    return next(x for x in range(15) if x % 3 == r3 and x % 5 == r5)
C = [crt(0, k) for k in (0, 1, 2, 3) for _ in range(4)] + [crt(0, 4)] * 3
u = [crt(1, 4), crt(2, 4)]
B = C + u
r = mc.pieces(B, 15, want_sets=True)
tot = mc.class_sums(21, [list(range(21))])[0]
s = r['sets']
other = s['bad'] & (np.abs(tot) != 3)
D = C + u[:1]
rD = mc.pieces(D, 15)
print('twenty-one elements on Z_15', sorted(B), ': 3-split', r['split'], '; bad', r['bad'], '; N', r['N'], '; bad with a sum other than +-3:', 2 * int(other.sum()),
      '; of them outside N:', 2 * int((other & ~s['inN']).sum()), '; |N\'(D)| =', rD['Nprime'])
assert r['split'] == (19, 1, 1) and r['bad'] == 186806 and r['N'] == 0 and 2 * int(other.sum()) == 2050 == rD['Nprime']
