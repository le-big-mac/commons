#!/usr/bin/env python3
"""kew.py: the observations of gamma Draconis and three other stars made at Kew in 1725-27 with Molyneux's zenith telescope, as Arthur
Auwers tabulated and solved them in 1869 (Monatsberichte, pp. 611 to 646), made again.

Data (typed twice from the scan, ~/kew/data, by src/gather.py): his first table (date, star, southern distance observed and reckoned in
seconds at 16.973 to the turn of the screw, B.-R.) and his equations of condition (date by astronomical reckoning, n, b, c, tau, weight).

 A. THE REPLAY (the gate). His equations with his weights, solved again by least squares for a constant to each star, the correction
    kappa of the constant of aberration and the parallax pi of gamma Draconis (and, told beside, with his term in the time).
 B. TODAY'S RECKONING. For gamma Draconis and 35 Camelopardi: the observed southern distance S, the instant = the star's passage in the
    day from noon of the equation's date (old style; Kew 0.29 degrees west), today's place by ~/maskelyne/src/stars.py:
        -S - (precession, proper motion and nutation since the first row) = constant(star) + K u + pi f
    u the aberration in declination for a constant of one second, f the parallax factor (gamma Draconis only), his weights. K is then in
    his table's unit (16.973 to the turn). The star in Ursa Major (5 rows) is left out: it is not in my catalogue.
    Told beside: every observation that crossed between midnight and noon taken a day earlier, and a day later.
 C. THE SCREW. Today's declinations of tau Persei and gamma Draconis (Hipparcos places and motions as fetched for ~/wanzero) carried to
    the beginning of 1726 and to the mean equator of that date (the precession of 2006, Fukushima and Williams); their difference against
    his 286.35. The screw as he reckons it (his p. 636): what the difference of the mean places measured at 16.973 (287.04) is out by
    belongs to the arc the screw in fact measured, 323.0 seconds (19.03 turns: the stars' apparent distance in that winter); the bringing
    to 1726.0 is reckoned and not measured. So the screw is 16.973 x (1 + (difference - 287.04) / 323.0). Told beside: the plain ratio
    16.973 x difference / 287.04 (what I had in mind when I drafted the sheet; it is wrong by the above), and the same with the Bright
    Star Catalogue's motions of the two stars in place of the Hipparcos ones.

usage: kew.py check     made-up tables with planted values: the solver and today's reckoning must give them back
       kew.py gate      part A alone, on his equations (the gate is tried before the seal: rule 137; it uses no figure of parts B and C)
       kew.py real      his figures (refuses unless the sheet is sealed)"""
import os, sys, math, random, hashlib
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
H = os.path.expanduser; HH = H('~/kew/')
sys.path.insert(0, H('~/wansted/two/src')); import two
W = two.W; stars = W.stars; AS = stars.AS
LON_KEW = -0.29; TODAY = 20.4955; SCREW0 = 16.973; HIS = dict(kappa=-0.0163, pi=0.0919, bb=31.070, cc=34.460, bc=3.078, K=20.4283, dif=286.35, meas=287.04, arc=323.0, pe_meas=0.321, screw=16.9367)
PE = 0.6745                                                                                                         # a probable error is this much of a mean error
BSC_PMDE = {'G': -19.0, 'TP': -5.0}                                                                                 # ~/wanzero/data/stars-hd.tsv: the Bright Star Catalogue's motions in declination
HIP_RANGE = {'G': 0.51, 'TP': 0.70}                                                                                 # the Hipparcos catalogue's own ranges of the two motions in declination
HIP = {'G': (269.15157439, 51.48895101, -8.52, -23.05), 'TP': (43.56442700, 52.76248991, -1.99, -4.53)}          # ~/wanzero/data/hip23.tsv: degrees (ICRS, 1991.25), thousandths of a second a year
STARS = {'G': lambda: W.star('G'), 'C35': lambda: two.star2('C35')}

