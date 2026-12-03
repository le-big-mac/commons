# p2_families.py -- part (P2): the heavy rows (the classes other than the largest have together at most 200 elements)
# of every size above 600, family by family, in exact fractions.
# A family is the pair of the two smaller classes (or the smaller class of a row of two classes).  For each family
# the function F(m) below is a sum of products of constants >= 0 and of the numbers R(m, t), ubar(m - t), ubar(m),
# with minima; so F(m + 2) <= F(m), and F at the first size of the parity (602 even, 601 odd) bounds every later size.
# The program checks, for every family:  F(first size) <= the constant of the hypothesis   [the proof];
# and as tests:  the row's exact number by the rules (tail_lib) <= F(m) * M(m)  and  F(m + 2) <= F(m)  at the sizes given.
# usage: p2_families.py circ|star NU_NUMERATOR SIZE [SIZE ...]      (the first two sizes must be 601 and 602 for the proof)
import sys, time
from fractions import Fraction
import tail_lib as tl
import hand_lib as hl

which, nun = sys.argv[1], int(sys.argv[2])
sizes = [int(t) for t in sys.argv[3:]]
hyp = dict(tl.HYP)
hyp['nu'] = Fraction(nun, 1000000)
N = tl.Numbers(which, hyp)
nu, U, W, V = hyp['nu'], hyp['U'], hyp['W'], hyp['V']
ONE = Fraction(1)


def ubar(r):
    assert r % 2 == 1 and r >= 201
    return hyp['u'][0] + hyp['u'][1] / r


def be(t): return Fraction(N.b[t], 2 ** t)          # only table sizes: N.b is read, not filled
def ze(t): return Fraction(tl.Z(t), 2 ** t)
def ce(t): return Fraction(tl.M(t), 2 ** t)
def se(t): return Fraction(N.os[t], 2 ** t)
def pi(t): return Fraction(N.NP[t], 2 ** t)


def nn(t):
    assert t <= 200
    return Fraction(N.gNU(t), 2 ** t)


R = tl.R


def sbar(y, z, m):
    """Bound for S' / M(m) in a row (x, y, z) of one parity, x = m - y - z > 200, y + z <= 200."""
    npyz = N.NP[y + z]
    TY = nu * R(m, z) * Fraction(npyz, 2 ** (z + 1))
    TZ = nu * R(m, y) * Fraction(npyz, 2 ** (y + 1))
    UX = nu * min(ce(z) * R(m, z), ce(y) * R(m, y))
    pr = pi(y + z) * R(m, y + z)
    UY = min(TY, nu * ce(z) * R(m, z), pr)
    UZ = min(TZ, nu * ce(y) * R(m, y), pr)
    D = nu * min(R(m, z), R(m, y))
    return min(UX + UY + UZ + min(TY, TZ, D), TY + UX + UZ, TZ + UX + UY)


def capA(y, z, m):
    """Bound for II / M(m) from (R6): the class X large, of the other parity; Y, Z small."""
    npyz = N.NP[y + z]
    kz = min(ONE, Fraction(2 * tl.M(z) + npyz, 2 ** (z + 1)))
    ky = min(ONE, Fraction(2 * tl.M(y) + npyz, 2 ** (y + 1)))
    return min(ubar(m - z) * kz * R(m, z), ubar(m - y) * ky * R(m, y))


def iib(x, z, m):
    """Bound for II / M(m): the class Y large (of the parity of Z), X and Z small, x + z <= 199."""
    nuxz = N.gNU(x + z)
    return min(nn(x + z) * R(m, x + z) + nu * R(m, x), ubar(m - z) * R(m, z) * min(ONE, Fraction(nuxz, 2 ** (z + 1))))


def qz(z):
    return (W * (be(z) + se(z)) + V * (be(z) - se(z))) / 2


