# (P1) by the referee's own rule functions: every first split of every size lo..hi (inside 201..602),
# numbers above 200 as the text's part 3.0 defines them; the comparison (*) in integers.
# usage: p1_c.py numberfile lo hi out.json [nu_num nu_den U_num U_den uB_num uB_den]
import sys, json, time
from fractions import Fraction as F
from rlib_c import *

path, lo, hi, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
extra = sys.argv[5:]
NU_ = F(16281, 10**6); UB = F(1, 4); WB = F(3, 4); VB = F(11, 20); UA = F(19011, 100000); UBB = F(17, 20)
if extra:
    NU_ = F(int(extra[0]), int(extra[1])); UB = F(int(extra[2]), int(extra[3])); UBB = F(int(extra[4]), int(extra[5]))
t0 = time.time()
head, rows = read_t200(path)
T = Tab(hi)
load_below18(T)
for r in range(18, 201):
    R = rows[r]
    if r % 2 == 0:
        T.set_even(r, R['N'], b=R['b'])
    else:
        T.set_odd(r, R['N'], b=R['b'], os=R['os'])

def fl(fr, n):      # floor(fr * n)
    return fr.numerator * n // fr.denominator

def set_above(s):
    if s % 2 == 0:
        T.set_even(s, fl(NU_, T.Z[s]), O=fl(UB, T.Z[s]))
    else:
        ub = UA + UBB / s
        T.set_odd(s, fl(ub, T.M[s]), b=fl(WB, T.M[s]), os=fl(VB, T.M[s]))

for s in range(201, hi + 1):
    set_above(s)
# os <= O at every odd size (clause (os))
assert all(T.os[r] <= T.O[r] for r in range(3, hi + 1, 2))

res = {}
nsplit = 0; fails = []
for m in range(lo, hi + 1):
    mx = {}
    if m % 2 == 0:
        # of the size m itself only NP_m is taken: hide b, O of m
        bm, Om = T.b[m], T.O[m]; T.b[m] = None; T.O[m] = None
        npm = T.NP[m]; lim = fl(UB, T.Z[m])      # NP_m + row <= floor(Ubar Z)
        for sp in splits(m):
            nsplit += 1
            k, num = T.even_row(m, sp)
            tot = npm + num
            if tot > lim:
                fails.append((m, sp, k))
            if k not in mx or tot > mx[k][0]:
                mx[k] = (tot, sp)
        T.b[m], T.O[m] = bm, Om
        unit = T.Z[m]
    else:
        bm, om = T.b[m], T.os[m]; T.b[m] = None; T.O[m] = None; T.os[m] = None
        num_ = T.NU[m]; limb = fl(WB, T.M[m]); limo = fl(VB, T.M[m])
        for sp in splits(m):
            nsplit += 1
            k, num, osn = T.odd_row(m, sp)
            tot = num_ + num; toto = num_ + osn
            if tot > limb:
                fails.append((m, sp, k))
            if toto > limo:
                fails.append((m, sp, k + '/os'))
            if k not in mx or tot > mx[k][0]:
                mx[k] = (tot, sp)
            ko = k + '/os'
            if ko not in mx or toto > mx[ko][0]:
                mx[ko] = (toto, sp)
        T.b[m] = bm; T.O[m] = bm; T.os[m] = om
        unit = T.M[m]
    res[m] = {k: [str(v[0]), list(v[1])] for k, v in mx.items()}
    res[m]['unit'] = str(unit)
json.dump(dict(lo=lo, hi=hi, nsplit=nsplit, fails=fails, res=res, consts=[str(NU_), str(UB), str(UBB)],
               seconds=time.time() - t0), open(out, 'w'))
print('RESULT p1_c sizes %d..%d: first splits %d, rows that fail %d, seconds %.1f' % (lo, hi, nsplit, len(fails), time.time() - t0))
if fails:
    print('first fails:', fails[:20])