def load(mend=True):
    """the typed table and equations; with mend, the known faults of the printed equations (data/faults.tsv) are set right"""
    T1 = []; EQ = []
    for line in open(HH + 'data/table1.tsv', encoding='utf-8'):
        if line.startswith('#'): continue
        c = line.rstrip('\n').split('\t'); f = lambda x: float(x) if x != '' else None
        T1.append(dict(page=int(c[0]), line=int(c[1]), y=int(c[2]), m=int(c[3]), d=int(c[4]), star=c[5], beob=f(c[6]), ber=f(c[7]), br=f(c[8])))
    for line in open(HH + 'data/eq.tsv', encoding='utf-8'):
        if line.startswith('#'): continue
        c = line.rstrip('\n').split('\t'); f = lambda x: float(x) if x != '' else None
        EQ.append(dict(star=c[2], y=int(c[3]), m=int(c[4]), d=int(c[5]), n=f(c[6]), b=f(c[7]), c=f(c[8]), tau=f(c[9]), w=float(c[10])))
    if mend:
        for line in open(HH + 'data/faults.tsv', encoding='utf-8'):
            if line.startswith('#'): continue
            c = line.rstrip('\n').split('\t'); rows = [r for r in EQ if r['star'] == c[0] and (r['y'], r['m'], r['d']) == (int(c[1]), int(c[2]), int(c[3]))]; assert len(rows) == 1, c
            key = {'n': 'n', 'weight': 'w'}[c[4]]; assert abs(rows[0][key] - float(c[5])) < 1e-9, c; rows[0][key] = float(c[6])
    return T1, EQ

def wsolve(X, y, w):
    X = np.array(X, float); y = np.array(y, float); w = np.array(w, float); k = w > 0
    Xw = X[k] * np.sqrt(w[k])[:, None]; yw = y[k] * np.sqrt(w[k]); N = Xw.T @ Xw; co = np.linalg.solve(N, Xw.T @ yw); res = yw - Xw @ co
    dof = int(k.sum()) - X.shape[1]; s2 = float(res @ res) / dof; cov = np.linalg.inv(N) * s2
    return co, np.sqrt(np.diag(cov)), float(res @ res), math.sqrt(s2), int(k.sum())

def replay(EQ, with_time=False):
    """his equations: a constant to each star, kappa on b, pi on c (gamma Draconis only), and his term in the time on tau if asked"""
    order = [s for s in ('G', 'C35', 'AU') if any(r['star'] == s for r in EQ)]; X = []; y = []; w = []; ns = len(order)
    for r in EQ:
        row = [1.0 if r['star'] == s else 0.0 for s in order] + [r['b'] or 0.0, (r['c'] or 0.0) if r['star'] == 'G' else 0.0]
        if with_time: row.append(r['tau'] or 0.0)
        X.append(row); y.append(r['n']); w.append(r['w'])
    co, se, ss, m1, n = wsolve(X, y, w)
    g = [r for r in EQ if r['star'] == 'G' and r['w'] > 0]; S = lambda p, q: sum(r['w'] * (r[p] if p != 'a' else 1.0) * (r[q] if q != 'a' else 1.0) for r in g)
    sums = dict(n=len(g), aa=S('a', 'a'), ab=S('a', 'b'), ac=S('a', 'c'), bb=S('b', 'b'), bc=S('b', 'c'), cc=S('c', 'c'), an=S('a', 'n'), bn=S('b', 'n'), cn=S('c', 'n'), nn=S('n', 'n'))
    return dict(x=list(co[0:ns]) + [float('nan')] * (3 - ns), kappa=co[ns], pi=co[ns + 1], dt=(co[ns + 2] if with_time else None), sk=se[ns], sp=se[ns + 1], ss=ss, m1=m1, n=n, sums=sums)

