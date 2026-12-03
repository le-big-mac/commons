# (P2) by the referee's own program, in exact fractions: the ten kinds of family of the text's part 3.4.
# usage: rl_p2.py OUT.json NU_NUM NU_DEN U4_NUM U4_DEN UC_NUM UC_DEN TSV size size ...
#   part A: F(602) for the 10000 families of even m, F(601) (number and (O6)) for the 10000 of odd m
#   part B: at each size given: the exact row by the rules <= F(m)*M(m), and F(m+2) <= F(m); cover at sizes < 700
import sys, time, json
from fractions import Fraction as Fr
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-l2ac')
import rl_rules2 as L
from rl_rules2 import M, Z

outp = sys.argv[1]
nu = (int(sys.argv[2]), int(sys.argv[3]))
uc = (int(sys.argv[6]), int(sys.argv[7]))
tsv = sys.argv[8]
sizes = [int(a) for a in sys.argv[9:]]
t0 = time.time()
N, head, tab = L.table_numbers(path=tsv, nu=nu, uc=uc)
NU_ = Fr(*nu)
Wb, Vb = Fr(3, 4), Fr(11, 20)
U0 = Fr(190110, 10 ** 6)
UC = Fr(*uc)


def ubar(r):
    assert r % 2 == 1 and r >= 201
    return U0 + UC / r


# shares of the table numbers
def beta(t): return Fr(N.b[t], 2 ** t)
def zeta(t): return Fr(Z(t), 2 ** t)
def sigma(t): return Fr(N.os[t], 2 ** t)
def pi_(t): return Fr(N.NP[t], 2 ** t)
def n_(t): return Fr(N.NUo[t], 2 ** t)
def omega(t): return beta(t) - zeta(t)
def q_(t): return (Wb * (beta(t) + sigma(t)) + Vb * (beta(t) - sigma(t))) / 2
def c_(t): return Fr(M(t), 2 ** t)


for t in range(3, 200, 2):
    assert N.os[t] <= N.b[t]
SH = {}
for t in range(1, 201):
    SH[('b', t)] = beta(t)
    SH[('c', t)] = c_(t)
    if t % 2 == 0:
        SH[('z', t)] = zeta(t)
        SH[('p', t)] = pi_(t)
        SH[('w', t)] = omega(t)
        assert SH[('w', t)] >= 0          # (U0)
    else:
        SH[('n', t)] = n_(t)
        if t >= 3:
            SH[('q', t)] = q_(t)


def Sbar(y, z, m, R):
    NPyz = N.NP[y + z]
    tauY = NU_ * R(z) * Fr(NPyz, 2 ** (z + 1))
    tauZ = NU_ * R(y) * Fr(NPyz, 2 ** (y + 1))
    cz, cy = SH[('c', z)], SH[('c', y)]
    a1, a2 = NU_ * cz * R(z), NU_ * cy * R(y)
    sX = min(a1, a2)
    piR = SH[('p', y + z)] * R(y + z)
    sY = min(tauY, a1, piR)
    sZ = min(tauZ, a2, piR)
    Delta = NU_ * min(R(z), R(y))
    return min(sX + sY + sZ + min(tauY, tauZ, Delta), tauY + sX + sZ, tauZ + sX + sY)


def Afun(y, z, m, R):
    NPyz = N.NP[y + z]
    kz = min(Fr(1), Fr(2 * M(z) + NPyz, 2 ** (z + 1)))
    ky = min(Fr(1), Fr(2 * M(y) + NPyz, 2 ** (y + 1)))
    return min(ubar(m - z) * kz * R(z), ubar(m - y) * ky * R(y))


def Bfun(x, z, m, R):
    return min(SH[('n', x + z)] * R(x + z) + NU_ * R(x),
               ubar(m - z) * R(z) * min(Fr(1), Fr(N.NUo[x + z], 2 ** (z + 1))))