# ---- the families: name -> list of (key, split(m), F_row(m), F_os(m) or None) ----
def families(parity):
    fam = []
    if parity == 0:
        for c in range(2, 201, 2):
            fam.append(('F2', (c,), lambda m, c=c: (m - c, c), lambda m, c=c: nu + ((1 + U) * be(c) - ze(c)) * R(m, c), None))
        for c in range(3, 200, 2):
            fam.append(('F3', (c,), lambda m, c=c: (m - c, c), lambda m, c=c: nu + qz(c) * R(m, c), None))
        for z in range(2, 101, 2):
            for y in range(z, 201 - z, 2):
                fam.append(('F4', (y, z), lambda m, y=y, z=z: (m - y - z, y, z),
                            lambda m, y=y, z=z: nu + (ze(y + z) - 2 * ze(y) * ze(z) + (1 + U) * be(y) * be(z)) * R(m, y + z)
                            + sbar(y, z, m), None))
        for z in range(3, 101, 2):
            for y in range(z, 201 - z, 2):
                ppv = Fraction(tl.PP(N, y, z), 2 ** (y + z))
                fam.append(('F6a', (y, z), lambda m, y=y, z=z: (m - y - z, y, z),
                            lambda m, y=y, z=z, ppv=ppv: nu + capA(y, z, m) + (ppv + U * be(y) * be(z)) * R(m, y + z), None))
        for z in range(3, 198, 2):
            for x in range(2, 200 - z, 2):
                fam.append(('F6b', (x, z), lambda m, x=x, z=z: (m - x - z, x, z),
                            lambda m, x=x, z=z: nu + iib(x, z, m) + (ze(x) * qz(z) + W * (be(x) - ze(x)) * be(z)) * R(m, x + z), None))
    else:
        for c in range(2, 201, 2):
            fam.append(('G2e', (c,), lambda m, c=c: (m - c, c), lambda m, c=c: ubar(m) + W * be(c) * R(m, c),
                        lambda m, c=c: ubar(m) + (V if c in (2, 4) else W) * be(c) * R(m, c)))
        for c in range(3, 200, 2):
            f = lambda m, c=c: ubar(m) + (1 + U) * be(c) * R(m, c)
            fam.append(('G2o', (c,), lambda m, c=c: (m - c, c), f, f))
        for z in range(3, 101, 2):
            for y in range(z, 201 - z, 2):
                fam.append(('G3', (y, z), lambda m, y=y, z=z: (m - y - z, y, z),
                            lambda m, y=y, z=z: ubar(m) + (ze(y + z) + W * be(y) * be(z)) * R(m, y + z) + sbar(y, z, m),
                            lambda m, y=y, z=z: ubar(m) + (ze(y + z) - 2 * ce(y) * ce(z) + W * be(y) * be(z)) * R(m, y + z)
                            + sbar(y, z, m)))
        for z in range(2, 101, 2):
            for y in range(z, 201 - z, 2):
                f = lambda m, y=y, z=z: ubar(m) + capA(y, z, m) + W * be(y) * be(z) * R(m, y + z)
                fam.append(('G4a', (y, z), lambda m, y=y, z=z: (m - y - z, y, z), f, f))
        for x in range(3, 198, 2):
            for z in range(2, 200 - x, 2):
                f = lambda m, x=x, z=z: ubar(m) + iib(x, z, m) + (1 + U) * be(x) * be(z) * R(m, x + z)
                fam.append(('G4b', (x, z), lambda m, x=x, z=z: (m - x - z, x, z), f, f))
    return fam


FAM = {0: families(0), 1: families(1)}
print('# statement %s, nu = %s, U = %s, W = %s, V = %s; families: even sizes %d, odd sizes %d' % (
    which, nu, U, W, V, len(FAM[0]), len(FAM[1])))
first = {0: None, 1: None}
vals_first = {}
allproof = True
for m in sizes:
    t0 = time.time()
    par = m % 2
    Mm = tl.M(m)
    is_first = first[par] is None
    if is_first:
        first[par] = m
    seen_sp = set()
    top = {}
    topex = {}
    cnt = {}
    okall = True; okrow = True; okmono = True; okfirst = True
    for name, key, spf, frow, fos in FAM[par]:
        sp = spf(m)
        sps = tuple(sorted(sp, reverse=True))
        assert sps[0] == m - sum(key) and tl.heavy(sps) and sps[0] > 400
        assert sps not in seen_sp and min(sps) >= 2 and tl.parity_ok(sps) and hl.case_of(sps) is None
        seen_sp.add(sps)
        v = frow(m)
        w = fos(m) if fos is not None else None
        # the proof: at the first size of the parity, F <= the constant
        if par == 0:
            good = v <= U
        else:
            good = v <= W and w <= V
        okall &= good
        # test: the exact row by the rules is at most F * M(m)
        if par == 0:
            k, num = tl.even_row(N, sps)
            okrow &= (num <= v * Mm)
            ex = (Fraction(num, Mm), None)
        else:
            k, num, osn = tl.odd_row(N, sps)
            okrow &= (num <= v * Mm) and (osn <= w * Mm)
            ex = (Fraction(num, Mm), Fraction(osn, Mm))
        # test: monotone in steps of two, and never above the value at the first size
        v2 = frow(m + 2)
        okmono &= v2 <= v
        if fos is not None:
            okmono &= fos(m + 2) <= w
        if is_first:
            vals_first[(name, key)] = (v, w)
        else:
            f0 = vals_first[(name, key)]
            okfirst &= v <= f0[0] and (w is None or w <= f0[1])
        cnt[name] = cnt.get(name, 0) + 1
        for tag, val, e in (('row', v, ex[0]), ('os', w, ex[1])):
            if val is None:
                continue
            kk = name + ' ' + tag
            if val > top.get(kk, (-1,))[0]:
                top[kk] = (val, key, e)
            if e > topex.get(kk, (-1,))[0]:
                topex[kk] = (e, key)
    if is_first:
        allproof &= okall
    if m <= 1100:
        left = set(sp for sp in tl.splits(m) if tl.parity_ok(sp) and hl.case_of(sp) is None)
        nall = sum(1 for sp in tl.splits(m) if tl.parity_ok(sp))
        assert left == seen_sp
        print('m = %d: COVER: %d first splits; %d fall under exactly one family of (P2), the %d others under exactly one case of (P3)' % (
            m, nall, len(seen_sp), nall - len(seen_sp)))
    print('m = %d (%s): %d families; F <= the constant for every family: %s; exact row <= F for every family: %s; '
          'F(m+2) <= F(m) for every family: %s; F(m) <= F(first size): %s; %.1f s' % (
              m, 'FIRST SIZE of its parity, the proof' if is_first else 'test', len(FAM[par]), okall, okrow, okmono,
              okfirst if not is_first else 'n/a', time.time() - t0))
    for kk in sorted(top):
        val, key, e = top[kk]
        print('    %-8s %5d families  largest F = %.6f at the family %s (the exact row there: %.6f); largest exact row %.6f at %s' % (
            kk, cnt[kk.split()[0]], float(val), key, float(e), float(topex[kk][0]), topex[kk][1]))
print('# PROOF PART: F <= constant at the first size of each parity for every family: %s (first sizes %s)' % (allproof, first))
