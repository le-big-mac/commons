# refrows.py -- referee: the rows of part (P3) in exact integers, formed from R's rules with the table numbers up to 200
# and the hypothesis numbers above; each row under exactly one case (my own reading of the text's case conditions, with
# the side conditions that each estimate uses asserted); the number in the FORM that the estimate bounds, and (where
# cheap) the least number that the rules allow, against the text's six-place constant.
# usage: refrows.py full m [m ...]      every first split of m (H4/J3 with their sums)
#        refrows.py mixed m [m ...]     every first split but the rows of three classes of one parity
#        refrows.py pick m [m ...]      chosen rows of a large m (boundaries of the cases)
import sys
from fractions import Fraction as F
import reflib as rl
from reflib import M, Z, Esum

T = rl.Tab()
C6 = dict(H1=16281, H5=190374, H2=55053, H3=53721, H4=126615, H6a1=234996, H6b1=115920, H6a2=236625, H6b2=173957,
          J1=191525, J2=256251, J3=332345, J4a=513526, J4b=311283, J5ee=249125, J5o1=700511, J5o3=608832, J5os=233213)
MIL = 10 ** 6


def heavy(sp):
    return sum(sp[1:]) <= 200


def even_row(sp):
    """m even. returns (case, form number, least number or None); None for a heavy row without a class of one."""
    m = sum(sp); k = len(sp)
    np_m = T.NP(m)
    if k == 1 or (k == 2 and sp[1] == 1):
        return 'H1', np_m, np_m
    if k == 3 and sp[2] == 1:
        a, c = sp[0], sp[1]
        assert (a + c) % 2 == 1
        v = np_m + T.R5(a, c)
        return 'H5', v, v
    if heavy(sp):
        return None
    if k == 2:
        a, c = sp
        if a % 2 == 0:
            assert c % 2 == 0 and c >= 202 and a >= c
            v = np_m + T.b(a) * T.b(c) - Z(a) * Z(c)
            return 'H2', v, v
        assert c % 2 == 1 and c >= 201 and a >= c
        v = np_m + T.PP(a, c)
        return 'H3', v, v
    if all(t % 2 == 0 for t in sp):
        x, y, z = sp
        assert x >= y >= z >= 2 and y + z >= 202 and x >= 202 and y >= 102 and 3 * z <= m and x + z > 200
        assert 202 <= y + z and 3 * (y + z) <= 2 * m and 2 * y <= m
        e = Esum(x, y, z, 1)
        r2 = T.b(x) * T.b(y) * T.b(z) - Z(x) * Z(y) * Z(z)
        sform = 2 * T.NP(x + y) * M(z) + T.NP(x + z) * M(y) + (T.NP(x + y) << z)
        sb = T.Sbound(x, y, z)
        assert sb <= sform
        return 'H4', np_m + e + sform + r2, np_m + e + sb + r2
    # one even class x, two odd classes y >= z >= 3
    xs = [t for t in sp if t % 2 == 0]; ods = sorted([t for t in sp if t % 2 == 1], reverse=True)
    assert len(xs) == 1 and len(ods) == 2
    x = xs[0]; y, z = ods
    assert x >= 2 and y >= z >= 3 and y + z >= 202 and x + z >= 201 and x + y >= 201
    iii = Z(x) * T.PP(y, z) + T.O(x) * T.O(y) * T.O(z)
    alpha = T.NU(x + y) << z
    beta = T.NU(x + y) * M(z) + (T.NP(y + z) << x)
    least = np_m + min(T.R6(x, y, z), T.R6pp(x, y, z)) + iii
    assert T.R6(x, y, z) <= alpha and T.R6pp(x, y, z) <= beta
    if z <= 99:
        if 20 * z < m:
            assert m - z >= 573 and (m - z) % 2 == 1 and x >= 201 - z and y >= 202 - z and 3 <= z <= 99
            return 'H6a1', np_m + alpha + iii, least
        assert z >= 31 and m <= 1980 and x >= 102 and y >= 31 and 2 * z <= m and 10 * (m - x) >= m
        return 'H6b1', np_m + beta + iii, least
    assert z >= 101 and y >= 101
    if 40 * z < m:
        assert m >= 4042 and m - z >= 3941 and (m - z) % 2 == 1
        return 'H6a2', np_m + alpha + iii, least
    assert 20 * (y + z) >= m and 2 * z <= m
    return 'H6b2', np_m + beta + iii, least