def pfactor(st, jd):
    """the parallax in declination for a parallax of one second: northward"""
    T = (jd - 2451545.0) / 36525.0; ra, de = stars.apparent(st, jd); L = stars.sun(T)[0]; eps = stars.obliquity(T)
    return math.cos(de) * math.sin(eps) * math.sin(L) - math.sin(de) * (math.cos(ra) * math.cos(L) + math.sin(ra) * math.cos(eps) * math.sin(L))

def join(T1, EQ):
    """each equation of gamma Draconis and 35 Camelopardi with its row of the first table: gamma Draconis in order (92 and 92); 35
    Camelopardi by the date, a day either way (the table has one row more, which has no equation)"""
    out = []; tg = [r for r in T1 if r['star'] == 'G']; eg = [r for r in EQ if r['star'] == 'G']; assert len(tg) == len(eg) == 92
    for t, e in zip(tg, eg): out.append(dict(star='G', y=e['y'], m=e['m'], d=e['d'], S=t['beob'], w=e['w'], n=e['n'], br=t['br'], ty=(t['y'], t['m'], t['d'])))
    tc = [r for r in T1 if r['star'] == 'C35']; used = set()
    for e in [r for r in EQ if r['star'] == 'C35']:
        cand = [i for i, t in enumerate(tc) if i not in used and t['y'] == e['y'] and t['m'] == e['m'] and abs(t['d'] - e['d']) <= 1 and t['br'] is not None and abs(t['br'] - e['n']) < 0.011]
        assert len(cand) == 1, (e, cand); used.add(cand[0]); t = tc[cand[0]]
        out.append(dict(star='C35', y=e['y'], m=e['m'], d=e['d'], S=t['beob'], w=e['w'], n=e['n'], br=t['br'], ty=(t['y'], t['m'], t['d'])))
    return out

def places(J):
    """today's reckoning at each joined row: the instant (the passage in the day from noon of the old-style date, at Kew), the hour of the
    civil day, the unit aberration, precession with proper motion and nutation, the parallax factor"""
    stars.LON = LON_KEW; ST = {k: v() for k, v in STARS.items()}
    for r in J:
        st = ST[r['star']]; ins = W.instants(st, r['y'], r['m'], r['d']); r['jd'] = ins[1]; r['hour'] = ((ins[1] + 0.5 + stars.LON / 360.0) % 1.0) * 24.0; r['st'] = st
    return J

def modern(J, shift=0.0, with_pi=True, only=None, weight=None):
    """-S - (mean place and nutation) = constant(star) + K u + pi f; shift moves every row that crossed between midnight and noon by that many days"""
    X = []; y = []; w = []; order = ['G', 'C35']; ref = {}
    for r in J:
        if only and r['star'] not in only: continue
        jd = r['jd'] + (shift if r['hour'] < 12.0 else 0.0); p = W.parts(r['st'], jd); slow = p[1] + p[4]; ref.setdefault(r['star'], slow)
        row = [1.0 if r['star'] == s else 0.0 for s in order] + [p[0]] + ([pfactor(r['st'], jd) if r['star'] == 'G' else 0.0] if with_pi else [])
        X.append(row); y.append(-r['S'] - (slow - ref[r['star']])); w.append(r['w'] if weight is None else weight(r))
    X = np.array(X); keep = [i for i in range(X.shape[1]) if np.any(X[:, i] != 0)]; co, se, ss, m1, n = wsolve(X[:, keep], y, w)
    full = dict(zip(keep, zip(co, se))); iK = 2; ip = 3
    return dict(K=full[iK][0], sK=full[iK][1], pi=(full[ip][0] if with_pi else None), spi=(full[ip][1] if with_pi else None), m1=m1, n=n, ss=ss)

