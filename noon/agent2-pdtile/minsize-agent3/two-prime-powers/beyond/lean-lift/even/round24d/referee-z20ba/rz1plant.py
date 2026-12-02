# rz1plant.py -- referee z20ba: planted cases, to see that the assertions of rz1.py can fail.
# (1) H18 emptied: record20's A is then "not one full group with sizes in H18" and has |N'(A)| = 544 > 484: Statement 1 must fail.
# (2) Exc emptied: R16a's B_X has two signings of Y over one eta: Statement 2 (ii) and (iii) must fail.
import sys, io
import rz1
from rz1 import FIXED
buf = io.StringIO()
keep = set(rz1.H18); rz1.H18.clear()
r = rz1.check("PLANT 1 (H18 emptied) " + FIXED[0][0], FIXED[0][1], FIXED[0][2], buf)
rz1.H18.update(keep)
orig = rz1.nprime_exc
rz1.nprime_exc = lambda n, A: (orig(n, A)[0], set(), orig(n, A)[2])
r2 = rz1.check("PLANT 2 (Exc emptied) " + FIXED[1][0], FIXED[1][1], FIXED[1][2], buf)
for line in buf.getvalue().splitlines():
    i = line.index('FAILS:'); j = line.index(' ; ', i)
    print(line[:line.index(' n=')], '|', line[i:j])
assert r['fails'] > 0 and r2['fails'] > 0
print('both planted cases are caught')