def odd_row(sp):
    """m odd. returns (case for the number, form number, least or None, case for (O6), form (O6) number)."""
    m = sum(sp); k = len(sp)
    nu_m = T.NU(m)
    if k == 1 or (k == 2 and sp[1] == 1):
        return 'J1', nu_m, nu_m, 'J1', nu_m
    if k == 3 and sp[2] == 1:
        a, c = sp[0], sp[1]
        r5 = T.R5(a, c)
        if a % 2 == 0:
            assert c % 2 == 0 and c >= 2
            v = nu_m + r5
            return 'J5ee', v, v, 'J5ee', v
        assert c % 2 == 1
        cc = 2 * rl.comb(a, (a + 1) // 2) * rl.comb(c, (c + 1) // 2)
        assert 2 * cc == Z(a + 1) * Z(c + 1) and a + 1 >= 302 and r5 >= cc
        o6 = nu_m + r5 - cc
        if c == 1:
            assert sp == (m - 2, 1, 1)
            return 'J5o1', nu_m + r5, nu_m + r5, 'J5os', o6
        assert c >= 3 and (a + 1) * (c + 1) >= 4 * (m - 3)
        return 'J5o3', nu_m + r5, nu_m + r5, 'J5os', o6
    if heavy(sp):
        return None
    if k == 2:
        a, c = sp
        assert a >= c >= 201 and (a + c) % 2 == 1
        v = nu_m + T.b(a) * T.b(c)
        return 'J2', v, v, 'J2', v
    if all(t % 2 == 1 for t in sp):
        x, y, z = sp
        assert x >= y >= z >= 3 and y + z >= 202 and x >= 201 and y >= 101 and 3 * z <= m and 2 * y <= m
        e = Esum(x, y, z, 1)
        e3 = Esum(x, y, z, 3)
        bbb = T.b(x) * T.b(y) * T.b(z)
        sform = 2 * T.NP(x + y) * M(z) + T.NP(x + z) * M(y) + (T.NP(x + y) << z)
        sb = T.Sbound(x, y, z)
        assert sb <= sform and e3 <= e
        # the number of (O6) in the form of the estimate is the row's form number (the text: "a part of |E|")
        return 'J3', nu_m + e + sform + bbb, nu_m + e + sb + bbb, 'J3', nu_m + e3 + sb + bbb
    xs = [t for t in sp if t % 2 == 1]; evs = sorted([t for t in sp if t % 2 == 0], reverse=True)
    assert len(xs) == 1 and len(evs) == 2
    x = xs[0]; y, z = evs
    assert x >= 3 and y >= z >= 2 and y + z >= 201 and x + z >= 201
    L = sp[0]; s = m - L
    assert 201 <= s and 3 * s <= 2 * m
    bbb = T.b(x) * T.b(y) * T.b(z)
    least = nu_m + min(T.R6(x, y, z), T.R6pp(x, y, z)) + bbb
    if 3 * z <= m:
        assert m - z >= 401 and (m - z) % 2 == 1
        v = nu_m + (T.NU(x + y) << z) + bbb
        assert least <= v
        return 'J4a', v, least, 'J4a', v
    assert y >= z and 3 * z > m and 3 * x < m and 2 * z <= m
    v = nu_m + T.NU(x + y) * M(z) + (T.NP(y + z) << x) + bbb
    assert least <= v
    return 'J4b', v, least, 'J4b', v


def splits(m, mode):
    yield (m,)
    for c in range(1, m // 2 + 1):
        yield (m - c, c)
    for z in range(1, m // 3 + 1):
        for y in range(z, (m - z) // 2 + 1):
            x = m - y - z
            if mode == 'mixed' and z > 1 and (x - y) % 2 == 0 and (y - z) % 2 == 0:
                continue
            yield (x, y, z)


def picks(m):
    """chosen rows of a large m: every kind of row, with the smaller classes on a list of boundary values."""
    yield (m,)
    yield (m - 1, 1)
    small = sorted(set(list(range(1, 60)) + list(range(90, 112)) + list(range(180, 230)) + [300, 301, 400, 401, 1000, 1001]
                       + [m // 40 + d for d in range(-3, 4)] + [m // 20 + d for d in range(-3, 4)]
                       + [m // 3 + d for d in range(-4, 2)] + [m // 4, m // 4 + 1, m // 6, m // 6 + 1, m // 10, m // 10 + 1]))
    small = [t for t in small if t >= 1]
    for c in small:
        if c <= m // 2:
            yield (m - c, c)
    seen = set()
    for z in small:
        ys = set(small)
        for d in range(0, 6):
            ys.update([z + d, 200 - z + d, 201 - z + d, 202 - z + d, (m - z) // 2 - d, m // 3 + d, m // 3 - d])
        for y in sorted(ys):
            if y < z:
                continue
            x = m - y - z
            if x < 1:
                continue
            sp = tuple(sorted((x, y, z), reverse=True))
            if sp in seen:
                continue
            seen.add(sp)
            yield sp


def main():
    mode = sys.argv[1]
    for m in [int(t) for t in sys.argv[2:]]:
        assert m >= 601
        Mm = M(m)
        cnt = {}; top = {}; topl = {}; nheavy = 0; nrows = 0; skipped = 0
        gen = picks(m) if mode == 'pick' else splits(m, mode)
        for sp in gen:
            nrows += 1
            if mode == 'pick' and len(sp) == 3 and sp[2] > 1 and (sp[0] - sp[1]) % 2 == 0 and (sp[1] - sp[2]) % 2 == 0 \
                    and m > 3000:
                skipped += 1          # the sums of three large classes of one parity are slow at a large m
                continue
            if m % 2 == 0:
                r = even_row(sp)
                if r is None:
                    assert heavy(sp) and min(sp) > 1 and len(sp) >= 2
                    nheavy += 1
                    continue
                items = [(r[0], r[1], r[2])]
                lim = {r[0]: Mm}                       # against 1/4 as well
                assert 4 * r[1] <= Mm, (sp, r[0])
            else:
                r = odd_row(sp)
                if r is None:
                    assert heavy(sp) and min(sp) > 1 and len(sp) >= 2
                    nheavy += 1
                    continue
                items = [(r[0], r[1], r[2]), (r[3] + ':O6', r[4], None)]
                assert 4 * r[1] <= 3 * Mm and 20 * r[4] <= 11 * Mm, (sp, r[0])
                assert r[4] <= r[1]
            for name, form, least in items:
                cname = name.split(':')[0]
                assert form * MIL <= C6[cname] * Mm, ('ABOVE THE CONSTANT', sp, name, form * MIL // Mm)
                cnt[name] = cnt.get(name, 0) + 1
                q = form * 10 ** 9 // Mm
                if q > top.get(name, (-1, None))[0]:
                    top[name] = (q, sp)
                if least is not None:
                    assert least <= form
                    ql = least * 10 ** 9 // Mm
                    if ql > topl.get(name, (-1, None))[0]:
                        topl[name] = (ql, sp)
        print('m = %d (%s): %d first splits formed, %d heavy without a class of one (left to (P2)), %d skipped, %d under one case each'
              % (m, mode, nrows, nheavy, skipped, nrows - nheavy - skipped))
        for name in sorted(cnt):
            cname = name.split(':')[0]
            fl = '%.6f at %s' % (topl[name][0] / 1e9, topl[name][1]) if name in topl else ''
            print('   %-8s rows %7d  constant %.6f  largest form %.6f at %-22s largest least %s' % (
                name, cnt[name], C6[cname] / 1e6, top[name][0] / 1e9, top[name][1], fl))
        sys.stdout.flush()


if __name__ == '__main__':
    main()