def R1(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, s], [0, -s, c]])
def R3(a): c, s = math.cos(a), math.sin(a); return np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]])
def mean_dec(ra_deg, de_deg, pmra, pmde, jd):
    """a Hipparcos place (degrees at 1991.25; motions in thousandths of a second a year, the one in right ascension times cos dec) carried
    to the Julian date and to the mean equator and equinox of that date (Fukushima and Williams, the standards of 2006, as in
    ~/wanzero/src/wz.py): declination in seconds"""
    yrs = (jd - 2448349.0625) / 365.25; T = (jd - 2451545.0) / 36525.0
    de0 = math.radians(de_deg + pmde * 1e-3 * yrs / 3600.0); ra0 = math.radians(ra_deg + pmra * 1e-3 * yrs / 3600.0 / math.cos(math.radians(de_deg)))
    gam = (-0.052928 + (10.556378 + (0.4932044 + (-0.00031238 + (-0.000002788 + 0.0000000260 * T) * T) * T) * T) * T) * AS
    phi = (84381.412819 + (-46.811016 + (0.0511268 + (0.00053289 + (-0.000000440 - 0.0000000176 * T) * T) * T) * T) * T) * AS
    psi = (-0.041775 + (5038.481484 + (1.5584175 + (-0.00018522 + (-0.000026452 - 0.0000000148 * T) * T) * T) * T) * T) * AS
    eps = (84381.406 + (-46.836769 + (-0.0001831 + (0.00200340 + (-0.000000576 - 0.0000000434 * T) * T) * T) * T) * T) * AS
    v = R1(-eps) @ R3(-psi) @ R1(phi) @ R3(gam) @ np.array([math.cos(de0) * math.cos(ra0), math.cos(de0) * math.sin(ra0), math.sin(de0)])
    return math.asin(v[2]) / AS

def screw():
    jd = stars.jd_of(1726, 1, 0) + 0.67          # the beginning of Bessel's year 1726 (new style), within some hundredths of a day
    dif = mean_dec(*HIP['TP'], jd) - mean_dec(*HIP['G'], jd)
    bsc = mean_dec(HIP['TP'][0], HIP['TP'][1], HIP['TP'][2], BSC_PMDE['TP'], jd) - mean_dec(HIP['G'][0], HIP['G'][1], HIP['G'][2], BSC_PMDE['G'], jd)
    arc = lambda d: SCREW0 * (1.0 + (d - HIS['meas']) / HIS['arc'])
    yrs = (2448349.0625 - jd) / 365.25; sd = math.hypot(HIS['pe_meas'] / PE, yrs * math.hypot(HIP_RANGE['G'], HIP_RANGE['TP']) * 1e-3)          # the range of (difference - measured), a mean error: his measured difference's and the two motions'
    # what a thousandth of a second a year in the difference of the two motions is worth, and a day of the epoch
    d_pm = (mean_dec(HIP['TP'][0], HIP['TP'][1], HIP['TP'][2], HIP['TP'][3] + 1.0, jd) - mean_dec(*HIP['G'], jd)) - dif; d_day = (mean_dec(*HIP['TP'], jd + 1) - mean_dec(*HIP['G'], jd + 1)) - dif
    return dict(dif=dif, screw=arc(dif), ratio=SCREW0 * dif / HIS['meas'], bsc=bsc, screw_bsc=arc(bsc), rel=sd / HIS['arc'], sd=sd, d_pm=d_pm, d_day=d_day)

def his_sums_solved():
    """his own printed sums (p. 629) for the three stars, solved for the three constants, kappa and pi: does his printed solution follow from them?"""
    N = np.array([[70.250, 0, 0, -16.976, -24.698], [0, 11.000, 0, -2.680, 0], [0, 0, 5.000, -1.257, 0], [-16.976, -2.680, -1.257, 31.070 + 1.396 + 0.539, 3.078], [-24.698, 0, 0, 3.078, 34.460]])
    return np.linalg.solve(N, np.array([11.041, 0.020, 0.020, -4.334 + 1.047 - 0.113, -1.465]))

