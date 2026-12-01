"""Referee, second look: the first referee's multisets and pair that the added statements name, counted with my counter.
(i) Remark E2: [0^4, 3^4, 6^4, 1^6, 2^4] on Z_9 (15600) and [0^4, 3^4, 6^4, 1, 1, 10, 10, 19, 19, 2^4] on Z_27 (18192);
(ii) Remark E4: twenty elements on Z_405, 3-split (12,6,2): |III minus (F_0 u N')| = 6224?
(iii) Remark E3: the pair on Z_2297295 and modulo 135135: 3096 and 3080 in the set of the proof, 3032 in P+."""
import numpy as np
import cnt, row22, pairs2

B9 = [0] * 4 + [3] * 4 + [6] * 4 + [1] * 6 + [2] * 4
row22.analyse(B9, 9)
B27 = [0] * 4 + [3] * 4 + [6] * 4 + [1, 1, 10, 10, 19, 19] + [2] * 4
row22.analyse(B27, 27)

B = [0, 0, 18, 18, 55, 55, 81, 81, 84, 84, 190, 190, 245, 245, 249, 249, 252, 252, 325, 325]
n = 405
m = len(B)
j0 = 1
while len({b % 3 ** j0 for b in B}) == 1:
    j0 += 1
sizes = sorted([sum(1 for b in B if b % 3 ** j0 == c) for c in {b % 3 ** j0 for b in B}], reverse=True)
N = np.zeros(1 << m, bool); III = np.zeros(1 << m, bool); F0 = np.zeros(1 << m, bool)
for d in cnt.divisors(n):
    idx = cnt.bad_at(B, d)
    v = cnt.v3(d)
    if d == 1:
        F0[idx] = True
    if v == 0:
        N[idx] = True
    elif v > j0:
        III[idx] = True
print('Remark E4: Z_405, twenty elements, split level', j0, ', 3-split', sizes, ': |III minus (F_0 u N\')| =', int((III & ~F0 & ~N).sum()), '; |III minus F_0| =', int((III & ~F0).sum()), flush=True)

X0 = [0, 0, 1837836, 1837836, 612612, 612612, 1684683, 1684683, 204204, 204204, 2246244, 2246244]
Y0 = [1216215, 94095, 1093015, 812890, 386750, 2114750]
for n in (135135, 2297295):
    r = pairs2.stats([x % n for x in X0], [y % n for y in Y0], n)
    print('Remark E3: the pair modulo', n, ': case', r['case'], ', the set of the proof', r['P'], ', P+', r['Pp'], ', |N\'(X)|', r['NX'], ', |O*(X)|', r['OsX'], ', |Z>=(Y)|', r['ZY'], flush=True)
