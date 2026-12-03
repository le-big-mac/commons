# sanum2.py -- the numbers of the revised result.md (after the referees), exact fractions.
# Usage: sanum2.py MLOW MHIGH.   Beside NP*(m) it forms: NP°(m) (without P2's Lemma J (ii) and J'),
# the same two without Lemma A6, NP* with X_5 read as a sum of maxima, the share of the prime power terms.
import sys, json, time
from fractions import Fraction as F
from math import comb
import salib as L

t0 = time.time()
mlow, mhigh = int(sys.argv[1]), int(sys.argv[2])
RM = mhigh
pats = L.patterns_upto(33)
pp = [x for x in pats if len(x) == 1]
p2 = [x for x in pats if len(x) == 2]
p3 = [x for x in pats if len(x) >= 3]
assert (len(pats), len(pp), len(p2), len(p3)) == (1961, 24, 153, 1784)

# least even m at which a pattern without 3 with N(d*) > 33 can have a signing: m >= 2(G-1) + P
first_tail = None
for x in L.patterns_upto(41):
    if L.N_of(x) > 33:
        need = 2 * (L.G_of(x) - 1) + max(p for p, j in x)
        if first_tail is None or need < first_tail[0]:
            first_tail = (need, x)
print('least m with 2(G-1)+P <= m among the patterns with 33 < N(d*) <= 41:', first_tail)
assert first_tail[0] == 37
TAIL_FROM = 38