def report(T1, EQ, out, only_gate=False, EQP=None):
    """EQ: the equations with the known faults of the print set right; EQP: as printed"""
    P = lambda s='': out.append(s); Rr = {}
    h = his_sums_solved()
    P('A. THE REPLAY of his solution from his %d equations' % len(EQ))
    P('   his print:                               [aa] 70.250 [ab] -16.976 [ac] -24.698 [bb] 31.070 [bc] 3.078 [cc] 34.460 [an] 11.041 [bn] -4.334 [cn] -1.465 [nn] 25.9789 (87 equations)')
    P('   his printed sums solved by this program: x %+.3f %+.3f %+.3f; kappa %+.4f; pi %+.4f   (his print: +0.186 -0.002 0.000; -0.0163; +0.0919)' % tuple(h))
    for label, E in (('AS PRINTED', EQP), ('WITH THE TWO FAULTS OF THE PRINT SET RIGHT (data/faults.tsv)', EQ)):
        if E is None: continue
        a = replay(E); b = replay(E, True); s = a['sums']
        P('   %s (%d equations with a weight above nought):' % (label, a['n']))
        P('   gamma Draconis, %d equations with weight: [aa] %.3f [ab] %.3f [ac] %.3f [bb] %.3f [bc] %.3f [cc] %.3f [an] %.3f [bn] %.3f [cn] %.3f [nn] %.4f' % (s['n'], s['aa'], s['ab'], s['ac'], s['bb'], s['bc'], s['cc'], s['an'], s['bn'], s['cn'], s['nn']))
        P('   without the term in the time: x %+.3f %+.3f %+.3f; kappa %+.4f +- %.4f; pi %+.4f +- %.4f; sum of squares %.4f; mean error of weight one %.4f   (his: +0.186 -0.002 0.000; -0.0163 +- 0.1005; +0.0919 +- 0.1046; 27.3223; 0.5280)' % (a['x'][0], a['x'][1], a['x'][2], a['kappa'], a['sk'], a['pi'], a['sp'], a['ss'], a['m1']))
        P('   with it:                      x %+.3f %+.3f %+.3f; kappa %+.4f; pi %+.4f; the term %+.4f   (his: +0.118 -0.072 -0.061; +0.0165; +0.0980; +0.1128)' % (b['x'][0], b['x'][1], b['x'][2], b['kappa'], b['pi'], b['dt']))
        Rr['G' if E is EQP else 'Gm'] = (a['kappa'], a['pi'], s['bb'], s['cc'], s['bc'])
    if only_gate: return Rr
    J = places(join(T1, EQ)); m = modern(J); Rr['K1'] = m['K']; Rr['sK'] = m['sK']; Rr['pi'] = (m['pi'], m['spi'])
    P('B. TODAY\'S RECKONING (the weights as his sums have them), gamma Draconis and 35 Camelopardi, %d rows with weight: K %.4f +- %.4f (his table\'s unit, 16.973 to the turn); parallax of gamma Draconis %+.4f +- %.4f; mean error of weight one %.4f' % (m['n'], m['K'], m['sK'], m['pi'], m['spi'], m['m1']))
    for nm, kw in (('without the parallax', dict(with_pi=False)), ('gamma Draconis alone', dict(only=('G',))), ('gamma Draconis alone, without the parallax', dict(only=('G',), with_pi=False)),
                   ('every row he gives a weight at weight one', dict(weight=lambda r: 1.0 if r['w'] > 0 else 0.0)), ('every row at weight one, his five of weight nought too', dict(weight=lambda r: 1.0))):
        v = modern(J, **kw); P('   %-56s K %.4f +- %.4f' % (nm + ':', v['K'], v['sK']))
    if EQP is not None:
        v = modern(places(join(T1, EQP))); P('   %-56s K %.4f +- %.4f' % ('the weights of 15 and 18 September 1726 as printed:', v['K'], v['sK']))
    mor = sum(1 for r in J if r['hour'] < 12.0 and r['w'] > 0); e_ = modern(J, shift=-1.0); l_ = modern(J, shift=+1.0); Rr['K2'] = (e_['K'] - m['K'], l_['K'] - m['K'])
    P('   rows that crossed between midnight and noon: %d of %d; all of them a day earlier: K %.4f (%+.4f); a day later: K %.4f (%+.4f)' % (mor, m['n'], e_['K'], e_['K'] - m['K'], l_['K'], l_['K'] - m['K']))
    P('   the days: the table\'s day and the equation\'s differ in %d of %d rows of gamma Draconis' % (sum(1 for r in J if r['star'] == 'G' and r['ty'] != (r['y'], r['m'], r['d'])), sum(1 for r in J if r['star'] == 'G')))
    sc = screw(); Rr['S1'] = sc['dif']; Rr['S2'] = sc['screw']
    P('C. THE SCREW: tau Persei less gamma Draconis at the beginning of 1726 by today\'s places: %.3f seconds (his %.2f); a thousandth of a second a year in the motions is worth %+.3f, a day of the epoch %+.4f' % (sc['dif'], HIS['dif'], sc['d_pm'], sc['d_day']))
    P('   the screw as he reckons it: 16.973 x (1 + (%.3f - %.2f) / %.1f) = %.4f (his %.4f); its range %.4f (a mean error: his measured difference %.3f, the two motions over %d years; together %.3f on the arc)' % (sc['dif'], HIS['meas'], HIS['arc'], sc['screw'], HIS['screw'], sc['screw'] * sc['rel'], HIS['pe_meas'] / PE, round((2448349.0625 - stars.jd_of(1726, 1, 0)) / 365.25), sc['sd']))
    P('   told beside: by the plain ratio 16.973 x %.3f / %.2f = %.4f; with the Bright Star Catalogue\'s motions of the two stars the difference is %.3f and the screw %.4f' % (sc['dif'], HIS['meas'], sc['ratio'], sc['bsc'], sc['screw_bsc']))
    f = sc['screw'] / SCREW0; K3 = m['K'] * f; rel_screw = sc['rel']
    sK3 = math.hypot(m['sK'] * f, K3 * rel_screw); Rr['K3'] = K3; Rr['sK3'] = sK3; Rr['S2r'] = sc['ratio']
    P('   THE CONSTANT with the screw so fixed: %.4f; its range: %.4f by the rows, %.4f by the screw: together %.4f; short of today\'s %.4f by %+.4f; with the Bright Star Catalogue\'s motions: %.4f' % (K3, m['sK'] * f, K3 * rel_screw, sK3, TODAY, TODAY - K3, m['K'] * sc['screw_bsc'] / SCREW0))
    P('   (his: %.4f at 16.973; 20.3851 +- 0.0725 probable error with his screw; a probable error is 0.6745 of a mean error: 0.1075)' % HIS['K'])
    return Rr

