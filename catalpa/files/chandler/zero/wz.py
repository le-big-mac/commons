"""wz.py check|real: the zero of Bradley's sector star by star (sheet: ~/wanzero/sheet/sheet.md).
Each of the 23 stars of Busch's Table V: its polar distance for the beginning of 1730 as the table's rows give it (re-reduced with today's
aberration and nodding at the star's passage, amendment A1), less its polar distance by today's catalogue carried to the mean equator of
1730.0 (precession of 2006 in two forms, amendment A2). Then d = c0 + c1 z, and the same with a cos(alpha) + b sin(alpha) beside.
  check: the precession's two forms against one another and against 1976; the guard of the nodding's sign; made-up stars with a planted
         constant, slope and periodic term through the same reckoning; the false-alarm rate of the deals. Uses the Bright Star Catalogue's
         places for the sky (whole seconds: good enough for a made-up world), so it runs without the Hipparcos file.
  real:  needs ~/wanzero/data/hip23.tsv. Prints the list.
Writes nothing but its print."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, math, datetime
import numpy as np
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars; AS = stars.AS
H = os.path.expanduser('~/wanzero/'); LAT = 51.0 + 34.5 / 60.0
JD1730 = stars.jd_of(1730, 1, 0) + 0.64; T1730 = (JD1730 - 2451545.0) / 36525.0          # the beginning of Bessel's year 1730 (A3)
KAPPA = stars.KAPPA
SIX = ('GD', 'BD', 'S18', 'S03', 'S05', 'S11')

# ---------- precession (A2) ----------
def angles06(T):
    """Capitaine, Wallace and Chapront 2003: zeta, z, theta (radians), from the mean equator and equinox of J2000"""
    ze = 2.650545 + 2306.083227 * T + 0.2988499 * T ** 2 + 0.01801828 * T ** 3 - 0.000005971 * T ** 4 - 0.0000003173 * T ** 5
    z = -2.650545 + 2306.077181 * T + 1.0927348 * T ** 2 + 0.01826837 * T ** 3 - 0.000028596 * T ** 4 - 0.0000002904 * T ** 5
    th = 2004.191903 * T - 0.4294934 * T ** 2 - 0.04182264 * T ** 3 - 0.000007089 * T ** 4 - 0.0000001274 * T ** 5
    return ze * AS, z * AS, th * AS
def angles76(T):
    return ((2306.2181 * T + 0.30188 * T * T + 0.017998 * T ** 3) * AS, (2306.2181 * T + 1.09468 * T * T + 0.018203 * T ** 3) * AS, (2004.3109 * T - 0.42665 * T * T - 0.041833 * T ** 3) * AS)
def by_angles(ra0, de0, ang):
    ze, z, th = ang
    A = math.cos(de0) * math.sin(ra0 + ze); B = math.cos(th) * math.cos(de0) * math.cos(ra0 + ze) - math.sin(th) * math.sin(de0)
    C = math.sin(th) * math.cos(de0) * math.cos(ra0 + ze) + math.cos(th) * math.sin(de0)
    return (math.atan2(A, B) + z) % (2 * math.pi), math.asin(C)
def R1(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, s], [0, -s, c]])
def R3(a): c, s = math.cos(a), math.sin(a); return np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]])
def by_fw(ra0, de0, T):
    """Fukushima and Williams, as the standards of 2006 give the four angles; from the catalogue's frame (the tie included) to the mean equator and equinox of date"""
    gam = (-0.052928 + (10.556378 + (0.4932044 + (-0.00031238 + (-0.000002788 + 0.0000000260 * T) * T) * T) * T) * T) * AS
    phi = (84381.412819 + (-46.811016 + (0.0511268 + (0.00053289 + (-0.000000440 - 0.0000000176 * T) * T) * T) * T) * T) * AS
    psi = (-0.041775 + (5038.481484 + (1.5584175 + (-0.00018522 + (-0.000026452 - 0.0000000148 * T) * T) * T) * T) * T) * AS
    eps = (84381.406 + (-46.836769 + (-0.0001831 + (0.00200340 + (-0.000000576 - 0.0000000434 * T) * T) * T) * T) * T) * AS
    M = R1(-eps) @ R3(-psi) @ R1(phi) @ R3(gam); v = M @ np.array([math.cos(de0) * math.cos(ra0), math.cos(de0) * math.sin(ra0), math.sin(de0)])
    return math.atan2(v[1], v[0]) % (2 * math.pi), math.asin(v[2])