primes = sorted(set(p for (p, j), in pp))
D = {}
DS = None
X5 = None
for p in primes:
    Xint, Aint = L.cell_tables(p, RM)
    if p == 5:
        ex = [0] * (RM + 1)
        arg = [None] * (RM + 1)
        for R in range(5, RM + 1):
            v, a = L.x_exact(5, R)
            assert v <= Xint[R]
            ex[R] = v
            arg[R] = a
        X5 = (ex, arg)
        DS = L.direct_tables(Xint, Aint, RM, RM // 2)[0]      # X_5 as a sum of maxima
        Xint = ex
    D[p] = L.direct_tables(Xint, Aint, RM, RM // 2)[0]
print('tables done at', round(time.time() - t0, 1), 's', flush=True)

SEARCH = {26: 118578, 28: 449768, 30: 1706448, 32: 6502232, 34: 24868434, 36: 95428130, 40: 1415753058,
          44: 21171290632, 48: 319204452038, 52: 4843320774830, 60: 1130414067831466}
NPEX = {10: 2, 12: 8, 14: 34, 16: 136, 18: 544, 20: 2178, 22: 8206, 24: 30928}
OLD = {}
for line in open('np-star.as-returned.tsv').read().splitlines()[1:]:
    c = line.split('\t')
    OLD[int(c[0])] = (int(c[1]), int(c[-1]))


def even(tot, two):
    return 2 * ((tot * two // 2).__floor__())


rows = []
for m in range(mlow, mhigh + 1, 2):
    two = 2 ** m
    Z = comb(m, m // 2)
    need1 = F(34766, 10 ** 7) * two
    need2 = F(35, 1000) * Z
    need = min(need1, need2)
    U = dict(star=F(0), circ=F(0), noA6=F(0), none=F(0), sumx=F(0))
    ppsum = F(0)
    parts = {}
    for (p, j), in pp:
        if L.N_of(((p, j),)) > m:
            continue
        G = 1 + (j - 1) * (p - 1)
        dv = max([D[p][k][m] for k in range(G, m // 2 + 1)] + [0])
        direct = F(dv, two)
        directS = direct
        if p == 5:
            directS = F(max([DS[k][m] for k in range(G, m // 2 + 1)] + [0]), two)
        att = [x for x in p2 if x[0] == (p, j) and L.N_of(x) <= m]
        sC = sJ = sCp = sJp = F(0)
        t57 = None
        for x in att:
            tC = L.two_prime_term(x, m, 'C', True, RM)[0]
            tJ = L.two_prime_term(x, m, 'J', True, RM)[0]
            tCp = L.two_prime_term(x, m, 'C', False, RM)[0]
            tJp = L.two_prime_term(x, m, 'J', False, RM)[0]
            assert tJ <= tC <= tCp and tJ <= tJp <= tCp
            sC += tC; sJ += tJ; sCp += tCp; sJp += tJp
            if x == ((5, 1), (7, 1)):
                t57 = (tC, tJ)
        U['star'] += max(sC, direct + sJ)
        U['circ'] += direct + sC
        U['noA6'] += max(sCp, direct + sJp)
        U['none'] += direct + sCp
        U['sumx'] += max(sC, directS + sJ)
        ppsum += direct
        parts[(p, j)] = dict(direct=direct, sC=sC, sJ=sJ, cost=max(sC, direct + sJ), branch=('NS fails' if sC > direct + sJ else 'NS holds'), t57=t57)
    s3 = F(0)
    for x in p3:
        if L.N_of(x) <= m:
            s3 += L.many_prime_term(x, m)
    tail = L.TAIL / 2 if m >= TAIL_FROM else F(0)
    for key in U:
        U[key] += s3 + tail
    NPs = {key: even(U[key], two) for key in U}
    old36 = even(U['star'] + (L.TAIL / 2 if m == 36 else 0), two)
    if m in OLD:
        assert old36 == OLD[m][0], (m, old36, OLD[m])
        assert even(U['noA6'] + (L.TAIL / 2 if m == 36 else 0), two) == OLD[m][1], m
    npstar = NPs['star']
    if m >= 26:
        assert npstar < need1 and npstar < need2, m           # Theorem B (a), strict
    if m in SEARCH:
        assert npstar >= SEARCH[m]
    if m in NPEX:
        assert npstar >= NPEX[m]
    g5 = parts[(5, 1)]
    g25 = parts.get((5, 2))
    g7 = parts.get((7, 1))
    tot = U['star']
    others = tot - s3 - tail - g5['cost'] - (g25['cost'] if g25 else 0) - (g7['cost'] if g7 else 0)
    j_even = 2 * (F(46355, 10 ** 7) * two / 2).__floor__()
    row = dict(m=m, npstar=npstar, share2=float(F(npstar, two)), shareZ=float(F(npstar, Z)), shareZ9=str(round(float(F(npstar, Z)), 9)),
               ofJ=float(F(npstar, j_even)), of1=float(npstar / need1), of2=float(npstar / need2), ofneed=float(npstar / need),
               g5=float(g5['cost']), g5branch=g5['branch'], g5direct=float(g5['direct']), g5sC=float(g5['sC']), g5sJ=float(g5['sJ']),
               t57C=float(g5['t57'][0]) if g5['t57'] else None, t57J=float(g5['t57'][1]) if g5['t57'] else None,
               g25=float(g25['cost']) if g25 else 0.0, g25direct=float(g25['direct']) if g25 else 0.0, g7=float(g7['cost']) if g7 else 0.0,
               others=float(others), s3=float(s3), tail=float(tail), total=float(tot),
               ppsum=float(ppsum), ppshare=float(ppsum / tot), pp5share=float(g5['direct'] / tot),
               x5=float(F(X5[0][m], two)), x5at=X5[1][m], old_npstar=OLD.get(m, (None, None))[0],
               search=SEARCH.get(m), npex=NPEX.get(m))
    for key in ('circ', 'noA6', 'none', 'sumx'):
        v = NPs[key]
        row['np_' + key] = v
        row['of1_' + key] = float(v / need1)
        row['of2_' + key] = float(v / need2)
        row['below_' + key] = bool(v < need1 and v < need2)
        row['overstar_' + key] = float(F(v, npstar))
    if m in SEARCH:
        row['over_search'] = float(F(npstar, SEARCH[m]))
    if m in NPEX:
        row['over_np'] = float(F(npstar, NPEX[m]))
    rows.append(row)
    print(json.dumps(row), flush=True)
json.dump(rows, open('sanum2-%d-%d.json' % (mlow, mhigh), 'w'))
print('done', round(time.time() - t0, 1), 's')