def lines(Rr, out, only_gate=False):
    def line(tag, held, text): out.append('   %-3s %s   %s' % (tag, 'HOLDS' if held else 'FAILS', text))
    ok = lambda k, p, bb, cc, bc: abs(k - HIS['kappa']) <= 0.003 and abs(p - HIS['pi']) <= 0.003 and abs(bb - HIS['bb']) <= 0.02 and abs(cc - HIS['cc']) <= 0.02 and abs(bc - HIS['bc']) <= 0.02
    g = ok(*Rr['G'])
    line('G', g, 'his solution again from the equations AS PRINTED: kappa %+.4f (his -0.0163), pi %+.4f (his +0.0919), each asked within 0.003; [bb] %.3f [cc] %.3f [bc] %.3f (his 31.070, 34.460, 3.078), each asked within 0.02' % Rr['G'])
    line('G*', ok(*Rr['Gm']), 'the same with the two faults of the print set right (NOT A FORECAST: found after the gate failed): kappa %+.4f, pi %+.4f; [bb] %.3f [cc] %.3f [bc] %.3f' % Rr['Gm'])
    if only_gate: return g
    line('K1', abs(Rr['K1'] - HIS['K']) <= 0.05, 'today\'s reckoning at 16.973: K %.4f (asked: within 0.05 of his 20.4283)' % Rr['K1'])
    line('K2', max(abs(Rr['K2'][0]), abs(Rr['K2'][1])) < 0.03, 'the morning rows a day earlier and a day later: K moves by %+.4f and %+.4f (asked: under 0.03 either way)' % Rr['K2'])
    line('S1', abs(Rr['S1'] - HIS['dif']) <= 0.5, 'tau Persei less gamma Draconis at 1726.0: %.3f (asked: within 0.5 of his 286.35)' % Rr['S1'])
    line('S2', 16.92 <= Rr['S2'] <= 16.97, 'the screw as he reckons it: %.4f (asked: 16.92 to 16.97); by the plain ratio I had in mind at the draft %.4f (%s). NOT A FORECAST: see the sheet' % (Rr['S2'], Rr['S2r'], 'holds' if 16.92 <= Rr['S2r'] <= 16.97 else 'fails'))
    line('K3', 20.30 <= Rr['K3'] <= 20.50, 'the constant with the screw so fixed: %.4f (asked: 20.30 to 20.50)' % Rr['K3'])
    line('K4', Rr['sK3'] >= 0.10, 'its range as a mean error: %.4f (asked: 0.10 or more); (20.50 - 20.17) / range = %.1f' % (Rr['sK3'], (20.50 - 20.17) / Rr['sK3']))
    line('P', abs(Rr['pi'][0]) <= 2 * Rr['pi'][1], 'the parallax of gamma Draconis %+.4f +- %.4f (asked: within two ranges of nought)' % Rr['pi'])
    return g

