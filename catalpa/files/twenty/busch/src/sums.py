#!/usr/bin/env python3
"""Busch's sums made again from his own Table V (his book of 1838): for each star typed, the sums (n), (a), (b), (an), (bn), (ab), (aa),
(bb), (nn) and the count by his four periods, from the lines of Table V, set beside the sums he prints on his pp. 11-12 and the equations
he prints on his pp. 13-15; his equations for the star alone solved from the sums, with the observation's term as printed and turned; the
same constant from a plain fit of his lines; his columns against today's reckoning (sense and size); and beta Draconis's readings against
Rigaud's print of Bradley's reduction.   (Mended after the checker's design read, report 100: see the sheet's amendment 4.)

   r = reduced - P''          (the last column of Table V less the seconds of the heading "Assuming P = ... +- P''")
   a = lunar nutation -/+ 2 x solar nutation   (his print has both signs; both are tried, the one that comes out for gamma Draconis is used)
   b = aberration                              (signs as Table V prints them)
   his equation for one observation:  0 = n + x + (y of its period) + a i' + b k,     K = 20.255 (1 + k)
   a printed sum "comes out" if mine is within 1 part in 100 of it, or within 3 units where the printed sum is under 300; "in all" it may
   come out against his printed line of sums or against the sum of his period lines (they differ in places), and Table V may be taken as
   printed or MENDED (a line whose last column is not seconds +- sum takes that for its reduced figure).

   The RULE of a star is read from its lines: +1 if reduced = seconds + sum (the reading grows with the polar distance), -1 if
   reduced = seconds - sum (the reading grows northward). Table V's corrections are northward displacements (his p. 9; tried here against
   today's reckoning), so a reduced reading is  R0 - rule x (k x aberration + i' x a)  and his equation asks  n = rule x r  with a, b as printed.

   THE SIGN is judged apart from the size, by the constant of the aberration's equation after x is taken out (the form of his pp. 13-15):
        c_b = (bn) - (b)(n)/m          (and c_a = (an) - (a)(n)/m beside it),
   which does not care for the heading's seconds. His (from his printed sums) over mine (from Table V with n = r) is near +1 or near -1.
   The three patterns:   RIGHT           n = rule x r, a and b as printed
                         THE SLIP        n = r for a reading that grows northward, a and b as printed
                         RIGHT THE OTHER WAY   n = r with a and b turned for that star ((a) and (b) of his sums opposite to Table V's columns)

   Table V's dates are NEW STYLE (its first line of beta Draconis, 31 August 1727, is Bradley's 20 August).

usage: sums.py check        made-up tables only: no figure of his is read
       sums.py real         refuses unless the seal holds; writes out/run.out"""
import os, sys, math, random, hashlib, collections
H = os.path.expanduser('~/busch/')
sys.path.insert(0, os.path.expanduser('~/maskelyne/src'))
import stars
stars.LON = 0.03; AS = stars.AS
K0 = 20.255
PERIODS_TEXT = ((1727, 1731), (1732, 1735), (1736, 1740), (1741, 1747))      # as his p. 10 names them
PERIODS = ((1727, 1730), (1731, 1734), (1735, 1739), (1740, 1747))           # as his counts come out from Table V (amendment 2)
NAMES = {'BD': ('beta', 'Dra'), 'IH': ('iota', 'Her'), 'XD': ('xi', 'Dra'), 'GD': ('gamma', 'Dra'), 'BC': ('beta', 'Cas')}
SUMNAME = {'BD': 'betadracon', 'IH': 'iotahercul', 'XD': 'xidracon', 'GD': 'gammadracon', 'BC': 'betacassiop'}
Q = ['n', 'a', 'b', 'an', 'bn', 'ab', 'aa', 'bb', 'nn', 'm']
PN = {1: 'I', 2: 'II', 3: 'III', 4: 'IV', 'Sums': 'all'}
BAND = (0.8, 1.25)                                                            # his constant over mine: "near +1" (and its mirror, "near -1")


def period(y, P=None):
    for i, (y0, y1) in enumerate(P or PERIODS, 1):
        if y0 <= y <= y1: return i
    raise ValueError(y)


def my_sums(rows, psec, sa=-1.0, mend=False, rule=0):
    """his ten sums by period and in all, from lines of Table V, with n = r = reduced - psec and a = lunar + sa x 2 x solar.
    mend: a line whose last column is not seconds +- sum takes seconds + rule x sum for its reduced figure."""
    S = collections.defaultdict(lambda: dict.fromkeys(Q, 0.0))
    for w in rows:
        red = w['reduced']
        if mend and w['rule'] == 0: red = w['seconds'] + rule * w['sum']
        n = red - psec; a = w['lunar'] + sa * 2.0 * w['solar']; b = w['aberration']
        for key in (period(w['year']), 'Sums'):
            s = S[key]
            s['n'] += n; s['a'] += a; s['b'] += b; s['an'] += a * n; s['bn'] += b * n; s['ab'] += a * b; s['aa'] += a * a; s['bb'] += b * b; s['nn'] += n * n; s['m'] += 1
    return dict(S)


