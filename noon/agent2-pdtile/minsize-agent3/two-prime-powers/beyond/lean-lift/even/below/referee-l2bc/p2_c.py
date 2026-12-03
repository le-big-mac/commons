# (P2) by the referee: the family functions of the text's part 3.2, in exact fractions, from the formulas of the text
# (S-bar, A, J and the kinds), at the sizes given; against the bounds; against the integer rows by my rule functions;
# and against the same functions two sizes on.
# usage: p2_c.py numberfile out.json m1 m2 ... [--norows] [--consts nu_n nu_d U_n U_d ub_n ub_d]
import sys, json, time
from fractions import Fraction as F
from lazy_c import *

args = sys.argv[1:]
path = args[0]; out = args[1]
rest = args[2:]
norows = '--norows' in rest
K = Consts()
if '--consts' in rest:
    i = rest.index('--consts'); c = [int(v) for v in rest[i + 1:i + 7]]
    K = Consts(nu=F(c[0], c[1]), U=F(c[2], c[3]), ub=F(c[4], c[5]))
    rest = rest[:i] + rest[i + 7:]
sizes = [int(a) for a in rest if not a.startswith('--')]
T = TabLazy(path, K)
nu, U, W, V = K.nu, K.U, K.W, K.V

# table quantities for s <= 200
def beta(s): return F(T.b[s], 2 ** s)
def zeta(s): return F(T.Z[s], 2 ** s)
def mu(s): return F(T.NU[s], 2 ** s)
def pi_(s): return F(T.NP[s], 2 ** s)
def cc(s): return F(T.M[s], 2 ** s)
def osr(s): return F(T.os[s], 2 ** s)
def pp(y, z): return F(T.PP(y, z), 2 ** (y + z))

def families(m):
    """returns dict key -> (F_row, F_os or None, split)"""
    Mm = T.M[m]
    Rc = {}
    def R(s):
        if s not in Rc:
            assert 0 <= s <= m - 1
            Rc[s] = F(T.M[m - s] * 2 ** s, Mm)
        return Rc[s]
    def ub(s):
        assert (m - s) % 2 == 1 and m - s > 200
        return K.ubar(m - s)
    def Sbar(y, z):
        t = y + z; NPt = T.NP[t]
        aX = nu * min(cc(z) * R(z), cc(y) * R(y))
        tY = nu * R(z) * F(NPt, 2 ** (z + 1)); tZ = nu * R(y) * F(NPt, 2 ** (y + 1))
        aY = min(tY, nu * cc(z) * R(z), pi_(t) * R(t)); aZ = min(tZ, nu * cc(y) * R(y), pi_(t) * R(t))
        d = nu * min(R(z), R(y))
        return min(aX + aY + aZ + min(tY, tZ, d), tY + aX + aZ, tZ + aX + aY)
    def A(y, z):
        t = y + z; NPt = T.NP[t]
        def k(s): return min(F(1), F(2 * T.M[s] + NPt, 2 ** (s + 1)))
        return min(ub(z) * k(z) * R(z), ub(y) * k(y) * R(y))
    def J(x, z):
        t = x + z; NUt = T.NU[t]
        return min(ub(z) * min(F(1), F(NUt, 2 ** (z + 1))) * R(z),
                   mu(t) * R(t) + F(NUt, 2 ** (x + 1)) * nu * R(x),
                   min(ub(z) * cc(z) * R(z), mu(t) * R(t)) + nu * R(x))
    fam = {}
    if m % 2 == 0:
        for c in range(2, 201, 2):
            fam[('Eb', c)] = (nu + ((1 + U) * beta(c) - zeta(c)) * R(c), None, (m - c, c))
        for c in range(3, 200, 2):
            fam[('Ec', c)] = (nu + ((W + V) * beta(c) + (W - V) * osr(c)) / 2 * R(c), None, (m - c, c))
        for z in range(2, 101, 2):
            for y in range(z, 201 - z, 2):
                t = y + z
                assert t <= 200
                fam[('Ed', y, z)] = (nu + (zeta(t) - 2 * zeta(y) * zeta(z) + (1 + U) * beta(y) * beta(z)) * R(t) + Sbar(y, z), None, (m - t, y, z))
        for c in range(1, 200):
            if c % 2 == 1:
                f = nu + ub(c) * mu(c + 1) * R(c)
            else:
                f = nu + (1 + nu) * mu(c + 1) * R(c)
            fam[('Ee', c)] = (f, None, (m - 1 - c, c, 1))
        for z in range(3, 101, 2):
            for y in range(z, 201 - z, 2):
                t = y + z
                assert t <= 200
                fam[('Ef', y, z)] = (nu + A(y, z) + (pp(y, z) + U * beta(y) * beta(z)) * R(t), None, (m - t, y, z))
        for x in range(2, 198, 2):
            for z in range(3, 200 - x, 2):
                t = x + z
                assert t <= 199
                f = nu + J(x, z) + (zeta(x) * ((W + V) * beta(z) + (W - V) * osr(z)) / 2 + (beta(x) - zeta(x)) * W * beta(z)) * R(t)
                fam[('Eg', x, z)] = (f, None, (m - t, max(x, z), min(x, z)))
    else:
        u0 = K.ubar(m)
        for c in range(2, 201):
            if c % 2 == 0:
                f = u0 + W * beta(c) * R(c)
                fo = u0 + V * beta(c) * R(c) if c in (2, 4) else f
            else:
                f = u0 + (1 + U) * beta(c) * R(c); fo = f
            fam[('Ob', c)] = (f, fo, (m - c, c))
        for z in range(3, 101, 2):
            for y in range(z, 201 - z, 2):
                t = y + z
                s = Sbar(y, z); w = W * beta(y) * beta(z) * R(t)
                fam[('Oc', y, z)] = (u0 + zeta(t) * R(t) + s + w, u0 + (zeta(t) - 2 * cc(y) * cc(z)) * R(t) + s + w, (m - t, y, z))
        for z in range(2, 101, 2):
            for y in range(z, 201 - z, 2):
                t = y + z
                f = u0 + A(y, z) + W * beta(y) * beta(z) * R(t)
                fam[('Od1', y, z)] = (f, f, (m - t, y, z))
        for x in range(3, 198, 2):
            for z in range(2, 200 - x, 2):
                t = x + z
                assert t <= 199
                f = u0 + J(x, z) + (1 + U) * beta(x) * beta(z) * R(t)
                fam[('Od2', x, z)] = (f, f, (m - t, max(x, z), min(x, z)))
        for c in range(1, 200):
            if c % 2 == 1:
                f = u0 + (1 + nu) * mu(c + 1) * R(c)
                fo = u0 + (pi_(c + 1) + nu * mu(c + 1)) * R(c)
            else:
                f = u0 + ub(c) * mu(c + 1) * R(c); fo = f
            fam[('Oe', c)] = (f, fo, (m - 1 - c, c, 1))
    return fam

