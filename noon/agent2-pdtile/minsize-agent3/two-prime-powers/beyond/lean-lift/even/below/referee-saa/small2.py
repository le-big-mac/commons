# small2.py -- second look: rounded numbers of the revised text formed from the author's np-star.tsv.
from fractions import Fraction as F
from math import comb
SA = '/home/agent3/lean/lift-check/even/below/sa/'
rows = [l.rstrip('\n').split('\t') for l in open(SA + 'np-star.tsv')]
head = rows[0]
t = {int(r[0]): r for r in rows[1:]}
ms = [m for m in sorted(t) if 26 <= m <= 200]
print('columns:', list(enumerate(head)))
NP = {m: int(t[m][1]) for m in t}
NO = {m: int(t[m][18]) for m in t}
NA6 = {m: int(t[m][17]) for m in t}
NX = {m: int(t[m][23]) for m in t}
SH = {m: float(t[m][22]) for m in t}


def need(m):
    return min(F(34766, 10 ** 7) * 2 ** m, F(35, 1000) * comb(m, m // 2))


q = max((F(NX[m], NP[m]), m) for m in t)
print('NP* with X_5 as a sum of maxima over NP*: largest %.7f at m = %d  ("at most 1.0560 times": %s)' % (float(q[0]), q[1], q[0] <= F(10560, 10000)))
q = max((F(NA6[m], NP[m]), m) for m in ms)
print('without Lemma A6 over NP*, 26..200: largest %.5f at m = %d' % (float(q[0]), q[1]))
q1 = min((F(NO[m], NP[m]), m) for m in ms)
q2 = max((F(NO[m], NP[m]), m) for m in ms)
print('NP° over NP*, 26..200: %.5f at %d to %.5f at %d' % (float(q1[0]), q1[1], float(q2[0]), q2[1]))
m = 36
Z = comb(m, m // 2)
jev = 2 * ((F(46355, 10 ** 7) * 2 ** m / 2).__floor__())
print('NP*(36) = %d: of 2^m %.6f, of C %.5f, of J %.4f, of 0.0034766*2^m %.4f, of 0.035*C %.4f, over the search count 95428130: %.4f'
      % (NP[m], NP[m] / 2 ** m, NP[m] / Z, NP[m] / jev, float(NP[m] / (F(34766, 10 ** 7) * 2 ** m)), float(NP[m] / (F(35, 1000) * Z)), NP[m] / 95428130))
for m in (26, 28, 40, 60, 100, 200):
    print('NP°(%d) = %d: of the smaller number of (S1): %.4f' % (m, NO[m], float(NO[m] / need(m))))
print('NP° below both numbers at:', [m for m in ms if NO[m] < need(m)][:3], '...', 'not at:', [m for m in ms if not NO[m] < need(m)])
s1 = min((SH[m], m) for m in ms)
s2 = max((SH[m], m) for m in ms)
print('column "prime power terms: share of U(m)", 26..200: least %.4f at %d, largest %.4f at %d; at 26: %.4f' % (s1[0], s1[1], s2[0], s2[1], SH[26]))
print('Direct(5,1) column at 26 over NP*(26)/2^26 column: %.4f' % (float(t[26][9]) / float(t[26][2])))
print('108432 / (2^26 U(26)) needs U(26): see second-200.out; 108432/145308 = %.4f' % (108432 / 145308))
qs = [F(NP[m], 1) / need(m) for m in ms]
print('NP* over the smaller number of (S1): largest %.6f' % float(max(qs)))
cz = [(F(NP[m], comb(m, m // 2)), m) for m in ms]
print('NP* over C(m, m/2): least %.7f at %d, largest %.7f at %d' % (float(min(cz)[0]), min(cz)[1], float(max(cz)[0]), max(cz)[1]))

# Remark A9 (3) (vi): what the group of 25 would cost at 26 with 8192 in the place of Direct(5, 2, 26) = 14816
import importlib.util
spec = importlib.util.spec_from_file_location('salib', SA + 'salib.py')
salib = importlib.util.module_from_spec(spec)
spec.loader.exec_module(salib)
pats = salib.patterns_upto(33)
m = 26
for key, newd in (((5, 2), 8192), ((5, 3), 768), ((7, 2), 192)):
    att = [x for x in pats if len(x) == 2 and x[0] == key and salib.N_of(x) <= m]
    sC = sum((salib.two_prime_term(x, m, 'C')[0] for x in att), F(0))
    sJ = sum((salib.two_prime_term(x, m, 'J')[0] for x in att), F(0))
    import mydirect as my
    d = F(my.direct_int(key[0], key[1], m)[0], 2 ** m)
    old = max(sC, d + sJ)
    new = max(sC, F(newd, 2 ** m) + sJ)
    print('group %s at 26: 2^26 Direct = %d, 2^26 sum T_C = %.1f, 2^26 sum T_J = %.1f; cost now %.1f; with %d in the place of Direct: %.1f; saved %.1f'
          % (key, d * 2 ** m, float(sC * 2 ** m), float(sJ * 2 ** m), float(old * 2 ** m), newd, float(new * 2 ** m), float((old - new) * 2 ** m)))