def comes_out(mine, his):
    return abs(mine - his) <= (3.0 if abs(his) < 300.0 else 0.01 * abs(his))


def gauss(A, y):
    """solve A z = y (lists), by elimination with pivoting"""
    n = len(y); M = [list(A[i]) + [y[i]] for i in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda i: abs(M[i][c])); M[c], M[p] = M[p], M[c]
        for i in range(n):
            if i != c:
                f = M[i][c] / M[c][c]
                for j in range(c, n + 1): M[i][j] -= f * M[c][j]
    return [M[i][n] / M[i][i] for i in range(n)]


def solve_star(S, sn=1.0):
    """his equations for one star alone (his p. 10), from sums by period S[1..4] and S['Sums']; sn = -1 turns the observation's term.
    Unknowns: x, a step for each later period that has lines, i' and k. Returns (k, i', K)."""
    per = [i for i in (2, 3, 4) if i in S and S[i]['m'] > 0]; T = S['Sums']; nu = 1 + len(per) + 2
    A = [[0.0] * nu for _ in range(nu)]; y = [0.0] * nu
    ie, ik = nu - 2, nu - 1
    A[0][0] = T['m']; A[0][ie] = T['a']; A[0][ik] = T['b']; y[0] = -sn * T['n']
    for j, i in enumerate(per, 1):
        A[0][j] = S[i]['m']
        A[j][0] = S[i]['m']; A[j][j] = S[i]['m']; A[j][ie] = S[i]['a']; A[j][ik] = S[i]['b']; y[j] = -sn * S[i]['n']
        A[ie][j] = S[i]['a']; A[ik][j] = S[i]['b']
    A[ie][0] = T['a']; A[ie][ie] = T['aa']; A[ie][ik] = T['ab']; y[ie] = -sn * T['an']
    A[ik][0] = T['b']; A[ik][ie] = T['ab']; A[ik][ik] = T['bb']; y[ik] = -sn * T['bn']
    z = gauss(A, y)
    return z[ik], z[ie], K0 * (1.0 + z[ik])


def p14(S):
    """the equations of his pp. 13-15 from sums: x taken out by the first equation. Returns a list of rows
    [constant, y, y', y'', i', k] for the later periods that have lines, then the equation of i', then that of k."""
    T = S['Sums']; m = T['m']; per = [i for i in (2, 3, 4) if i in S and S[i]['m'] > 0]; out = []
    for i in per:
        out.append([S[i]['n'] - S[i]['m'] * T['n'] / m] + [((S[i]['m'] if j == i else 0.0) - S[i]['m'] * S[j]['m'] / m) if j in per else None for j in (2, 3, 4)]
                   + [S[i]['a'] - S[i]['m'] * T['a'] / m, S[i]['b'] - S[i]['m'] * T['b'] / m])
    out.append([T['an'] - T['a'] * T['n'] / m] + [(S[j]['a'] - S[j]['m'] * T['a'] / m) if j in per else None for j in (2, 3, 4)] + [T['aa'] - T['a'] ** 2 / m, T['ab'] - T['a'] * T['b'] / m])
    out.append([T['bn'] - T['b'] * T['n'] / m] + [(S[j]['b'] - S[j]['m'] * T['b'] / m) if j in per else None for j in (2, 3, 4)] + [T['ab'] - T['a'] * T['b'] / m, T['bb'] - T['b'] ** 2 / m])
    return out


def fit_lines(rows, rule, sa=-1.0):
    """a plain fit of the reduced readings on a constant for each period, a and b: reduced = c(period) - rule x (i' a + k b).
    Returns (k, i', K, its plain range, leftovers' scatter)."""
    per = sorted({period(w['year']) for w in rows}); nu = len(per) + 2
    X = [[1.0 if period(w['year']) == p else 0.0 for p in per] + [w['lunar'] + sa * 2.0 * w['solar'], w['aberration']] for w in rows]
    Y = [w['reduced'] for w in rows]
    A = [[sum(x[i] * x[j] for x in X) for j in range(nu)] for i in range(nu)]; yv = [sum(x[i] * yy for x, yy in zip(X, Y)) for i in range(nu)]
    z = gauss(A, yv)
    res = [yy - sum(x[i] * z[i] for i in range(nu)) for x, yy in zip(X, Y)]; s2 = sum(r * r for r in res) / max(1, len(Y) - nu)
    e = [0.0] * nu; e[-1] = 1.0; inv_last = gauss(A, e)[-1]
    k = -rule * z[-1]; ee = -rule * z[-2]
    return k, ee, K0 * (1.0 + k), K0 * math.sqrt(s2 * inv_last), math.sqrt(s2)


def instants(st, y, m, d):
    """Julian dates for a printed NEW-STYLE date: the star's passage in the civil day, its passage in the day from noon, noon of the date"""
    return (stars.transit_jd(st, y, m, d, 'civil'), stars.transit_jd(st, y, m, d, 'astronomical'), stars.jd_of(y, m, d) + 0.5 - stars.LON / 360.0)


