# Referee's single counts: (1) is 4066 of Statement 10 (v) attained?  (2) N22's "1458 is attained" (O23's Remark R7 form).
import time
import rcount as rc
from rtest import crt, check, stats

t = time.time()
# (2) classes (4,3^6) modulo 7 and (18,1^4) modulo 5 on Z_35: the class of four of 7 holds the four single elements of 5
B = [crt({7: 0, 5: r}) for r in (1, 2, 3, 4)] + [crt({7: j, 5: 0}) for j in range(1, 7) for _ in range(3)]
r, heavy = check(B, 35)
print('(4,3^6) at 7, (18,1^4) at 5, n = 35:', sorted(B), {k: r[k] for k in ('Nprime', 'N5', 'N7', 'A')}, 'heavy' if heavy else 'not heavy', flush=True)

# (1) the author's multiset for (10,4,2,2,2) on Z_875, each of its eleven pairs with its own residue modulo 11
base = [0, 10, 50, 100, 145, 251, 255, 380, 515, 525, 575]
B = []
for j, b in enumerate(base):
    x = crt({875: b, 11: j})
    B += [x, x]
n = 9625
r = rc.analyse(B, n)
print('(v) (10,4,2,2,2) on Z_9625 with (2^11) at 11:', sorted(B), {k: r[k] for k in ('Nprime', 'N5', 'N7', 'A', 'pure5', 'Nq')}, 'heavy' if rc.is_heavy(B, n) else 'not heavy',
      round(time.time() - t), 'seconds', flush=True)