def families(par):
    """(kind, family, row as a function of m) for the parity of m."""
    out = []
    if par == 0:
        for c in range(2, 201, 2):
            out.append(('F2', (c,)))
        for c in range(3, 200, 2):
            out.append(('F3', (c,)))
        for z in range(2, 101, 2):
            for y in range(z, 201 - z, 2):
                if y + z <= 200:
                    out.append(('F4', (y, z)))
        for z in range(3, 101, 2):
            for y in range(z, 201 - z, 2):
                if y + z <= 200:
                    out.append(('F6a', (y, z)))
        for x in range(2, 197, 2):
            for z in range(3, 200 - x, 2):
                if x + z <= 199:
                    out.append(('F6b', (x, z)))
    else:
        for c in range(2, 201, 2):
            out.append(('G2e', (c,)))
        for c in range(3, 200, 2):
            out.append(('G2o', (c,)))
        for z in range(3, 101, 2):
            for y in range(z, 201 - z, 2):
                if y + z <= 200:
                    out.append(('G3', (y, z)))
        for z in range(2, 101, 2):
            for y in range(z, 201 - z, 2):
                if y + z <= 200:
                    out.append(('G4a', (y, z)))
        for x in range(3, 198, 2):
            for z in range(2, 200 - x, 2):
                if x + z <= 199:
                    out.append(('G4b', (x, z)))
    return out


def Fval(kind, fam, m, R):
    """F(m) (times M(m) if R is scaled): for even kinds one value; for odd kinds (number, (O6))."""
    if kind == 'F2':
        c = fam[0]
        return NU_ * R(0) + (Fr(5, 4) * SH[('b', c)] - SH[('z', c)]) * R(c)
    if kind == 'F3':
        c = fam[0]
        return NU_ * R(0) + SH[('q', c)] * R(c)
    if kind == 'F4':
        y, z = fam
        return (NU_ * R(0) + (SH[('z', y + z)] - 2 * SH[('z', y)] * SH[('z', z)]
                              + Fr(5, 4) * SH[('b', y)] * SH[('b', z)]) * R(y + z) + Sbar(y, z, m, R))
    if kind == 'F6a':
        y, z = fam
        return (NU_ * R(0) + Afun(y, z, m, R)
                + (Fr(L.PP(N, y, z), 2 ** (y + z)) + Fr(1, 4) * SH[('b', y)] * SH[('b', z)]) * R(y + z))
    if kind == 'F6b':
        x, z = fam
        return (NU_ * R(0) + Bfun(x, z, m, R)
                + (SH[('z', x)] * SH[('q', z)] + Wb * SH[('w', x)] * SH[('b', z)]) * R(x + z))
    um = ubar(m) * R(0)
    if kind == 'G2e':
        c = fam[0]
        num = um + Wb * SH[('b', c)] * R(c)
        o6 = um + Vb * SH[('b', c)] * R(c) if c in (2, 4) else num
        return num, o6
    if kind == 'G2o':
        c = fam[0]
        v = um + Fr(5, 4) * SH[('b', c)] * R(c)
        return v, v
    if kind == 'G3':
        y, z = fam
        s = Sbar(y, z, m, R)
        bb = Wb * SH[('b', y)] * SH[('b', z)]
        num = um + (SH[('z', y + z)] + bb) * R(y + z) + s
        e3 = SH[('z', y + z)] - 2 * SH[('c', y)] * SH[('c', z)]
        assert e3 >= 0
        o6 = um + (e3 + bb) * R(y + z) + s
        return num, o6
    if kind == 'G4a':
        y, z = fam
        v = um + Afun(y, z, m, R) + Wb * SH[('b', y)] * SH[('b', z)] * R(y + z)
        return v, v
    if kind == 'G4b':
        x, z = fam
        v = um + Bfun(x, z, m, R) + Fr(5, 4) * SH[('b', x)] * SH[('b', z)] * R(x + z)
        return v, v
    raise ValueError(kind)


def family_row(kind, fam, m):
    if len(fam) == 1:
        return (m - fam[0], fam[0])
    a, b = fam
    return tuple(sorted((m - a - b, a, b), reverse=True))


def bound_of(kind):
    """constants to prove: (for the number, for (O6))."""
    if kind[0] == 'F':
        return (Fr(1, 4), None)
    if kind in ('G2e', 'G3'):
        return (Fr(3, 4), Fr(11, 20))
    return (Fr(11, 20), Fr(11, 20))


def ratioR(m):
    Mm = M(m)
    cache = {}

    def R(t):
        v = cache.get(t)
        if v is None:
            v = Fr(M(m - t) << t, Mm)
            cache[t] = v
        return v
    return R


def scaledR(m):
    cache = {}

    def R(t):
        v = cache.get(t)
        if v is None:
            v = M(m - t) << t
            cache[t] = v
        return v
    return R


