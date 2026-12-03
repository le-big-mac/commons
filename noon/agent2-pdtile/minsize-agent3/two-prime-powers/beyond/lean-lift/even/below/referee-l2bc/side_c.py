# Side numbers of the text's parts 3.1, 5 and 7, by my functions.
import sys, json
from fractions import Fraction as F
from lazy_c import *
path = sys.argv[1]
def six(fr):
    n = fr.numerator * 10 ** 6
    d = -((-n) // fr.denominator)
    return '%d.%06d' % (d // 10 ** 6, d % 10 ** 6)
# (1) do the largest rows of one even and two odd classes rise with m on 202..602?
res = {}
for f in ('p1_c_201_300.json', 'p1_c_301_602.json'):
    d = json.load(open(f))
    for m, r in d['res'].items():
        if 'e2o' in r:
            res[int(m)] = F(int(r['e2o'][0]), int(r['unit']))
ms = sorted(res)
falls = [(m, six(res[m - 2]), six(res[m])) for m in ms[1:] if res[m] < res[m - 2]]
print('e2o largest share by even size %d..%d: sizes at which it is smaller than two sizes before: %d %s' % (ms[0], ms[-1], len(falls), falls[:12]))
# (2) (O4') rows near (m-202, 192, 10) at 3801 and 10001, and the e2o rows near (m-202,191,11)
T = TabLazy(path)
for m in (3801, 10001):
    best = None
    for z in range(2, 61, 2):
        for t in range(201, 215):
            y = t - z
            if y < z or y % 2: continue
            sp = (m - t, y, z)
            k, num, osn = T.odd_row(m, sp)
            v = F(T.NU[m] + num, T.M[m])
            if best is None or v > best[0]: best = (v, sp)
    print('m = %d: largest (O4\') row among (m - t, t - z, z), t = 201..214, z = 2..60 even: %s at %s' % (m, six(best[0]), best[1]))
# (3) Ef with the term of (R6'') beside A, nu = 1/50, at 3800 and 10000; and Ef with A alone for nu = 0.03281, U = 0.2531
def ef_max(m, K, withB):
    Tk = TabLazy(path, K)
    Mm = Tk.M[m]
    def R(s): return F(Tk.M[m - s] * 2 ** s, Mm)
    cm = F(Mm, 2 ** m)
    best = None; above = 0
    for z in range(3, 101, 2):
        for y in range(z, 201 - z, 2):
            t = y + z; NPt = Tk.NP[t]
            def k(s): return min(F(1), F(2 * Tk.M[s] + NPt, 2 ** (s + 1)))
            uz, uy = K.ubar(m - z), K.ubar(m - y)
            A = min(uz * k(z) * R(z), uy * k(y) * R(y))
            if withB:
                B = min(uz * F(Tk.M[z], 2 ** z) * R(z), uy * F(Tk.M[y], 2 ** y) * R(y)) + F(NPt, 2 ** t) / cm
                A = min(A, B)
            f = K.nu + A + (F(Tk.PP(y, z), 2 ** t) + K.U * F(Tk.b[y] * Tk.b[z], 2 ** t)) * R(t)
            if f > K.U: above += 1
            if best is None or f > best[0]: best = (f, (y, z))
    return best, above
for m in (3800, 10000):
    b, a = ef_max(m, Consts(nu=F(1, 50)), True)
    print('nu = 1/50, Ef with the term of (R6\'\') beside A at %d: largest %s at %s' % (m, six(b[0]), b[1]))
for m in (602, 3800, 10000):
    b, a = ef_max(m, Consts(nu=F(3281, 100000), U=F(2531, 10000)), False)
    print('nu = 0.03281, U = 0.2531, Ef with A alone at %d: largest %s at %s; above U: %d' % (m, six(b[0]), b[1], a))
print('RESULT side_c done')