def sky1730(ra_deg, de_deg, pmra, pmde, epoch_jd, how='angles06'):
    """a catalogue place (degrees; motions in seconds a year, the one in right ascension already times cos dec) carried to JD1730 and to the mean equator of that date: right ascension (radians), polar distance (seconds)"""
    yrs = (JD1730 - epoch_jd) / 365.25
    de0 = math.radians(de_deg + pmde * yrs / 3600.0); ra0 = math.radians(ra_deg + pmra * yrs / 3600.0 / math.cos(math.radians(de_deg)))
    ra, de = by_fw(ra0, de0, T1730) if how == 'fw' else by_angles(ra0, de0, angles76(T1730) if how == 'angles76' else angles06(T1730))
    return ra, 90.0 * 3600.0 - de / AS

# ---------- the table ----------
def load():
    names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
    table = dict(t5); table.update(tr); P = dict(P5); P.update(Pr); rules = dict(r5); rules.update(rr); cat = stars.load_bsc()
    order = [T for T in names if T in table]; assert len(order) == 23 and sum(len(table[T]) for T in order) == 1953, (len(order), sum(len(table[T]) for T in order))
    mark = {T: (P[T][0], P[T][1]) for T in order}; mark['XD'] = (33, 5)          # the checker's report 104: xi Draconis's heading is 33 5 by the sky
    ROWS = {}
    for T in order:
        st = R.cat_star(cat, names[T][1]); sn = float(rules[T]); ROWS[T] = []
        for w in table[T]:
            if w['rule'] == 0: continue
            d = 17 if w['day'] == 1718 else w['day']; jd = S0.instants(st, w['year'], w['month'], d)[1]; ab, nu, _ = S0.modern(st, jd)
            ROWS[T].append(dict(per=S0.period(w['year']), L=R.sun_lon(w['year'], w['month'], d), north=-sn * w['reduced'], his_ab=w['aberration'], his_nu=w['lunar'] + w['solar'], lunar=w['lunar'], solar=w['solar'], ab=ab, nu=nu, year=w['year']))
    return names, order, mark, ROWS, cat
def constants(order, ROWS, how='today', z=None, ymade=None):
    """each star's constant (northward from its mark, first period) and its plain range. how: 'today' (A1: today's aberration and nodding held), 'free' (the constant of aberration free, his nodding
    with a multiplier), 'yearly' (A1 with the two yearly terms of the sealed reckoning C let in: needs z)"""
    X = []; Y = []; ns = len(order)
    for j, T in enumerate(order):
        for i, r in enumerate(ROWS[T]):
            x = [0.0] * ns; x[j] = 1.0; x += [1.0 if r['per'] == p else 0.0 for p in (2, 3, 4)]
            if how == 'free':
                x += [r['lunar'] - 2.0 * r['solar'], r['ab'] / KAPPA]; y = r['north'] + r['his_ab']
            else:
                y = r['north'] + r['his_ab'] + r['his_nu'] - r['ab'] - r['nu']
                if how == 'yearly': c, s = math.cos(r['L']), math.sin(r['L']); x += [c, s, z[T] * c, z[T] * s]
            if ymade is not None: y = ymade[T][i]
            X.append(x); Y.append(y)
    X = np.array(X); Y = np.array(Y); keep = [c for c in range(X.shape[1]) if np.any(X[:, c] != 0)]; Xk = X[:, keep]; co_ = np.linalg.lstsq(Xk, Y, rcond=None)[0]; res = Y - Xk @ co_
    s2 = float(res @ res) / (len(Y) - len(keep)); se_ = np.sqrt(np.diag(np.linalg.pinv(Xk.T @ Xk)) * s2); co = np.zeros(X.shape[1]); se = np.zeros(X.shape[1]); co[keep] = co_; se[keep] = se_
    return {T: (co[j], se[j]) for j, T in enumerate(order)}, co[ns:], math.sqrt(s2), len(Y)