def heavy_splits(m):
    s = set()
    for c in range(2, 201):
        s.add((m - c, c))
    for r in range(1, 101):
        for q in range(r, 201 - r):
            s.add((m - q - r, q, r))
    return s

def six(fr):
    n = fr.numerator * 10 ** 6
    d = -((-n) // fr.denominator)     # rounded up
    return '%d.%06d' % (d // 10 ** 6, d % 10 ** 6)

res = {}
for m in sizes:
    t0 = time.time()
    fam = families(m)
    even = m % 2 == 0
    bound = U if even else W
    unit = T.M[m]
    # cover: the families stand for pairwise different first splits, exactly the heavy ones but (m), (m-1,1)
    sps = [v[2] for v in fam.values()]
    assert len(set(sps)) == len(sps)
    assert set(sps) == heavy_splits(m), (len(set(sps)), len(heavy_splits(m)))
    assert all(sp[0] >= sp[1] and sp[0] > 400 and sum(sp) == m for sp in sps)
    above = 0; aboveos = 0; held = 0; nothld = []
    best = {}; bestgap = {}
    base = T.NP[m] if even else T.NU[m]
    for key, (f, fo, sp) in fam.items():
        kind = key[0]
        if f > bound: above += 1
        if fo is not None and fo > V: aboveos += 1
        if kind not in best or f > best[kind][0]: best[kind] = (f, key[1:], sp)
        if fo is not None:
            ko = kind + '/os'
            if ko not in best or fo > best[ko][0]: best[ko] = (fo, key[1:], sp)
        if not norows:
            if even:
                k, num = T.even_row(m, sp)
                ok = (base + num) * f.denominator <= f.numerator * unit
                gap = f - F(base + num, unit)
            else:
                k, num, osn = T.odd_row(m, sp)
                ok = (base + num) * f.denominator <= f.numerator * unit and (base + osn) * fo.denominator <= fo.numerator * unit
                gap = f - F(base + num, unit)
            if ok: held += 1
            else: nothld.append((key, sp))
            if kind not in bestgap or gap > bestgap[kind][0]: bestgap[kind] = (gap, key[1:])
    # the same functions two sizes on: no rise
    fam2 = families(m + 2)
    rises = 0
    for key in fam:
        if fam2[key][0] > fam[key][0]: rises += 1
        if fam[key][1] is not None and fam2[key][1] > fam[key][1]: rises += 1
    nfam = len(fam)
    print('m = %d: families %d; above the bound (%s): %d; os above 11/20: %d; integer rows held: %s of %d%s; functions that rise from m to m+2: %d; seconds %.1f'
          % (m, nfam, six(bound), above, aboveos, 'not formed' if norows else held, nfam, '' if not nothld else ' NOT HELD: %s' % nothld[:10], rises, time.time() - t0))
    cnt = {}
    for key in fam: cnt[key[0]] = cnt.get(key[0], 0) + 1
    for kind in sorted(best):
        f, kk, sp = best[kind]
        g = bestgap.get(kind)
        print('   %-7s families %5d  largest %s at %s row %s%s' % (kind, cnt.get(kind.split('/')[0], 0), six(f), kk, sp,
              '' if g is None else '  largest (function - integer row)/unit %s at %s' % (six(g[0]), g[1])))
    res[m] = dict(nfam=nfam, above=above, aboveos=aboveos, held=None if norows else held, rises=rises,
                  best={k: [six(v[0]), list(v[1]), list(v[2])] for k, v in best.items()},
                  all={'|'.join(map(str, key)): [six(v[0]), None if v[1] is None else six(v[1])] for key, v in fam.items()})
    sys.stdout.flush()
json.dump(res, open(out, 'w'))
print('RESULT p2_c done')
