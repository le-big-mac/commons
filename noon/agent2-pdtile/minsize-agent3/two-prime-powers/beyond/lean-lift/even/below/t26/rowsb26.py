# rowsb26.py : FUNCTION B.  Each row term by term from the single rules of R:
#   even m : (R0) for N', (R1), (R2), (R3), (R4) with (R4') and rule D, (R5), (R6) with (R6'')  (Statement 4, Statement 1)
#   odd m  : (O1) ... (O5), the rule for os (O6), Remark O7                                      (Statement 2)
# Written apart from rowsa26.py: other loops, other case logic, the terms kept one by one.
# Returns for each row a dict: rule (a name), E, II, III, N, number  (and for odd m: os, osrule).
from math import comb


def zero_sum(r):                       # Z(r): the signings of r elements of sum 0
    return 0 if r & 1 else comb(r, r >> 1)


def most(r):                           # M(r): the largest number of signings of r elements with one sum
    return max(comb(r, k) for k in range(r + 1))


def with_sum(r, s):                    # the signings of r elements with the sum s
    if (r + s) & 1 or abs(s) > r:
        return 0
    return comb(r, (r + s) >> 1)


def e_term(x, y, z, least):
    tot = 0
    for plus in range(x + 1):          # by the number of plus signs on X
        s = 2 * plus - x
        if abs(s) >= least:
            tot += comb(x, plus) * with_sum(y, s) * with_sum(z, s)
    return tot


def pairbound(env, r):                 # P(r)
    if r & 1:
        return env.NU(r)
    return env.NP(r)


def sprime(env, x, y, z, opt):
    pxy, pxz, pyz = pairbound(env, x + y), pairbound(env, x + z), pairbound(env, y + z)
    tX, tY, tZ = (pxy * pxz) >> 1, (pxy * pyz) >> 1, (pxz * pyz) >> 1
    uX = min(tX, pxy * most(z), pxz * most(y))
    uY = min(tY, pxy * most(z), pyz * most(x))
    uZ = min(tZ, pxz * most(y), pyz * most(x))
    r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
    best, name = r4, '(R4)'
    r4p = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
    if opt.R4p and r4p < best:
        best, name = r4p, "(R4')"
    d = uX + uY + uZ + min((pxy << z), (pxz << y), (pyz << x))
    if opt.D and d < best:
        best, name = d, 'D'
    return best, name, r4, r4p, d


def ii_mixed(env, x, y, z, opt):
    # X the class whose parity differs; (R6) with the two orders of (Y, Z); (R6'') = (b) + (c)
    first = env.NU(x + y) * min(env.NU(x + z) >> 1, most(z) + (env.NP(y + z) >> 1), 1 << z)
    second = env.NU(x + z) * min(env.NU(x + y) >> 1, most(y) + (env.NP(y + z) >> 1), 1 << y)
    r6 = first if first < second else second
    part_b = min(env.NU(x + y) * most(z), env.NU(x + z) * most(y))
    part_c = env.NP(y + z) << x
    if opt.D4:
        part_c = min(part_c, env.NU(x + y) << z, env.NU(x + z) << y)
    r6pp = part_b + part_c
    if opt.R6pp and r6pp < r6:
        return r6pp, "(R6'')", r6, r6pp
    return r6, '(R6)', r6, r6pp


def pp(env, a, c):
    Oa, Oc = env.O(a), env.O(c)
    oa, oc = env.os(a), env.os(c)
    if oa > Oa:
        oa = Oa
    if oc > Oc:
        oc = Oc
    prod = (Oa - oa) * (Oc - oc)
    return Oa * Oc - (prod + 1) // 2          # the whole expression rounded down = the half rounded up


def r5num(env, a, c):
    ha = env.NU(a + 1) // 2
    hc = env.NU(c + 1) // 2
    return 2 * ha * hc