# ---------- the fit over the stars ----------
def starfit(d, z, al, w=None, periodic=True):
    n = len(d); cols = [np.ones(n), z] + ([np.cos(al), np.sin(al)] if periodic else []); X = np.column_stack(cols); sw = np.ones(n) if w is None else np.sqrt(w)
    co = np.linalg.lstsq(X * sw[:, None], d * sw, rcond=None)[0]; res = d - X @ co; ss = float(np.sum((res * sw) ** 2)); s2 = ss / (n - X.shape[1])
    se = np.sqrt(np.diag(np.linalg.inv((X * sw[:, None]).T @ (X * sw[:, None]))) * s2); return co, se, res, ss
def term_at(co, a1, a2): return (co[2] * math.cos(a1) + co[3] * math.sin(a1)) - (co[2] * math.cos(a2) + co[3] * math.sin(a2))
def deals(d, z, al, rng, n=2000, w=None):
    ss0 = starfit(d, z, al, w, False)[3]; real = ss0 - starfit(d, z, al, w, True)[3]; cnt = 0
    for _ in range(n):
        p = rng.permutation(len(al)); cnt += (ss0 - starfit(d, z, al[p], w, True)[3]) >= real
    return real, cnt, n
def tell(label, order, d, z, al, rng, w=None, full=False, names=None, se_c=None):
    D = np.array([d[T] for T in order]); Z = np.array([z[T] for T in order]); A = np.array([al[T] for T in order]); W = None if w is None else np.array([w[T] for T in order])
    c0, s0, r0, ss0 = starfit(D, Z, A, W, False); c1, s1, r1, ss1 = starfit(D, Z, A, W, True); real, cnt, n = deals(D, Z, A, rng, 2000, W)
    amp = math.hypot(c1[2], c1[3]); top = (math.degrees(math.atan2(c1[3], c1[2])) % 360.0) / 15.0
    it, ig = (order.index('S03'), order.index('GD')) if ('S03' in order and 'GD' in order) else (None, None)
    pair = ('; the term at tau Per less at gamma Dra %+.2f; the pair\'s own leftovers about constant and slope: tau Per less gamma Dra %+.2f' % (term_at(c1, A[it], A[ig]), r0[it] - r0[ig])) if it is not None else ''
    print('%s: %d stars | constant and slope: %+.2f, %+.3f a degree (plain %.3f), scatter %.2f | with the term: slope %+.3f, a %+.3f (plain %.3f), b %+.3f (plain %.3f): size %.2f, d greatest at %.1f h of right ascension, scatter %.2f | the fall %.2f, reached in %d of %d deals%s'
          % (label, len(order), c0[0], c0[1], s0[1], math.sqrt(ss0 / len(D)) if W is None else float(np.sqrt(np.mean(r0 ** 2))), c1[1], c1[2], s1[2], c1[3], s1[3], amp, top, float(np.sqrt(np.mean(r1 ** 2))), real, cnt, n, pair))
    if full:
        print('   star, rows\' range of its constant, z (degrees north), right ascension (h), d less the constant and slope, d less the fit with the term:')
        for k, T in enumerate(order): print('   %-4s %-12s %.2f  %+6.2f  %5.2f   %+6.2f   %+6.2f%s' % (T, names[T][1], se_c[T], Z[k], math.degrees(A[k]) / 15.0, r0[k], r1[k], '   (one of Chandler\'s six)' if T in SIX else ''))
    return c0, c1, r0, r1, (real, cnt, n)

