# sanum.py -- the numbers NP*(m) of result.md, exact fractions.  Usage: sanum.py MLOW MHIGH
import sys, json, time
from fractions import Fraction as F
from math import comb
import salib as L

t0 = time.time()
mlow, mhigh = int(sys.argv[1]), int(sys.argv[2])
REFINE = (len(sys.argv) < 4 or sys.argv[3] != 'plain')
TAG = '' if REFINE else '-plain'
print('Lemma A6 used:', REFINE)
RM = mhigh
pats = L.patterns_upto(33)
pp = [x for x in pats if len(x) == 1]
p2 = [x for x in pats if len(x) == 2]
p3 = [x for x in pats if len(x) >= 3]
print('patterns without 3 with N(d*) <= 33:', len(pats), 'prime powers', len(pp), 'two primes', len(p2), 'three or more', len(p3))
assert (len(pats), len(pp), len(p2), len(p3)) == (1961, 24, 153, 1784)
print('W_alpha57(1), (2), (3):', L.W_alpha57(1), L.W_alpha57(2), L.W_alpha57(3))
assert L.W_alpha57(1) == F(4097, 16777216) and L.W_alpha57(2) == F(442449, 2147483648) and L.W_alpha57(3) == F(294957, 2147483648)
assert L.W_alpha(5, 7, 1) == F(1, 2048)

primes = sorted(set(p for (p, j), in pp))
V = {}
X5 = None
for p in primes:
    Xint, Aint = L.cell_tables(p, RM)
    if p == 5:
        ex = [0] * (RM + 1)
        arg = [None] * (RM + 1)
        for R in range(5, RM + 1):
            v, a = L.x_exact(5, R)
            assert v <= Xint[R], (R, v, Xint[R])
            ex[R] = v
            arg[R] = a
        worst = max((F(Xint[R], ex[R]) for R in range(10, RM + 1) if ex[R]), default=None)
        print('p = 5: sum of maxima over exact maximum, largest quotient for R >= 10:', float(worst))
        X5 = (ex, arg)
        Xint = ex
    Dt, Vt, Pot = L.direct_tables(Xint, Aint, RM, RM // 2)
    V[p] = Dt
    VE = globals().setdefault('VE', {}); VE[p] = Vt
    PO = globals().setdefault('PO', {}); PO[p] = Pot
    print('tables for p =', p, 'done at', round(time.time() - t0, 1), 's', flush=True)

SEARCH = {26: 118578, 28: 449768, 30: 1706448, 32: 6502232, 34: 24868434, 36: 95428130, 40: 1415753058,
          44: 21171290632, 48: 319204452038, 52: 4843320774830, 60: 1130414067831466}
NPEX = {10: 2, 12: 8, 14: 34, 16: 136, 18: 544, 20: 2178, 22: 8206, 24: 30928}

rows = []
for m in range(mlow, mhigh + 1, 2):
    two = 2 ** m
    tot = F(0)
    parts = {}
    for (p, j), in pp:
        if L.N_of(((p, j),)) > m:
            continue
        G = 1 + (j - 1) * (p - 1)
        dv = 0
        dk = None
        for k in range(G, m // 2 + 1):
            if V[p][k][m] > dv:
                dv, dk = V[p][k][m], k
        direct = F(dv, two)
        dcase = None
        if dk is not None:
            dcase = 'even cells' if VE[p][dk][m] >= PO[p][dk][m] else 'two odd cells'
        att = [x for x in p2 if x[0] == (p, j) and L.N_of(x) <= m]
        sC = F(0)
        sJ = F(0)
        det = []
        for x in att:
            tC = L.two_prime_term(x, m, 'C', REFINE, RM)
            tJ = L.two_prime_term(x, m, 'J', REFINE, RM)
            assert tJ[0] <= tC[0]
            sC += tC[0]
            sJ += tJ[0]
            det.append((x, tC, tJ))
        bF = sC
        bH = direct + sJ
        cost = max(bF, bH)
        tot += cost
        parts[(p, j)] = dict(direct=direct, dk=dk, dcase=dcase, sC=sC, sJ=sJ, cost=cost, branch=('NS fails' if bF > bH else 'NS holds'), det=det)
    s3 = F(0)
    for x in p3:
        if L.N_of(x) <= m:
            s3 += L.many_prime_term(x, m)
    tot += s3
    tail = L.TAIL / 2 if m >= 36 else F(0)
    tot += tail
    npstar = 2 * ((tot * two // 2).__floor__())
    Z = comb(m, m // 2)
    j_even = 2 * (F(46355, 10 ** 7) * two / 2).__floor__()
    need1 = F(34766, 10 ** 7) * two
    need2 = F(35, 1000) * Z
    g5 = parts[(5, 1)]
    g25 = parts.get((5, 2))
    g7 = parts.get((7, 1))
    others = tot - s3 - tail - g5['cost'] - (g25['cost'] if g25 else 0) - (g7['cost'] if g7 else 0)
    d57 = [d for d in g5['det'] if d[0] == ((5, 1), (7, 1))]
    row = dict(m=m, npstar=npstar, share2=float(F(npstar, two)), shareZ=float(F(npstar, Z)),
               ofJ=float(F(npstar, j_even)), of1=float(npstar / need1), of2=float(npstar / need2),
               ofneed=float(npstar / min(need1, need2)),
               g5=float(g5['cost']), g5branch=g5['branch'], g5direct=float(g5['direct']), g5dk=g5['dk'], g5case=g5['dcase'],
               g5sC=float(g5['sC']), g5sJ=float(g5['sJ']),
               t57C=(float(d57[0][1][0]), d57[0][1][1], d57[0][1][2]) if d57 else None,
               t57J=(float(d57[0][2][0]), d57[0][2][1], d57[0][2][2]) if d57 else None,
               x5=float(F(X5[0][m], two)), x5at=X5[1][m],
               g25=float(g25['cost']) if g25 else 0.0, g25branch=g25['branch'] if g25 else '',
               g7=float(g7['cost']) if g7 else 0.0, g7branch=g7['branch'] if g7 else '',
               others=float(others), s3=float(s3), tail=float(tail), total=float(tot),
               search=SEARCH.get(m), npex=NPEX.get(m))
    if m in SEARCH:
        assert npstar >= SEARCH[m], (m, npstar, SEARCH[m])
        row['over_search'] = float(F(npstar, SEARCH[m]))
    if m in NPEX:
        assert npstar >= NPEX[m], (m, npstar, NPEX[m])
        row['over_np'] = float(F(npstar, NPEX[m]))
    row['below_need'] = bool(npstar <= min(need1, need2))
    row['below_J'] = bool(npstar <= j_even)
    rows.append(row)
    print(json.dumps(row), flush=True)
json.dump(rows, open('sanum%s-%d-%d.json' % (TAG, mlow, mhigh), 'w'))
print('done', round(time.time() - t0, 1), 's')
