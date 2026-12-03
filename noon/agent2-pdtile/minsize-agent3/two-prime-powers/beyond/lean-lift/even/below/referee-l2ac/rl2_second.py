# second look: every number that the revision added or changed, by the referee's own program (exact integers/fractions)
import sys, re, time, hashlib
from fractions import Fraction as Fr
from math import isqrt
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-l2ac')
import rl_rules2 as L
from rl_rules2 import M, Z

B = '/home/agent3/lean/lift-check/even/below'
CIRC = B + '/t200/numbers-200-circ.tsv'
REV = B + '/l2a/result.as-at-second-look.md'
t0 = time.time()
N, head, tab = L.table_numbers(path=CIRC)
NU_ = Fr(16281, 10 ** 6)
what = sys.argv[1:]


def d6(v, mode='near'):
    v = Fr(v)
    return L.dec6(v.numerator, v.denominator, mode)


def R(m, t):
    return Fr(M(m - t) << t, M(m))


def ub(r, c=Fr(85, 100), add=Fr(0)):
    return Fr(190110, 10 ** 6) + add + c / r


def rt(q, d=30):
    q = Fr(q)
    s = isqrt((q.numerator * 10 ** (2 * d)) // q.denominator) + 1
    return Fr(s, 10 ** d)


TWO_PI = Fr(636619773, 10 ** 9)

if 'h' in what:
    # hashes that the revised text names
    txt = open(REV, encoding='utf-8').read()
    named = sorted(set(re.findall(r'[0-9a-f]{64}', txt)))
    files = {'R final': B + '/r/result.final.md', 'T200 final': B + '/t200/result.final.md',
             'N final': B + '/n1/result.final.md', 'L1 final': B + '/l1/result.final.md',
             'T24 final': '/home/agent3/lean/lift-check/even/round24e/t24/result.final.md',
             'inputs200.out': B + '/t200/inputs200.out', 'numbers-200-circ.tsv': CIRC,
             'numbers-200-star.tsv': B + '/t200/numbers-200-star.tsv',
             'l2a as returned': B + '/l2a/result.as-returned.md'}
    have = {hashlib.sha256(open(p, 'rb').read()).hexdigest(): k for k, p in files.items()}
    print('(h) whole sha256 strings in the revised text:', len(named))
    for h in named:
        print('    ', h[:16] + '...', '=', have.get(h, 'NO FILE OF MY LIST'))
    short = sorted(set(re.findall(r'`([0-9a-f]{16})…`', txt)))
    print('    cut hashes (sixteen digits) in the text:', short, [k for h, k in have.items() if h[:16] in short])
    # T24's b(1..17) against inputs200.out and my list
    t24 = ' '.join(open(files['T24 final'], encoding='utf-8').read().split())
    mo = re.search(r'\*\*b\(r\)\*\* = ([0-9, ]+) for r = 1, …, 23', t24)
    bl = [int(x) for x in mo.group(1).split(',')]
    assert len(bl) == 23
    inp = open(files['inputs200.out'], encoding='utf-8').read().split('\n')[0]
    import ast
    gb = ast.literal_eval(inp[len('T24 Given b '):])
    ok = all(bl[r - 1] == gb[r] == L.T24_B[r] for r in range(1, 18))
    assert ok
    print('    b(1..17) of T24 final (paragraph "Given"), of inputs200.out and of my list: equal:', ok, bl[:17])
    seventeen = '0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394'
    flat = ' '.join(txt.split())
    print('    the seventeen numbers as a string in the revised text: places', flat.count(seventeen))
    for nm in ('T200 final', 'R final', 'N final', 'L1 final'):
        f = ' '.join(open(files[nm], encoding='utf-8').read().split())
        print('    "22, 28, 78" in', nm, ':', f.count('22, 28, 78'), ' "4046, 4654":', f.count('4046, 4654'))

if 'a' in what:
    # 1. the largest heavy row with one large even class and two odd classes, every even size 1100..1300
    best = None
    for m in range(1100, 1302, 2):
        Mm = M(m)
        for z in range(3, 101, 2):
            for y in range(z, 201 - z, 2):
                sp = (m - y - z, y, z)
                num = L.row_even(N, m, sp)[1]
                if best is None or num * best[1] > best[0] * Mm:
                    best = (num, Mm, m, sp)
    v = Fr(best[0], best[1])
    print('(1) even sizes 1100..1300 (101 sizes, 2450 families): largest', d6(v), 'down', d6(v, 'down'), 'up', d6(v, 'up'),
          'at', best[3], 'of', best[2], '; room rounded down', d6(Fr(1, 4) - v, 'down'))
    assert best[2] == 1182 and best[3] == (1156, 17, 9) and d6(v) == '0.237066' and d6(Fr(1, 4) - v, 'down') == '0.012934'
    # the same kind of row at every even size from 602 to 1098 and 1302 to 4000 (only the six families that lead)
    best2 = None
    for m in list(range(602, 1100, 2)) + list(range(1302, 4002, 2)):
        Mm = M(m)
        for fam in ((11, 11), (13, 13), (15, 11), (17, 9), (13, 11), (15, 13), (19, 9), (17, 11), (15, 9)):
            y, z = fam
            num = L.row_even(N, m, (m - y - z, y, z))[1]
            if best2 is None or num * best2[1] > best2[0] * Mm:
                best2 = (num, Mm, m, (m - y - z, y, z))
    print('    nine families at every even size 602..1098 and 1302..4000: largest', d6(Fr(best2[0], best2[1])), 'at',
          best2[3], 'of', best2[2])
    assert best2[0] * best[1] < best[0] * best2[1]

if 'b' in what:
    # 2. the thresholds of nu
    def within(m, sp, nu, Ubar=(1, 4)):
        N2, _, _ = L.table_numbers(path=CIRC, nu=nu, Ubar=Ubar)
        num = L.row_even(N2, m, sp)[1]
        return Ubar[1] * num <= Ubar[0] * M(m)
    r82, r90 = (1156, 17, 9), (1164, 17, 9)
    c = [within(1182, r82, (29215, 10 ** 6)), not within(1182, r82, (29216, 10 ** 6)),
         within(1190, r90, (29226, 10 ** 6)), not within(1190, r90, (29227, 10 ** 6)),
         within(1182, r82, (32445, 10 ** 6), (253314, 10 ** 6)), not within(1182, r82, (32450, 10 ** 6), (253314, 10 ** 6))]
    print('(2) six thresholds of nu (within at .029215, above at .029216; .029226/.029227; U=.253314: .032445/.032450):', c)
    assert all(c)
    # between 0.032445 and 0.032450 (the text's step of five)
    k = 32445
    while within(1182, r82, (k, 10 ** 6), (253314, 10 ** 6)):
        k += 1
    print('    U = 0.253314, row of 1182: within up to', k - 1, '/ 10^6, above from', k, '/ 10^6')
    # one for one in nu: the row at nu0 + d equals the row at nu0 + floor terms
    N0, _, _ = L.table_numbers(path=CIRC)
    N1, _, _ = L.table_numbers(path=CIRC, nu=(29215, 10 ** 6))
    a0, a1 = L.row_even(N0, 1182, r82)[1], L.row_even(N1, 1182, r82)[1]
    print('    row of 1182: number at 0.029215 minus number at 0.016281, minus NP(m) difference:',
          (a1 - a0) - (N1.P(1182) - N0.P(1182)))
    assert (a1 - a0) == (N1.P(1182) - N0.P(1182))

    # 3. the growths: closes at the value printed, fails just above
    m, y, z = 602, 11, 11
    NPyz = N.NP[y + z]
    kz = min(Fr(1), Fr(2 * M(z) + NPyz, 2 ** (z + 1)))
    Rz, Ryz = R(m, z), R(m, y + z)
    pp = Fr(L.PP(N, y, z), 2 ** (y + z))
    bb = Fr(N.b[y] * N.b[z], 2 ** (y + z))

    def F11(nu=NU_, c=Fr(85, 100), Ubar=Fr(1, 4), add=Fr(0)):
        return nu + ub(m - z, c, add) * kz * Rz + (pp + Ubar * bb) * Ryz
    q = Fr(1, 4)
    g = {}
    g['(11,11) at 602: growth 6.15 (c = 7.00) closes, 6.16 (7.01) fails'] = (F11(c=Fr(700, 100)) <= q, F11(c=Fr(701, 100)) > q)
    g['constant term + 0.010422 closes, + 0.010423 fails'] = (F11(add=Fr(10422, 10 ** 6)) <= q, F11(add=Fr(10423, 10 ** 6)) > q)
    g['nu 0.026791 closes, 0.026792 fails'] = (F11(nu=Fr(26791, 10 ** 6)) <= q, F11(nu=Fr(26792, 10 ** 6)) > q)
    g['U 0.239179 closes, 0.239178 fails'] = (F11(Ubar=Fr(239179, 10 ** 6)) <= Fr(239179, 10 ** 6),
                                              F11(Ubar=Fr(239178, 10 ** 6)) > Fr(239178, 10 ** 6))
    lim = lambda nu, Ub: nu + Fr(190110, 10 ** 6) * kz + pp + Ub * bb <= Ub
    g['limit of (11,11), U = 1/4: 0.030392 closes, 0.030393 fails'] = (lim(Fr(30392, 10 ** 6), q), not lim(Fr(30393, 10 ** 6), q))
    U2 = Fr(253314, 10 ** 6)
    g['limit of (11,11), U = 0.253314: 0.033613 closes, 0.033614 fails'] = (lim(Fr(33613, 10 ** 6), U2), not lim(Fr(33614, 10 ** 6), U2))
    mx = max(Fr(602, 201 * 400), Fr(9 * 602, 2 * 601 ** 2))

    def J4a(c=Fr(85, 100), add=Fr(0)):
        return ub(601, c, add) + ub(401, c, add) * rt(Fr(3 * 602, 2 * 601)) + Fr(5, 4) * rt(TWO_PI * mx)

    def H6a1(nu=NU_, c=Fr(85, 100), add=Fr(0)):
        return nu + ub(573, c, add) * rt(Fr(20, 19)) + Fr(78, 100) * rt(Fr(20, 19)) * TWO_PI * rt(Fr(600, 401 * 792))

    def H6a2(nu=NU_, c=Fr(85, 100), add=Fr(0)):
        return (nu + ub(3941, c, add) * rt(Fr(40, 39))
                + Fr(683125, 10 ** 6) * Fr(52, 103) * rt(TWO_PI / 102) * rt(Fr(40, 39)))

    def H6b2(nu=NU_):
        return nu * (1 + rt(20)) + (ub(201) + Fr(78, 100)) * rt(TWO_PI * Fr(603, 101 * 501))
    h = Fr(11, 20)
    g['J4a: growth 7.72 closes, 7.73 fails'] = (J4a(c=Fr(857, 100)) <= h, J4a(c=Fr(858, 100)) > h)
    g['H6a1: growth 8.37 closes, 8.38 fails'] = (H6a1(c=Fr(922, 100)) <= q, H6a1(c=Fr(923, 100)) > q)
    g['(U5): c = 10.02 closes, 10.03 fails'] = (ub(201, Fr(1002, 100)) <= Fr(6, 25), ub(201, Fr(1003, 100)) > Fr(6, 25))
    g['H6a2: nu 0.029656 within, 0.029657 above'] = (H6a2(nu=Fr(29656, 10 ** 6)) <= q, H6a2(nu=Fr(29657, 10 ** 6)) > q)
    g['H6b2: nu 0.030177 within, 0.030178 above'] = (H6b2(nu=Fr(30177, 10 ** 6)) <= q, H6b2(nu=Fr(30178, 10 ** 6)) > q)
    g['H6a1: nu 0.031285 within, 0.031286 above'] = (H6a1(nu=Fr(31285, 10 ** 6)) <= q, H6a1(nu=Fr(31286, 10 ** 6)) > q)
    g['H6a2: constant term + 0.013207 within, + 0.013208 above'] = (H6a2(add=Fr(13207, 10 ** 6)) <= q, H6a2(add=Fr(13208, 10 ** 6)) > q)
    print('(3) the growths and thresholds of part 7: (closes at the value printed, fails just above)')
    for k_, v_ in g.items():
        print('    %-62s %s' % (k_, v_))
    print('    H6a1 and J4a at c = 7, rounded down / up:', d6(H6a1(c=Fr(7)), 'down'), d6(H6a1(c=Fr(7)), 'up'),
          d6(J4a(c=Fr(7)), 'down'), d6(J4a(c=Fr(7)), 'up'), ' (11,11) at c = 7, down / near:', d6(F11(c=Fr(7)), 'down'), d6(F11(c=Fr(7))))

if 'c' in what:
    # 4. the pairs of odd classes: the factor of the plan's I9
    W, V, U = Fr(3, 4), Fr(11, 20), Fr(1, 4)

    def sh(r):
        if r <= 200:
            return Fr(N.b[r], M(r)), Fr(N.os[r], M(r))
        return W, V
    tot = 0
    tab_n = 0
    above = []
    bigtab = None
    big101 = None
    for z in list(range(3, 200, 2)) + [201]:
        for y in list(range(z, 200, 2)) + [201]:
            if y < z or y + z < 202:
                continue
            by, sy = sh(y)
            bz, sz = sh(z)
            k = by * bz - (by - sy) * (bz - sz) / 2 + U * by * bz
            tot += 1
            if k > Fr(69, 100):
                above.append((d6(k), y, z))
            if y <= 199:
                tab_n += 1
                if bigtab is None or k > bigtab[0]:
                    bigtab = (k, y, z)
            if z >= 101 and (big101 is None or k > big101[0]):
                big101 = (k, y, z)
    print('(4) pairs of odd classes y >= z >= 3, y + z >= 202 (201 for every y above 200):', tot, '; of two table sizes:', tab_n)
    print('    above 0.69:', sorted(above, reverse=True))
    print('    largest of two table sizes:', d6(bigtab[0]), bigtab[1:], ' largest with both at least 101:', d6(big101[0]), big101[1:])
    assert tot == 2600 and tab_n == 2500 and len(above) == 4

    # 5. the row (m - 202, 190, 12) and the form that J4a bounds
    def rowform(m):
        sp = (m - 202, 190, 12)
        k_, num, o6 = L.row_odd(N, m, sp)
        x, y, z = m - 202, 190, 12
        form = N.NU(m) + (N.NU(x + y) << z) + N.B(x) * N.B(y) * N.B(z)
        return num, form
    print('(5) the row (m - 202, 190, 12): exact row and the form NU(m) + NU(x+y) 2^z + b(x) b(y) b(z), in units of M(m)')
    prev = None
    sizes = [601, 603, 701, 801, 1001, 1501, 2001, 3001, 5001, 10001, 20001, 30001, 50001, 70001, 80001, 90001, 100001,
             120001, 150001, 200001, 300001]
    for m in sizes:
        num, form = rowform(m)
        r_, f_ = Fr(num, M(m)), Fr(form, M(m))
        note = ''
        if prev is not None:
            note = ' row %s, form %s' % ('rises' if r_ > prev[0] else 'falls', 'falls' if f_ < prev[1] else 'RISES')
        print('    m = %7d  row %s  form %s  row <= form: %s  row = form: %s %s' % (m, d6(r_), d6(f_), num <= form, num == form, note))
        prev = (r_, f_)
        sys.stdout.flush()
    # every odd size from 601 to 4001: the form falls at each step of two, the row rises
    pf = None
    nfall = nrise = 0
    bad = []
    for m in range(601, 4003, 2):
        num, form = rowform(m)
        r_, f_ = Fr(num, M(m)), Fr(form, M(m))
        if pf is not None:
            if not f_ < pf[1]:
                bad.append(('form', m))
            if not r_ > pf[0]:
                bad.append(('row', m))
        pf = (r_, f_)
    print('    every odd size 601..4001: steps where the form does not fall or the row does not rise:', bad)
    lim = 2 * Fr(190110, 10 ** 6) + Fr(3, 4) * Fr(N.b[190] * N.b[12], 2 ** 202)
    print('    limit of the form 2*0.190110 + (3/4) b(190) b(12)/2^202: down', d6(lim, 'down'), 'near', d6(lim), 'up', d6(lim, 'up'))

    # 6. the row (m - 2, 2) without Remark O7
    for m in (201, 203, 601):
        k_, num, o6 = L.row_odd(N, m, (m - 2, 2))
        print('(6) row (m-2, 2) of', m, ': number', d6(Fr(num, M(m))), 'down', d6(Fr(num, M(m)), 'down'), ' above 11/20:',
              20 * num > 11 * M(m), '; with Remark O7', d6(Fr(o6, M(m))))
    # 0.579302
    best = None
    for m in range(201, 601, 2):
        for sp in L.splits(m):
            if sp == (m - 2, 1, 1):
                continue
            k_, num, o6 = L.row_odd(N, m, sp)
            if best is None or num * best[1] > best[0] * M(m):
                best = (num, M(m), m, sp)
    print('(7) odd sizes 201..599, every row other than (m-2,1,1): largest', d6(Fr(best[0], best[1])), 'at', best[3], 'of', best[2])

if 'd' in what:
    # 8. new test 7: which numbers of sizes above 200 the rows of 201 to 208 take
    class Log(L.Numbers):
        def __init__(self, base):
            L.Numbers.__init__(self)
            self.NP, self.NUo, self.b, self.os = base.NP, base.NUo, base.b, base.os
            self.log = {}

        def note(self, kind, r):
            if r > 200:
                self.log.setdefault(kind, set()).add(r)

        def P(self, r):
            self.note('NP', r)
            return L.Numbers.P(self, r)

        def NU(self, r):
            if r % 2:
                self.note('NU', r)
                return L.Numbers.NU(self, r)
            return Z(r) + self.P(r)

        def B(self, r):
            self.note('b', r)
            return L.Numbers.B(self, r)

        def OS(self, r):
            self.note('os', r)
            return L.Numbers.OS(self, r)
    print('(8) the numbers of sizes above 200 that the rows of 201 to 208 take (NU of an even size counted as its NP)')
    for m in range(201, 209):
        NL = Log(N)
        n = 0
        for sp in L.splits(m):
            n += 1
            if m % 2 == 0:
                L.row_even(NL, m, sp)
            else:
                L.row_odd(NL, m, sp)
        lg = {k: sorted(v) for k, v in sorted(NL.log.items())}
        own = {k: [r for r in v if r >= m] for k, v in lg.items()}
        okown = all((k in ('NP', 'NU') and r == m) for k, v in own.items() for r in v)
        print('    m = %d (%d rows): %s ; nothing above its own size, of its own size only NP(m) or NU(m): %s' % (m, n, lg, okown))
        assert okown
        # note: OS(r) calls B(r) inside (the clause (os)); so b is logged wherever os is
print('seconds', round(time.time() - t0, 1))
