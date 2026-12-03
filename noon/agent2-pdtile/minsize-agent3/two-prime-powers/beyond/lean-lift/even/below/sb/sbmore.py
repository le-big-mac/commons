# Two further checks: (1) the even number of Theorem 5 (ii) against every row of the searcher's table (families A and B);
# (2) tau* at 34, 36, 38, 40 without Lemma E7 (the pattern 7 at Lemma E0's 4^-5).
import re
from fractions import Fraction
import sblib
from sblib import c, T
rows = {}
for ln in open('sbnum-100.out').read().split('\n'):
    f = [x.strip() for x in ln.split('|')]
    if len(f) == 10 and f[0].isdigit():
        rows[int(f[0])] = int(f[5])
seen = 0
worst = None
for ln in open('../report-search.md').read().split('\n'):
    mm = re.match(r"^\| (\d+) \| ([AB]) \| (\d+) \|", ln)
    if mm:
        m, cnt = int(mm.group(1)), int(mm.group(3))
        if m in rows:
            seen += 1
            assert rows[m] >= cnt, (m, cnt, rows[m])
            q = rows[m] / cnt
            if worst is None or q < worst[0]:
                worst = (q, m)
print("(1) rows of the searcher's table with a size of my table: %d; my even number is never below; smallest quotient %.3f at m = %d" % (seen, worst[0], worst[1]))
P7 = ((7, 1),)
with_e7 = {m: T(m, P7)[0] for m in (34, 36, 38, 40)}
orig = sblib.omega
def omega_no_e7(pat, k):
    if pat == P7:
        return Fraction(1, 2 ** (k - 1) * 4 ** 5)
    return orig(pat, k)
sblib.omega = omega_no_e7
taustar = {34: Fraction(0), 36: Fraction(0), 38: Fraction(0), 40: Fraction(0)}
for ln in open('sbnum-100.out').read().split('\n'):
    f = [x.strip() for x in ln.split('|')]
    if len(f) == 10 and f[0].isdigit() and int(f[0]) in taustar:
        taustar[int(f[0])] = f[3]
for m in (34, 36, 38, 40):
    t7 = T(m, P7)[0]
    print("(2) m = %d: T(m; 7) with E7 %.7f, without %.7f; tau*(m) as printed %s, without E7 at most %.7f"
          % (m, float(with_e7[m]), float(t7), taustar[m], float(Fraction(taustar[m]) + Fraction(1, 10 ** 7) + t7 - with_e7[m])))
