# Referee: a scan in the row (14,6,2): X = 9 * (T14's best fourteen), Y = six equal elements, Z = two equal elements on Z_8505;
# Y = 1, Z = 2 modulo 243; all residues of Y and Z modulo 5; modulo 7: every residue of Y, Z in the same class or the next one.
import time
from cnt import *
import t_rows
from t_rows import check, crt, FAILS
from climb import outcount, X14
n = 8505; X = [9*x for x in X14]; t0 = time.time(); res = []
for y5 in range(5):
    for z5 in range(5):
        for y7 in range(7):
            for z7 in (y7, (y7 + 1) % 7):
                y = crt([(243, 1), (5, y5), (7, y7)]); z = crt([(243, 2), (5, z5), (7, z7)])
                B = X + [y]*6 + [z]*2
                c = outcount(B, n); assert c <= 130248, (B, c)
                res.append((c, y5, z5, y7, z7, B))
res.sort(key=lambda t: -t[0])
print('scan14:', len(res), 'multisets in %.0f seconds; the five largest counts outside F_0 with (y mod 5, z mod 5, y mod 7, z mod 7):' % (time.time() - t0), [t[:5] for t in res[:5]])
for t in res[:2]: check(t[5], n, 'scan14 best', want=(14, 6, 2))
print('FAILURES:', len(FAILS))