def made_up(rng, K=20.25, pi=0.2, kap=0.07, noise=0.5):
    """a made-up table and made-up equations on dates like his (two years from December 1725, some in the morning), with planted values"""
    T1 = []; EQ = []; stars.LON = LON_KEW; ST = {k: v() for k, v in STARS.items()}; ref = {}
    for s, n, c0 in (('G', 92, -8.0), ('C35', 11, -7.7)):
        ds = sorted(rng.sample(range(0, 750), n))
        for i, dd in enumerate(ds):
            y, m, d = two_greg(stars.jd_of(1725, 12, 4) + dd)
            jd = W.instants(ST[s], y, m, d)[1]; p = W.parts(ST[s], jd); slow = p[1] + p[4]; ref.setdefault(s, slow); pf = pfactor(ST[s], jd) if s == 'G' else 0.0
            w = rng.choice([1.0, 1.0, 1.0, 0.5, 0.25]); S = -(c0 + (slow - ref[s]) + K * p[0] + pi * pf) + rng.gauss(0, noise / math.sqrt(w))
            T1.append(dict(page=0, line=i, y=y, m=m, d=d, star=s, beob=S, ber=None, br=0.0))
            b = rng.uniform(-1, 1); c = rng.uniform(-1, 1) if s == 'G' else None; tau = dd / 365.25
            EQ.append(dict(star=s, y=y, m=m, d=d, n=0.0, b=b, c=c, tau=tau, w=w, _n=0.3 + kap * b + (0.12 * c if c is not None else 0.0) + rng.gauss(0, 0.05)))
    for e in EQ: e['n'] = e.pop('_n')
    for t, e in zip(T1, EQ): t['br'] = e['n']
    return T1, EQ
def two_greg(jd):
    z = int(jd + 0.5); a = z; b = a + 1524; c = int((b - 122.1) / 365.25); dd = int(365.25 * c); e = int((b - dd) / 30.6001)          # the old style (Julian calendar)
    day = b - dd - int(30.6001 * e); m = e - 1 if e < 14 else e - 13; y = c - 4716 if m > 2 else c - 4715
    return y, m, day