def main():
    mode = sys.argv[1]; names, order, mark, ROWS, cat = load(); rng = np.random.default_rng(17301216)
    bsc = {T: R.cat_star(cat, names[T][1]) for T in order}; J2000 = 2451545.0
    # the nodding's guard (A1): his two columns together against today's nodding in declination, row by row
    hn = np.array([r['his_nu'] for T in order for r in ROWS[T]]); tn = np.array([r['nu'] for T in order for r in ROWS[T]]); sl = float(hn @ tn / (tn @ tn)); cr = float(np.corrcoef(hn, tn)[0, 1])
    ha = np.array([r['his_ab'] for T in order for r in ROWS[T]]); ta = np.array([r['ab'] for T in order for r in ROWS[T]]); sla = float(ha @ ta / (ta @ ta))
    print('rows used (last column well formed): %d of 1953. THE GUARD OF THE NODDING: his two columns together = %.4f x today\'s nodding in declination at the passage (correlation %.4f); his aberration = %.4f x today\'s' % (len(hn), sl, cr, sla))
    assert 0.95 <= sl <= 1.00 and cr > 0.99, 'the guard of the nodding does not hold'
    if mode == 'check':
        print('THE PRECESSION, on the Bright Star Catalogue\'s places of the 23 stars for 1730.0 (seconds of declination):')
        worst = 0.0; dif76 = []
        for T in order:
            s = bsc[T]; a1, p1 = sky1730(s['ra'], s['de'], s['pmra'], s['pmde'], J2000, 'angles06'); a2, p2 = sky1730(s['ra'], s['de'], s['pmra'], s['pmde'], J2000, 'fw'); a3, p3 = sky1730(s['ra'], s['de'], s['pmra'], s['pmde'], J2000, 'angles76')
            worst = max(worst, abs(p1 - p2)); dif76.append((a1, p3 - p1)); old = 90 * 3600.0 - stars.apparent(s, JD1730, parts=True)['mean_dec'] / AS; assert abs(old - p3) < 0.01, (T, old, p3)
        A = np.array([x[0] for x in dif76]); Dd = np.array([x[1] for x in dif76]); cc = np.linalg.lstsq(np.column_stack([np.ones(23), np.cos(A), np.sin(A)]), Dd, rcond=None)[0]
        print('   the two forms of 2006 differ by at most %.3f; the formulas of 1976 less those of 2006, in polar distance: %+.3f %+.3f cos(alpha) %+.3f sin(alpha) (expected about -0.32 cos: the 1976 precession is 0.30 a century too fast in longitude, and 2.70 centuries back the pole of 1730 is put 0.81 x sin(obliquity) wrong)' % (worst, cc[0], cc[1], cc[2]))
        assert worst < 0.05 and 0.25 < abs(cc[1]) < 0.40 and abs(cc[2]) < 0.08, 'the precession\'s check fails'
        # made-up stars: the planted constant, slope and term must come back
        sky = {T: sky1730(bsc[T]['ra'], bsc[T]['de'], bsc[T]['pmra'], bsc[T]['pmde'], J2000) for T in order}; al = {T: sky[T][0] for T in order}; z = {T: (90.0 - sky[T][1] / 3600.0) - LAT for T in order}
        plant = (-98.65, -1.164, 0.35, -0.45); ok = 0; got = []
        for trial in range(40):
            e = {T: rng.normal(0, 0.5) for T in order}; dT = {T: plant[0] + plant[1] * z[T] + plant[2] * math.cos(al[T]) + plant[3] * math.sin(al[T]) + e[T] for T in order}
            ymade = {T: [-(dT[T] + sky[T][1] - (mark[T][0] * 3600.0 + mark[T][1] * 60.0)) + {1: 0.0, 2: 0.3, 3: -0.2, 4: 0.5}[r['per']] + rng.normal(0, 0.7) for r in ROWS[T]] for T in order}
            con, steps, s, n = constants(order, ROWS, 'today', None, ymade); d = {T: (mark[T][0] * 3600.0 + mark[T][1] * 60.0 - con[T][0]) - sky[T][1] for T in order}
            D = np.array([d[T] for T in order]); Z = np.array([z[T] for T in order]); Aa = np.array([al[T] for T in order]); c1, s1, r1, ss1 = starfit(D, Z, Aa); got.append(c1)
            ok += all(abs(c1[k] - plant[k]) < 3.0 * s1[k] for k in range(4))
        got = np.array(got); print('MADE-UP STARS (40 tables; planted constant %.2f, slope %.3f, a %+.2f, b %+.2f; each star\'s own error 0.5, rows 0.7, steps 0.3, -0.2, 0.5): the four come back within three plain ranges in %d of 40; means %.2f, %.3f, %+.3f, %+.3f; spreads %.2f, %.3f, %.3f, %.3f; the last table\'s steps %.2f, %.2f, %.2f'
                             % (plant + (ok,) + tuple(got.mean(0)) + tuple(got.std(0)) + tuple(steps[:3])))
        assert ok >= 36 and abs(got.mean(0)[2] - plant[2]) < 0.1 and abs(got.mean(0)[3] - plant[3]) < 0.1 and abs(got.mean(0)[1] - plant[1]) < 0.05, 'the plant does not come back'
        # the deals' false-alarm rate: no term planted
        fa = 0; N = 200
        for trial in range(N):
            D = np.array([plant[0] + plant[1] * z[T] + rng.normal(0, 0.5) for T in order]); Z = np.array([z[T] for T in order]); Aa = np.array([al[T] for T in order]); real, cnt, n = deals(D, Z, Aa, rng, 300); fa += cnt < 0.05 * n
        print('THE DEALS with no term planted: %d of %d made-up sets pass at 95 in 100 (5 in 100 expected); with the term planted (size %.2f against a scatter of 0.5): ' % (fa, N, math.hypot(plant[2], plant[3])), end='')
        pw = 0
        for trial in range(N):
            D = np.array([plant[0] + plant[1] * z[T] + plant[2] * math.cos(al[T]) + plant[3] * math.sin(al[T]) + rng.normal(0, 0.5) for T in order]); real, cnt, n = deals(D, Z, Aa, rng, 300); pw += cnt < 0.05 * n
        print('%d of %d pass' % (pw, N)); assert fa <= 20, 'the deals give too many false alarms'
        print('ALL CHECKS PASS'); return
    # ---------- the real run ----------
    hip = {}
    for line in open(H + 'data/hip23.tsv', encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        c = line.rstrip('\n').split('\t'); hip[c[0]] = dict(hip=int(c[1]), hd=int(c[2]), ra=float(c[3]), de=float(c[4]), pmra=float(c[5]) / 1000.0, pmde=float(c[6]) / 1000.0, e_pmde=float(c[7]) / 1000.0)
    assert sorted(hip) == sorted(order), sorted(set(order) ^ set(hip))
    EP = 2448349.0625          # J1991.25
    sky = {}; skyb = {}; worst = 0.0
    for T in order:
        h = hip[T]; sky[T] = sky1730(h['ra'], h['de'], h['pmra'], h['pmde'], EP); f = sky1730(h['ra'], h['de'], h['pmra'], h['pmde'], EP, 'fw'); worst = max(worst, abs(f[1] - sky[T][1]))
        skyb[T] = sky1730(h['ra'], h['de'], bsc[T]['pmra'], bsc[T]['pmde'], EP)          # Hipparcos's place with the Bright Star Catalogue's motions
        b0 = sky1730(bsc[T]['ra'], bsc[T]['de'], bsc[T]['pmra'], bsc[T]['pmde'], J2000); assert abs(b0[1] - sky[T][1]) < 6.0, ('the Hipparcos star is not the catalogue\'s star', T, b0[1] - sky[T][1])
    print('the two forms of the precession of 2006 differ by at most %.3f second in the 23 polar distances for 1730.0' % worst); assert worst < 0.05
    al = {T: sky[T][0] for T in order}; z = {T: (90.0 - sky[T][1] / 3600.0) - LAT for T in order}; mk = {T: mark[T][0] * 3600.0 + mark[T][1] * 60.0 for T in order}
    con, steps, s, n = constants(order, ROWS, 'today'); d = {T: (mk[T] - con[T][0]) - sky[T][1] for T in order}; sec = {T: con[T][1] for T in order}
    print('THE STARS\' CONSTANTS (A1: today\'s aberration and nodding held): %d rows, scatter of a row %.3f; the common steps of his later periods %+.2f, %+.2f, %+.2f' % (n, s, steps[0], steps[1], steps[2]))
    print('the motions: Hipparcos\'s less the Bright Star Catalogue\'s in declination, thousandths of a second a year (and what that makes at 1730, seconds): ' + '; '.join('%s %+.1f (%+.2f)' % (T, 1000.0 * (hip[T]['pmde'] - bsc[T]['pmde']), skyb[T][1] - sky[T][1]) for T in order))
    print(); c0, c1, r0, r1, dl = tell('PRIMARY (equal weights)', order, d, z, al, rng, None, True, names, sec)
    print('W1: the largest leftover about constant and slope %.2f seconds (%s)' % (float(np.max(np.abs(r0))), order[int(np.argmax(np.abs(r0)))]))
    print(); print('VARIANTS (none chosen afterwards):')
    tell('weights by the rows\' ranges', order, d, z, al, rng, {T: 1.0 / sec[T] ** 2 for T in order})
    db = {T: (mk[T] - con[T][0]) - skyb[T][1] for T in order}; tell('the Bright Star Catalogue\'s motions', order, db, z, al, rng)
    keep = [T for T in order if abs(hip[T]['pmde'] - bsc[T]['pmde']) <= 0.003]; tell('without the stars whose two motions differ by over 3 thousandths a year (%s)' % ', '.join(T for T in order if T not in keep), keep, d, z, al, rng)
    conf, stf, sf, nf = constants(order, ROWS, 'free'); df = {T: (mk[T] - conf[T][0]) - sky[T][1] for T in order}
    print('   (the constant of aberration free: %.3f in today\'s unit; his nodding\'s multiplier %+.4f)' % (stf[4], stf[3])); tell('the constant of aberration free, his nodding with a multiplier', order, df, z, al, rng)
    cony, sty, sy, ny = constants(order, ROWS, 'yearly', z); dy = {T: (mk[T] - cony[T][0]) - sky[T][1] for T in order}
    print('   (the yearly terms let in: common %+.3f, %+.3f; by the degree north %+.4f, %+.4f)' % tuple(sty[3:7])); tell('the two yearly terms let into the constants (W8)', order, dy, z, al, rng)
    print(); print('EACH STAR LEFT OUT IN TURN (the term\'s size, the right ascension of d\'s greatest, the fall, deals):')
    for T in order:
        o2 = [U for U in order if U != T]; D = np.array([d[U] for U in o2]); Z = np.array([z[U] for U in o2]); A = np.array([al[U] for U in o2]); c, sx, rr, ss = starfit(D, Z, A); real, cnt, nn = deals(D, Z, A, rng, 1000)
        print('   without %-4s size %.2f at %4.1f h; the fall %.2f, reached in %d of %d' % (T, math.hypot(c[2], c[3]), (math.degrees(math.atan2(c[3], c[2])) % 360.0) / 15.0, real, cnt, nn))
main()