def modern(st, jd):
    """today's reckoning at a Julian date: (aberration in declination northward, nutation in declination northward, mean declination), seconds"""
    p = stars.apparent(st, jd, parts=True)
    return p['aber'] / AS, p['nut'] / AS, p['mean_dec'] / AS


def slope0(x, y):
    """y = s x through the origin: (s, largest departure)"""
    s = sum(a * b for a, b in zip(x, y)) / sum(a * a for a in x)
    return s, max(abs(b - s * a) for a, b in zip(x, y))


def slope1(x, y):
    """y = c + s x: s"""
    n = len(x); mx = sum(x) / n; my = sum(y) / n
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)


class Out:
    def __init__(self, path): self.f = open(path, 'w') if path else None
    def __call__(self, s=''):
        print(s)
        if self.f: self.f.write(s + '\n')


def near(ratio):
    return +1 if BAND[0] <= ratio <= BAND[1] else (-1 if -BAND[1] <= ratio <= -BAND[0] else 0)


def report(out, table, P, rules, his, rig=None, eqs=None, cat=None, order=None):
    """the whole reckoning; returns the lines' words and what was found star by star"""
    cat = cat or stars.load_bsc(); word = {}; info = {}; mod = {}; wit = {}
    order = order or [T for T in ('GD', 'BD', 'BC', 'IH', 'XD') if T in table] + [T for T in table if T not in ('GD', 'BD', 'BC', 'IH', 'XD')]
    sa_used = None
    for T in order:
        rows = table[T]; psec = P[T][3]; rule = rules[T]; h = his.get(T)
        out('== %s: %d lines; heading P = %d %d\' %s %d"; rule of the last column %+d (%s); lines whose last column is neither: %d' % (T, len(rows), P[T][0], P[T][1], P[T][2], psec, rule,
            'the reading grows northward' if rule < 0 else 'the reading grows with the polar distance', sum(1 for w in rows if w['rule'] == 0)))
        # --- today's reckoning beside his columns (the sense of his corrections)
        f = stars.find(cat, *NAMES[T]) if T in NAMES else []
        if len(f) > 1: f = sorted(f, key=lambda s: s['v'])[:1]
        if f:
            st = f[0]; sl = []
            for k, nm in enumerate(('passage in the civil day', 'passage in the day from noon', 'noon of the date')):
                mo = [modern(st, instants(st, w['year'], w['month'], w['day'])[k]) for w in rows]
                s_ab, worst = slope0([x[0] for x in mo], [w['aberration'] for w in rows]); sl.append(s_ab)
                out('   his aberration column on today\'s northward aberration, %-28s: his = %+.4f x today\'s (20.255/20.4955 = %.4f); largest departure %.2f' % (nm, s_ab, K0 / stars.KAPPA, worst))
            mo = [modern(st, instants(st, w['year'], w['month'], w['day'])[1]) for w in rows]
            s_nu, _ = slope0([x[1] for x in mo], [w['lunar'] + w['solar'] for w in rows])
            t = [stars.jd_of(w['year'], w['month'], w['day']) / 365.25 for w in rows]; long_ = max(t) - min(t) > 0.5
            s_pr = slope1(t, [w['precession'] for w in rows]) if long_ else float('nan'); s_de = slope1(t, [x[2] for x in mo]) if long_ else float('nan')
            out('   witnesses of the sense that need no aberration: his lunar + solar nutation = %+.3f x today\'s northward nutation; his precession column moves %+.2f a year, the star\'s mean declination by today\'s reckoning %+.2f a year' % (s_nu, s_pr, s_de))
            mod[T] = sl; wit[T] = (s_nu, s_pr, s_de)
        if h is None:
            out('   his table of sums has no line for this star as typed'); out(); continue
        # --- the counts
        ptext = collections.Counter(period(w['year'], PERIODS_TEXT) for w in rows); ptab = collections.Counter(period(w['year']) for w in rows)
        okc_text = all(ptext.get(i, 0) == h.get(i, {}).get('m', 0) for i in (1, 2, 3, 4))
        whole = [i for i in (1, 2, 3, 4) if i in h and ptab.get(i, 0) == h[i]['m']]
        okc = all(ptab.get(i, 0) == h.get(i, {}).get('m', 0) for i in (1, 2, 3, 4))
        out('   count by period, his / mine by the years his text names: ' + '; '.join('%s %d / %d' % (PN[i], h.get(i, {}).get('m', 0), ptext.get(i, 0)) for i in (1, 2, 3, 4)) + ('   COMES OUT' if okc_text else '   DOES NOT COME OUT'))
        out('   count by period, his / mine by the periods of the table:   ' + '; '.join('%s %d / %d' % (PN[i], h.get(i, {}).get('m', 0), ptab.get(i, 0)) for i in (1, 2, 3, 4)) + ('   COMES OUT' if okc else '   whole periods: ' + (', '.join(PN[i] for i in whole) or 'none')))
        if not whole:
            out('   no period is whole: nothing can be compared'); out(); continue
        rows = [w for w in rows if period(w['year']) in whole]
        # his sums over the whole periods: the two totals
        hl = {i: h[i] for i in whole}; hl['Sums'] = {q: sum(h[i][q] for i in whole) for q in Q}            # total = the sum of his period lines
        hp = dict(hl)
        if 'Sums' in h and len(whole) == len([i for i in (1, 2, 3, 4) if i in h]): hp['Sums'] = h['Sums']     # total = his printed line of sums
        odd = ['(%s) %.2f printed, %.2f by his lines' % (q, hp['Sums'][q], hl['Sums'][q]) for q in Q if abs(hp['Sums'][q] - hl['Sums'][q]) > 0.0151 + 0.005 * len(whole)]
        if odd: out('   his line of sums is not the sum of his lines above it: ' + '; '.join(odd))
        # --- the multiplier of i': both signs of the Sun's part, Table V as printed and mended
        var = {(sa, mend): my_sums(rows, psec, sa, mend, rule) for sa in (-1.0, 1.0) for mend in (False, True)}
        def co(q, sa):          # does the sum q come out in all, some way: (word, which)
            for mend in (False, True):
                for tot, tn in ((hp, 'his line of sums'), (hl, 'the sum of his period lines')):
                    if comes_out(var[(sa, mend)]['Sums'][q], tot['Sums'][q]): return 'yes', ('Table V as printed' if not mend else 'Table V mended') + ', ' + tn
            for mend in (False, True):
                for tot, tn in ((hp, 'his line of sums'), (hl, 'the sum of his period lines')):
                    if q in ('n', 'a', 'b', 'an', 'bn', 'ab') and comes_out(-var[(sa, mend)]['Sums'][q], tot['Sums'][q]): return 'TURNED', ('Table V as printed' if not mend else 'Table V mended') + ', ' + tn
            return 'no', ''
        for sa in (-1.0, 1.0):
            out('   with a = lunar %s twice solar, in all (his line of sums / the sum of his period lines / mine as printed / mine mended):' % ('-' if sa < 0 else '+'))
            for q in ('a', 'ab', 'aa'):
                out('      (%s) %+.2f / %+.2f / %+.2f / %+.2f   %s' % (q, hp['Sums'][q], hl['Sums'][q], var[(sa, False)]['Sums'][q], var[(sa, True)]['Sums'][q], co(q, sa)[0]))
        fits = {sa: all(co(q, sa)[0] in ('yes', 'TURNED') for q in ('a', 'ab', 'aa')) for sa in (-1.0, 1.0)}
        if sa_used is None:
            sa_used = -1.0 if fits[-1.0] or not fits[1.0] else 1.0
            out('   THE MULTIPLIER OF i\' used from here on: a = lunar %s twice solar (%s)' % ('-' if sa_used < 0 else '+', 'it comes out for this star' if fits[sa_used] and not fits[-sa_used] else ('both come out' if fits[sa_used] else 'neither comes out for this star: the minus, which his numbers ask')))
        sa = sa_used; mine = var[(sa, False)]; minem = var[(sa, True)]
        res = {q: co(q, sa)[0] for q in Q[:9]}
        for key in whole + ['Sums']:
            out('   %-4s his / mine (Table V as printed, n = r): ' % PN[key] + '; '.join('(%s) %+.2f / %+.2f' % (q, (hp if key == 'Sums' else hl)[key][q], mine[key][q]) for q in Q[:9]))
        out('   in all, some way (Table V as printed or mended; his line of sums or the sum of his period lines): ' + '; '.join('(%s) %s' % (q, res[q]) for q in Q[:9]))
        coef = all(res[q] == 'yes' for q in ('a', 'b', 'ab', 'aa', 'bb')); coef_turned = res['a'] == 'TURNED' and res['b'] == 'TURNED'
        # --- the sign, by the constants of the equations of i' and k after x is taken out
        cm = p14(mine); cmm = p14(minem); best = None
        for tot, tn in ((hp, 'his line of sums'), (hl, 'the sum of his period lines')):
            ch = p14(tot)
            ra, rb = ch[-2][0] / cm[-2][0], ch[-1][0] / cm[-1][0]; rbm = ch[-1][0] / cmm[-1][0]
            out('   the constants after x is taken out, from his sums (%s): c_a %+.2f, c_b %+.2f; from Table V with n = r: c_a %+.2f, c_b %+.2f (mended %+.2f); his over mine: c_a %+.3f, c_b %+.3f (mended %+.3f)' % (tn, ch[-2][0], ch[-1][0], cm[-2][0], cm[-1][0], cmm[-1][0], ra, rb, rbm))
            s = near(rb) or near(rbm)
            if best is None or (best == 0 and s != 0): best = s
        if eqs and T in eqs:
            e = eqs[T]; ce = p14(hp)
            out('   his printed equations (pp. 13-15) for this star, constant | i\' | k of the last two: %s' % '; '.join('%+.2f | %+.2f | %+.2f' % (r[0], r[4], r[5]) for r in e[-2:]))
            out('   the same from his sums with his line of sums: %s;  with the sum of his period lines: %s' % ('; '.join('%+.2f | %+.2f | %+.2f' % (r[0], r[4], r[5]) for r in ce[-2:]), '; '.join('%+.2f | %+.2f | %+.2f' % (r[0], r[4], r[5]) for r in p14(hl)[-2:])))
            rb_e = e[-1][0] / cm[-1][0]
            out('   his printed constant of the equation of k over mine with n = r: %+.3f' % rb_e)
            if best == 0: best = near(rb_e)
        sign_n = best
        if coef and sign_n == rule: pattern = 'RIGHT (n = %+d x r, a and b as printed)' % rule
        elif coef and sign_n == 1 and rule < 0: pattern = 'THE SLIP (n = r for a reading that grows northward, a and b as printed)'
        elif coef and sign_n == -1 and rule > 0: pattern = 'TURNED for a reading that grows with the polar distance (n = -r, a and b as printed)'
        elif coef_turned and sign_n == -1 and rule < 0: pattern = 'RIGHT THE OTHER WAY (n = r, a and b turned)'
        else: pattern = 'NOT TOLD (coefficients\' sums %s; the sign %s)' % ('come out' if coef else ('turned' if coef_turned else 'do not all come out'), {1: 'as n = r', -1: 'as n = -r', 0: 'undecided'}[sign_n])
        out('   in all: (a), (b), (ab), (aa), (bb) %s with a and b as printed; the raw (n), (an), (bn): %s' % ('come out' if coef else 'DO NOT all come out', ', '.join(res[q] for q in ('n', 'an', 'bn'))))
        out('   what his equation asks for this star: n = %+d x r.    THE PATTERN OF HIS SUMS: %s' % (rule, pattern))
        kp = solve_star(hp, 1.0); kt = solve_star(hp, -1.0); km = solve_star(mine, 1.0); kmt = solve_star(mine, -1.0); kf = fit_lines(rows, rule, sa)
        out('   his equations for the star alone, K = 20.255 (1 + k): from HIS printed sums %.3f, with the observation\'s term turned %.3f; from MY sums of Table V with n = r %.3f, with n = -r %.3f' % (kp[2], kt[2], km[2], kmt[2]))
        out('   a plain fit of his lines (reduced on his aberration and a, a constant for each period, the reading\'s sense by the rule): K = %.3f +- %.3f, leftovers %.3f; i\' = %+.4f' % (kf[2], kf[3], kf[4], kf[1]))
        info[T] = dict(okc=okc, okc_text=okc_text, whole=whole, coef=coef, sign_n=sign_n, rule=rule, pattern=pattern, slip=pattern.startswith('THE SLIP'), right=pattern.startswith('RIGHT (n'),
                       kp=kp[2], kt=kt[2], km=km[2], kmt=kmt[2], kf=kf[2], raw=[res[q] for q in ('n', 'an', 'bn')])
        out()
    g, b = info.get('GD'), info.get('BD')
    if g:
        word['S'] = g['okc_text'] and g['coef']; word['S2'] = g['okc'] and g['coef']; word['G'] = g['right']; word['G2'] = 19.85 < g['kf'] < 20.35
    if b:
        word['B1'] = b['okc_text'] and b['coef']; word['B1b'] = b['okc'] and b['coef']; word['B2'] = b['slip']; word['B3'] = b['km'] > 20.5 and b['kmt'] < 20.0; word['B4'] = b['kf'] < 20.0
    for T, L in (('BC', 'C'), ('IH', 'H'), ('XD', 'X')):
        if T in info: word[L] = info[T]['slip']
    if mod and len(mod) == len([T for T in table if T in NAMES]):
        word['M'] = all(0.97 <= s <= 1.00 for sl in mod.values() for s in sl)
        word['W'] = all(0.90 <= w[0] <= 1.05 and (w[1] != w[1] or (w[1] * w[2] > 0 and abs(w[1] - w[2]) < 0.5)) for w in wit.values())
    if rig is not None and 'BD' in table:
        mine_d = collections.defaultdict(list)
        for w in table['BD']: mine_d[round(stars.jd_of(w['year'], w['month'], w['day']))].append(w['division'])
        both = [d for d in mine_d if d in rig]; same = sum(1 for d in both if any(abs(x - y) < 0.051 for x in mine_d[d] for y in rig[d]))
        out('== beta Draconis, Busch\'s lines (new style) against Rigaud\'s print of Bradley\'s reduction (old style, eleven days added): dates in Busch %d, in Rigaud %d, in both %d; of those the same micrometer reading on %d (%.3f)' % (len(mine_d), len(rig), len(both), same, same / max(1, len(both))))
        word['R'] = len(both) >= 100 and same / max(1, len(both)) >= 0.9
        out()
    out('THE LINES: ' + '; '.join('%s %s' % (k, 'holds' if v else 'fails') for k, v in word.items()) + '   (%d of %d)' % (sum(word.values()), len(word)))
    return word, info