def even_terms(env, m, split, opt):
    n_odd = sum(1 for r in split if r & 1)
    assert n_odd in (0, 2), split
    N = env.NP(m)                                             # (R0)
    E = II = III = 0
    if len(split) == 1:
        rule = '(R1)'
    elif len(split) == 2:
        a, c = split
        if c == 1:
            rule = '(R1)'
        elif n_odd == 0:
            rule = '(R1),(R2)'
            III = (zero_sum(a) + env.O(a)) * (zero_sum(c) + env.O(c)) - zero_sum(a) * zero_sum(c)
        else:
            rule = '(R1),(R3)'
            III = pp(env, a, c)
    else:
        x, y, z = split
        if n_odd == 0:
            E = e_term(x, y, z, 1)                            # even s other than 0
            II, nm, r4, r4p, d = sprime(env, x, y, z, opt)
            III = 1
            for r in split:
                III *= zero_sum(r) + env.O(r)
            III -= zero_sum(x) * zero_sum(y) * zero_sum(z)
            rule = nm + ',(R2)'
        elif z == 1:
            rule = '(R5)'
            if y == 1:
                II = r5num(env, x, 1)
            else:
                II = r5num(env, x, y)
        else:
            ev = [r for r in split if not r & 1]
            od = [r for r in split if r & 1]
            assert len(ev) == 1 and len(od) == 2 and od[1] >= 3
            II, nm, r6, r6pp = ii_mixed(env, ev[0], od[0], od[1], opt)
            III = zero_sum(ev[0]) * pp(env, od[0], od[1]) + env.O(ev[0]) * env.O(od[0]) * env.O(od[1])
            rule = nm
    return dict(rule=rule, E=E, II=II, III=III, N=N, number=E + II + III + N)


def odd_terms(env, m, split, opt):
    n_odd = sum(1 for r in split if r & 1)
    assert n_odd in (1, 3), split
    N = env.NU(m)
    E = II = III = 0
    E_os = II_os = None
    III_os = None
    if len(split) == 1 or (len(split) == 2 and split[1] == 1):
        rule = '(O1)'
    elif len(split) == 2:
        rule = '(O2)'
        a, c = split
        III = env.b(a) * env.b(c)
        ev, od = (a, c) if c & 1 else (c, a)
        if opt.O7 and ev in (2, 4):
            III_os = env.b(ev) * min(env.os(od), env.b(od))
            rule = '(O2); os: O7'
    else:
        x, y, z = split
        III = env.b(x) * env.b(y) * env.b(z)
        if n_odd == 3:
            Eall = e_term(x, y, z, 1)
            Ebig = e_term(x, y, z, 3)
            S, nm, r4, r4p, d = sprime(env, x, y, z, opt)
            if z == 1:                                        # (O5) beside (O3)
                five = r5num(env, x, y)
                if five < Eall + S:
                    rule, E, II = '(O5)', 0, five
                else:
                    rule, E, II = '(O3):' + nm, Eall, S
                assert III == 0
                cut = five - 2 * with_sum(x, 1) * with_sum(y, 1)
                E_os, II_os = 0, min(S, cut)
                assert Ebig == 0
            else:
                rule, E, II = '(O3):' + nm, Eall, S
                E_os, II_os = Ebig, S
        else:
            od = [r for r in split if r & 1][0]
            ev = [r for r in split if not r & 1]
            II, nm, r6, r6pp = ii_mixed(env, od, ev[0], ev[1], opt)
            rule = '(O4):' + nm
            if od == 1:                                       # (O5) beside (O4)
                five = r5num(env, ev[0], ev[1])
                if five < II:
                    rule, II = '(O5)', five
                assert III == 0
    number = N + E + II + III
    osnum = N + (E if E_os is None else E_os) + (II if II_os is None else II_os) + (III if III_os is None else III_os)
    return dict(rule=rule, E=E, II=II, III=III, N=N, number=number, os=osnum)