res = {'nu': nu, 'uc': uc, 'tsv': tsv, 'A': {}, 'B': {}}
# ---- part A ----
for par, m in ((0, 602), (1, 601)):
    fams = families(par)
    R = ratioR(m)
    counts = {}
    best = {}
    fails = []
    for kind, fam in fams:
        counts[kind] = counts.get(kind, 0) + 1
        v = Fval(kind, fam, m, R)
        bd = bound_of(kind)
        if par == 0:
            vals = (('number', v, bd[0]),)
        else:
            vals = (('number', v[0], bd[0]), ('O6', v[1], bd[1]))
            assert v[1] <= v[0]
        for which, val, b in vals:
            if val > b:
                fails.append((kind, fam, which, float(val)))
            k = (kind, which)
            if k not in best or val > best[k][0]:
                best[k] = (val, fam)
    print('part A  m =', m, ' families:', len(fams), counts, ' F above its constant:', fails[:20], len(fails))
    for k in sorted(best):
        val, fam = best[k]
        print('   %-4s %-7s largest F %s (nearest) at family %s' % (k[0], k[1], L.dec6(val.numerator, val.denominator), fam))
    res['A'][m] = {'families': len(fams), 'counts': counts, 'fails': fails,
                   'best': [[k[0], k[1], L.dec6(v[0].numerator, v[0].denominator), list(v[1])] for k, v in sorted(best.items())]}
sys.stdout.flush()

# ---- part B ----
for m in sizes:
    par = m % 2
    fams = families(par)
    Rm, Rm2 = scaledR(m), scaledR(m + 2)
    Mm, Mm2 = M(m), M(m + 2)
    nfail_row = 0
    nfail_mon = 0
    rowset = set()
    bigrow = None
    bigo6 = None
    examples = []
    for kind, fam in fams:
        sp = family_row(kind, fam, m)
        rowset.add(sp)
        v = Fval(kind, fam, m, Rm)
        v2 = Fval(kind, fam, m + 2, Rm2)
        if par == 0:
            k_, num = L.row_even(N, m, sp)
            if num > v:
                nfail_row += 1
                examples.append((kind, fam, 'row'))
            if v2 * Mm > v * Mm2:
                nfail_mon += 1
                examples.append((kind, fam, 'mon'))
            if bigrow is None or num > bigrow[0]:
                bigrow = (num, sp, kind, v)
        else:
            k_, num, o6 = L.row_odd(N, m, sp)
            if num > v[0] or o6 > v[1]:
                nfail_row += 1
                examples.append((kind, fam, 'row'))
            if v2[0] * Mm > v[0] * Mm2 or v2[1] * Mm > v[1] * Mm2:
                nfail_mon += 1
                examples.append((kind, fam, 'mon'))
            if bigrow is None or num > bigrow[0]:
                bigrow = (num, sp, kind, v[0])
            if bigo6 is None or o6 > bigo6[0]:
                bigo6 = (o6, sp, kind, v[1])
    line = {'families': len(fams), 'row_above_F': nfail_row, 'F_rises': nfail_mon, 'examples': examples[:10],
            'largest_row': [L.dec6(bigrow[0], Mm), list(bigrow[1]), bigrow[2],
                            L.dec6(bigrow[3].numerator, bigrow[3].denominator * Mm)]}
    if bigo6:
        line['largest_O6'] = [L.dec6(bigo6[0], Mm), list(bigo6[1]), bigo6[2],
                              L.dec6(bigo6[3].numerator, bigo6[3].denominator * Mm)]
    # single rows named in the text
    if par == 0:
        for fam in ((11, 11), (13, 13), (17, 9), (15, 11)):
            sp = family_row('F6a', fam, m)
            num = L.row_even(N, m, sp)[1]
            v = Fval('F6a', fam, m, Rm)
            line['row' + str(fam)] = [L.dec6(num, Mm), L.dec6(v.numerator, v.denominator * Mm)]
        sp = family_row('F4', (2, 2), m)
        line['row(2, 2)'] = [L.dec6(L.row_even(N, m, sp)[1], Mm)]
    if m < 700:
        # the cover: family rows = the heavy first splits with no class of one element
        heavy = set()
        nall = 0
        for sp in L.splits(m):
            nall += 1
            if m - sp[0] <= 200 and len(sp) >= 2 and min(sp) >= 2:
                heavy.add(sp)
        line['first_splits'] = nall
        line['heavy_no_one'] = len(heavy)
        line['family_rows_equal_heavy'] = (heavy == rowset and len(rowset) == len(fams))
    res['B'][m] = line
    print('part B  m =', m, line, ' seconds', round(time.time() - t0, 1))
    sys.stdout.flush()
    with open(outp, 'w') as f:
        json.dump(res, f)
with open(outp, 'w') as f:
    json.dump(res, f)
print('seconds', round(time.time() - t0, 1))