def load_table():
    table = collections.defaultdict(list); P = {}; rules = {}
    for line in open(H + 'data/table5.tsv', encoding='utf-8'):
        if line.startswith('# headings:'):
            for part in line[len('# headings:'):].split(';'):
                t = part.split(); P[t[0]] = (int(t[3]), int(t[4].rstrip("'")), t[5], int(t[6].rstrip('"')))
            continue
        if line.startswith('#') or not line.strip(): continue
        c = line.rstrip('\n').split('\t')
        if c[0] not in NAMES: continue          # the Kew lines of gamma Draconis on his p. 55 are typed and not used
        table[c[0]].append(dict(page=int(c[1]), line=int(c[2]), year=int(c[3]), month=int(c[4]), day=int(c[5]), division=float(c[7]), seconds=float(c[8]), precession=float(c[9]), lunar=float(c[10]),
                                solar=float(c[11]), aberration=float(c[12]), sum=float(c[13]), reduced=float(c[14]), rule=int(c[15]), flag=c[16] if len(c) > 16 else ''))
    for T in table:
        cnt = collections.Counter(w['rule'] for w in table[T] if w['rule'] != 0); rules[T] = cnt.most_common(1)[0][0]
    return dict(table), P, rules


def load_sums():
    his = {}
    for line in open(H + 'data/sums.tsv', encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        c = line.rstrip('\n').split('\t'); name = ''.join(ch for ch in c[0].lower() if ch.isalpha())
        for T, key in SUMNAME.items():
            if name.startswith(key):
                per = {'i': 1, 'ii': 2, 'iii': 3, 'iv': 4, 'sums': 'Sums'}[c[1].lower().strip('.')]
                his.setdefault(T, {})[per] = dict(zip(Q, [float(x) for x in c[4:14]]))
    for T in his:                       # a star with one period has no line of sums: its one line is its sum
        if 'Sums' not in his[T]: his[T]['Sums'] = dict(his[T][min(k for k in his[T])])
    return his


def load_eqs():
    """his printed equations (pp. 13-15) as typed twice: star -> list of rows [constant, y, y', y'', i', k] (None where no term is printed)"""
    f = H + 'data/eqs.tsv'; eqs = {}
    if not os.path.exists(f): return eqs
    for line in open(f, encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        c = line.rstrip('\n').split('\t'); name = ''.join(ch for ch in c[0].lower() if ch.isalpha())
        for T, key in SUMNAME.items():
            if name.startswith(key): eqs.setdefault(T, []).append([None if x in ('', '-') else float(x) for x in c[3:9]])
    return eqs


def load_rigaud():
    """beta Draconis in Rigaud's print of Bradley's reduction: Julian day number of the date (old style, eleven days added) -> readings"""
    rig = collections.defaultdict(list)
    for line in open(os.path.expanduser('~/wansted/data/reduction.tsv'), encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        c = line.rstrip('\n').split('\t')
        if c[0] == 'B' and c[8]: rig[round(stars.jd_of(int(c[4]), int(c[5]), int(c[6]) + 11))].append(float(c[8]))
    return dict(rig)


def made_up(rng, rule, k_true=-0.02, e_true=0.02, n_lines=240, noise=0.7, psec=120, sa=-1.0):
    """a made-up star's lines in Table V's form: the corrections are northward displacements reckoned with K = 20.255; the sky's are
    (1 + k_true) of the aberration, (1 + e_true) of the lunar and (1 + sa x 2 e_true) of the solar nutation; the reading grows northward
    (rule -1) or with the polar distance (rule +1)"""
    rows = []; c1, c2 = rng.uniform(-0.9, 0.9), rng.uniform(-0.9, 0.9); step = {1: 0.0, 2: rng.gauss(0, 0.5), 3: rng.gauss(0, 0.5), 4: rng.gauss(0, 0.5)}
    for _ in range(n_lines):
        t = rng.uniform(1727.6, 1747.7); y = int(t); L = 2 * math.pi * (t - y) + 4.9
        A = K0 * (c1 * math.cos(L) + c2 * math.sin(L)); lun = 9.0 * math.cos(2 * math.pi * (t - 1727.0) / 18.6 + 0.4); sol = 0.5 * math.cos(2 * L); pr = 3.0 * (1730.0 - t)
        north = pr + (1 + e_true) * lun + (1 + sa * 2 * e_true) * sol + (1 + k_true) * A + rng.gauss(0, noise) + step[period(y)]
        s_ = pr + lun + sol + A
        reading = psec + 0.4 - rule * north; reduced = reading + rule * s_
        rows.append(dict(year=y, month=1 + int(12 * (t - y)), day=1 + int(28 * ((12 * (t - y)) % 1)), division=reading * 34 / 33.6213, seconds=reading, precession=pr, lunar=lun, solar=sol, aberration=A, sum=s_, reduced=reduced, rule=rule, flag=''))
    return rows


def quiet(fn):
    saved = sys.stdout; sys.stdout = open(os.devnull, 'w')
    try: return fn()
    finally: sys.stdout.close(); sys.stdout = saved


def book(S, turn_n=False, turn_ab=False):
    """a made-up book's printed sums from my sums: the observation's term turned, or a and b turned"""
    out = {}
    for k, v in S.items():
        w = dict(v)
        if turn_n: w['n'], w['an'], w['bn'] = -w['n'], -w['an'], -w['bn']
        if turn_ab: w['a'], w['b'], w['an'], w['bn'] = -w['a'], -w['b'], -w['an'], -w['bn']
        out[k] = w
    return out


def check():
    rng = random.Random(20261216); bad = 0; cat = stars.load_bsc()
    def say(ok, s):
        nonlocal bad
        print(('ok    ' if ok else 'FAIL  ') + s); bad += (not ok)
    say(comes_out(1010.0, 1000.0) and not comes_out(1011.0, 1000.0) and comes_out(202.9, 200.0) and not comes_out(203.1, 200.0), 'a sum comes out within 1 in 100, or 3 units under 300')
    # many made-up stars: the equations as his form asks them (n = rule x r) give the planted constant; turned, its mirror; the plain fit is the same reckoning
    dev = []; mir = []; same = []
    for trial in range(200):
        rule = rng.choice((-1, 1)); kt = rng.uniform(-0.04, 0.04); rows = made_up(rng, rule, k_true=kt)
        S = my_sums(rows, 120); right = solve_star(S, float(rule)); wrong = solve_star(S, float(-rule)); fit = fit_lines(rows, rule)
        dev.append((right[2] - K0 * (1 + kt)) / fit[3]); mir.append(abs((wrong[2] - K0) + (right[2] - K0))); same.append(abs(fit[2] - right[2]))
    rms = math.sqrt(sum(d * d for d in dev) / len(dev))
    say(0.8 < rms < 1.25, '200 made-up stars of both kinds: his equations with n = rule x r give the planted constant, scatter %.2f of the fit\'s own range' % rms)
    say(max(mir) < 1e-6, 'with the observation\'s term turned the constant is the mirror about 20.255 (largest departure %.1e)' % max(mir))
    say(max(same) < 1e-6, 'the plain fit of the lines and his equations from the sums are one reckoning (largest difference %.1e)' % max(same))
    # the equations of his pp. 13-15 from sums: solved, they give the same k as the six equations
    rows = made_up(rng, -1); S = my_sums(rows, 120); e = p14(S); z = gauss([[r[1], r[2], r[3], r[4], r[5]] for r in e], [-r[0] for r in e])
    say(abs(z[-1] - solve_star(S, 1.0)[0]) < 1e-9, 'the five equations with x taken out give the same k as the six')
    def run(rows, rule, hisbook, T='BD', psec=120): return quiet(lambda: report(Out(None), {T: rows}, {T: (37, 30, '-' if rule < 0 else '+', psec)}, {T: rule}, {T: hisbook}, cat=cat))
    # the three patterns on a star whose reading grows northward
    rows = made_up(rng, -1, k_true=-0.022); S = my_sums(rows, 120)
    w, i = run(rows, -1, book(S)); say(w['B2'] and i['BD']['slip'] and i['BD']['kp'] > 20.5, 'a made-up book with THE SLIP: B2 holds; it prints %.2f for a sky of %.2f, and turned gives %.2f' % (i['BD']['kp'], K0 * 0.978, i['BD']['kt']))
    w, i = run(rows, -1, book(S, turn_n=True)); say(not w['B2'] and i['BD']['right'], 'a made-up book made RIGHTLY (n = -r): B2 fails and the pattern is named right')
    w, i = run(rows, -1, book(S, turn_ab=True)); say(not w['B2'] and i['BD']['pattern'].startswith('RIGHT THE OTHER WAY'), 'a made-up book made RIGHTLY THE OTHER WAY (n = r, a and b turned): B2 fails and the pattern is named')
    # the checker's made-up books (report 100)
    r2 = [dict(x) for x in rows]; j = max(range(len(r2)), key=lambda q: abs(r2[q]['aberration'])); r2[j]['reduced'] += 1.0; r2[j]['rule'] = 0
    w, i = run(r2, -1, book(S)); say(w['B2'], 'the slip book with one reduced figure printed a second off (at the largest aberration): B2 still holds')
    rp = made_up(rng, -1, k_true=-0.022, sa=1.0); Sp = my_sums(rp, 120, sa=1.0); w, i = run(rp, -1, book(Sp))
    say(w['B2'] and w['B1b'], 'a slip book whose maker took a = lunar + twice solar: the program finds the plus and B1b and B2 hold')
    w, i = run(rows, -1, book(my_sums(rows, 121), turn_n=True)); say(i['BD']['right'] and not w['B2'], 'a book made rightly from a heading one second off: the pattern is still named right')
    w, i = run(rows, -1, book(my_sums(rows, 121))); say(w['B2'], 'a slip book made from a heading one second off: B2 still holds')
    hb = book(S); hb['Sums'] = dict(hb['Sums'], b=hb['Sums']['b'] - 100.0)
    w, i = run(rows, -1, hb); say(w['B1b'] and w['B2'], 'a slip book whose printed line of sums has (b) a hundred out: the sum of its period lines serves and B1b and B2 hold')
    # a book that left out one line in ten: nothing whole
    rows1 = made_up(rng, 1); kept = [x for x in rows1 if rng.random() > 0.1]
    w, i = run(rows1, 1, my_sums(kept, 120), T='GD'); say(not w.get('S2', False), 'a book that left out one line in ten: no period is whole and S2 fails')
    w, i = run(rows1, 1, my_sums(rows1, 120), T='GD'); say(w['S2'] and w['G'] and not w['S'], 'a star counted with the polar distance, summed rightly by the table\'s periods: S2 and G hold, and S (the text\'s periods) fails')
    w, i = run(rows1, 1, book(my_sums(rows1, 120), turn_n=True), T='GD'); say(not w['G'], 'the same star with the observation\'s term turned in the book: G fails')
    # the band: a book whose sums are a fifth too large or too small in the aberration's constant is still told; one a half out is not
    for fac, want in ((1.2, True), (0.85, True), (1.5, False)):
        hb = book(S); hb = {k: dict(v, bn=v['bn'] * fac, n=v['n'] * fac, an=v['an'] * fac) for k, v in hb.items()}
        w, i = run(rows, -1, hb); say(w['B2'] == want, 'a slip book whose observation sums are %.2f of mine: B2 %s' % (fac, 'holds' if w['B2'] else 'fails'))
    # today's reckoning: new-style dates; a true table gives M
    g = stars.find(cat, 'gamma', 'Dra')[0]
    v = [modern(g, instants(g, 1728, m, 12)[1])[0] for m in range(1, 13)]
    say(max(v) > 18.5 and v.index(max(v)) + 1 in (8, 9) and min(v) < -18.5 and v.index(min(v)) + 1 in (2, 3), 'today\'s reckoning puts gamma Draconis northmost by %.1f on 12 %s (new style) and southmost by %.1f on 12 %s' % (max(v), 'JFMAMJJASOND'[v.index(max(v))], min(v), 'JFMAMJJASOND'[v.index(min(v))]))
    bd = stars.find(cat, 'beta', 'Dra')[0]; tr = []
    for _ in range(200):
        t = rng.uniform(1727.7, 1747.6); y = int(t); mth = 1 + int(12 * (t - y)); d = 1 + int(27 * rng.random()); jd = stars.jd_of(y, mth, d) + 0.5          # the made-up computer's own instant: noon of the date
        ab, nu, de = modern(bd, jd)
        tr.append(dict(year=y, month=mth, day=d, division=0.0, seconds=150.0, precession=round(-2.9 * (t - 1730.0), 2), lunar=round(0.975 * nu, 2), solar=0.0, aberration=round(ab * K0 / stars.KAPPA, 2), sum=0.0, reduced=147.0, rule=-1, flag=''))
    w, i = quiet(lambda: report(Out(None), {'BD': tr}, {'BD': (37, 30, '-', 147)}, {'BD': -1}, {}, cat=cat))
    say(w.get('M') is True and w.get('W') is True, 'a true table of beta Draconis with new-style dates, reckoned for noon: M and W hold whichever of the three instants is tried')
    tr2 = [dict(x, aberration=-x['aberration']) for x in tr]
    w, i = quiet(lambda: report(Out(None), {'BD': tr2}, {'BD': (37, 30, '-', 147)}, {'BD': -1}, {}, cat=cat))
    say(w.get('M') is False, 'the same table with the aberration\'s sign turned: M fails')
    tr3 = [dict(x, year=x['year']) for x in tr]
    for x in tr3:           # the same table with its dates eleven days early (old style taken for new): the slope falls out of the band
        jd = stars.jd_of(x['year'], x['month'], x['day']) + 0.5 + 11; ab, nu, de = modern(bd, jd); x['aberration'] = round(ab * K0 / stars.KAPPA, 2)
    w, i = quiet(lambda: report(Out(None), {'BD': tr3}, {'BD': (37, 30, '-', 147)}, {'BD': -1}, {}, cat=cat))
    say(w.get('M') is False, 'a table whose dates are eleven days from what the reckoning takes them for: M fails (the calendar is not a thing the line forgives)')
    print('%d checks failed' % bad if bad else 'ALL CHECKS PASS (no figure of Busch\'s was read)')
    return bad


def seal_holds():
    f = H + 'sheet/SHA256SUMS-busch'
    if not os.path.exists(f) or not os.path.exists(H + 'sheet/SEALED-AT'): return False
    for line in open(f):
        h, p = line.split(None, 1); p = p.strip()
        if hashlib.sha256(open(p, 'rb').read()).hexdigest() != h: print('changed since the seal:', p); return False
    return True


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == 'check':
        sys.exit(1 if check() else 0)
    if mode == 'real':
        if not seal_holds(): sys.exit('the seal does not hold: no real run')
        os.makedirs(H + 'out', exist_ok=True); out = Out(H + 'out/run.out')
        out('Busch\'s sums made again from his Table V; sealed ' + open(H + 'sheet/SEALED-AT').read().strip()); out()
        table, P, rules = load_table()
        report(out, table, P, rules, load_sums(), load_rigaud(), load_eqs())
        sys.exit(0)
    sys.exit(__doc__)