def check():
    out = []; rng = random.Random(1725); ok = True
    for K, pi, kap in ((20.25, 0.2, 0.07), (20.50, 0.0, -0.02), (19.90, -0.3, 0.3)):
        ks = []; ps = []; rk = []; rp = []
        for _ in range(12):
            T1, EQ = made_up(rng, K, pi, kap); J = places(join_made(T1, EQ)); m = modern(J); a = replay(EQ); ks.append(m['K']); ps.append(m['pi']); rk.append(a['kappa']); rp.append(a['pi'])
        out.append('made-up tables (12), planted K %.2f, parallax %+.2f, kappa %+.2f and pi +0.12 in the equations: today\'s reckoning gives K %.3f (spread %.3f), parallax %+.3f (spread %.3f); the solver gives kappa %+.4f (spread %.4f), pi %+.4f (spread %.4f)' % (K, pi, kap, np.mean(ks), np.std(ks), np.mean(ps), np.std(ps), np.mean(rk), np.std(rk), np.mean(rp), np.std(rp)))
        ok &= abs(np.mean(ks) - K) < 0.08 and abs(np.mean(ps) - pi) < 0.08 and abs(np.mean(rk) - kap) < 0.01 and abs(np.mean(rp) - 0.12) < 0.01
    sc = screw(); out.append('the screw\'s reckoning runs: a difference of %.1f seconds between the two stars at 1726.0 (a figure of the catalogue, not of his table); one more check of the precession: gamma Draconis\'s declination at 1726.0 by this program %.1f seconds, by stars.py %.1f' % (sc['dif'], mean_dec(*HIP['G'], stars.jd_of(1726, 1, 0) + 0.67), W.parts(W.star('G'), stars.jd_of(1726, 1, 0) + 0.67)[1]))
    ok &= abs(mean_dec(*HIP['G'], stars.jd_of(1726, 1, 0) + 0.67) - W.parts(W.star('G'), stars.jd_of(1726, 1, 0) + 0.67)[1]) < 3.0
    out.append('check %s' % ('passed' if ok else 'FAILED')); open(HH + 'out/check.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out)); return ok
def join_made(T1, EQ):
    return [dict(star=e['star'], y=e['y'], m=e['m'], d=e['d'], S=t['beob'], w=e['w'], n=e['n'], br=t['br'], ty=(t['y'], t['m'], t['d'])) for t, e in zip(T1, EQ)]

def sealed():
    f = HH + 'sheet/SHA256SUMS'
    if not (os.path.exists(f) and os.path.exists(HH + 'sheet/SEALED')): return False
    for line in open(f):
        h, p = line.split(None, 1); p = p.strip(); p = p if p.startswith('/') else os.path.join(HH, p)
        if not os.path.exists(p) or hashlib.sha256(open(p, 'rb').read()).hexdigest() != h: print('changed since the seal:', p); return False
    return True

def real():
    assert sealed(), 'the seal does not hold: no reckoning on his figures'
    T1, EQ = load(); EQP = load(mend=False)[1]; out = ['THE KEW SERIES AS AUWERS TABULATED IT, MADE AGAIN: THE REAL RUN (sealed %s)' % open(HH + 'sheet/SEALED').read().strip()]
    Rr = report(T1, EQ, out, EQP=EQP); out.append('THE LINES OF THE SHEET:'); lines(Rr, out)
    open(HH + 'out/run.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))

def gate():
    T1, EQ = load(); EQP = load(mend=False)[1]; out = ['THE GATE, TRIED BEFORE THE SEAL (part A alone)']; Rr = report(T1, EQ, out, only_gate=True, EQP=EQP); lines(Rr, out, only_gate=True)
    open(HH + 'out/gate.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))

if __name__ == '__main__':
    if sys.argv[1:] == ['check']: sys.exit(0 if check() else 1)
    elif sys.argv[1:] == ['gate']: gate()
    elif sys.argv[1:] == ['real']: real()
    else: sys.exit(__doc__)
