#!/usr/bin/env python3
# The scoring.     score.py real                 Piazzi's table; the truth from lit/jpl-ceres (fetched only after the lock)
#                  score.py vesta SEED [NOISE]   the whole chain tried on a body that is not the one in question: Vesta's true apparent places from
#                                                Palermo at Piazzi's instants (JPL), with made-up errors of Piazzi's size (NOISE multiplies them; 0 = none),
#                                                fitted, carried to December and scored against JPL's Vesta. No line of the sheet is about Vesta.
# Lines of the sheet (the program prints HELD, FAILED or NO VERDICT for each):
#   E1  the least-squares orbit puts the planet, on 7 December 1801 at 18 h UT, within 0.50 deg of where it was      E1b  within 0.25 deg
#   E2  the best circle puts it more than 3 deg away
#   E3  the fit's own "95 in 100" region holds the place to which the Sun's pull alone carries the planet's true state of the middle of the arc
#   E4  Gauss's printed elements, through my program, put it within 1 deg                                             E4b  my orbit is nearer than his
#   E5  no slow run in the table's errors: the parabola through printed-less-true swings by at most 8.0 sec (RA on the sky) and 2.7 (Dec)
#   E6  the middle offsets, printed less true, are within 4 sec in both coordinates
# A fit that did not settle gives NO VERDICT (nothing was measured). With rival endings a line holds only if it holds for every ending and fails
# only if it fails for every ending; E3 then has no verdict.
import os, sys, math, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, astro as A, obs, fit as Fm, elem
mode = sys.argv[1]; B = os.path.expanduser('~/ceres/'); TD = B + ('lit/jpl-ceres/' if mode == 'real' else 'lit/jpl-vesta/'); NAME = '1 Ceres' if mode == 'real' else '4 Vesta'
MON = dict(Jan=1, Feb=2, Mar=3, Apr=4, May=5, Jun=6, Jul=7, Aug=8, Sep=9, Oct=10, Nov=11, Dec=12)
def text(fn): return open(TD + fn, encoding='utf-8', errors='replace').read()
def body(fn): t = text(fn); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
O = obs.load()
for o in O: o['use_ra'] = (o['mark'] != '::'); o['use_dec'] = (not o['est'])
# ---- the truth files, checked for what they are before anything is scored
PAL = body('palermo.txt'); GEOROWS = body('geocentre.txt'); VEC = body('vectors.txt')
def need(cond, what):
    if not cond: sys.exit('STOP: the truth files are not what the sheet says: ' + what)
for fn in ('geocentre.txt', 'palermo.txt', 'vectors.txt'): need(f'Target body name: {NAME} ' in text(fn), f'{fn} is not about {NAME}')
need('Center-site name: GEOCENTRIC' in text('geocentre.txt') and 'Center body name: Earth (399)' in text('geocentre.txt'), 'geocentre.txt is not from the Earth\'s centre')
need(len(GEOROWS) == 396 and all(w[0].endswith(' 18:00') for w in GEOROWS), 'geocentre.txt has not 396 rows, all at 18:00 UT')
need('Center geodetic : 13.356667, 38.112222' in text('palermo.txt') and 'Atmos refraction: NO (AIRLESS)' in text('palermo.txt'), 'palermo.txt is not from Palermo, airless')
need(len(PAL) == len(O) and all(abs(float(w[1]) - o['t']) < 2e-6 for w, o in zip(PAL, O)), 'palermo.txt is not at the rows\' instants')
need('Reference frame : Ecliptic of J2000.0' in text('vectors.txt') and 'Output units    : AU-D' in text('vectors.txt') and 'Center body name: Sun (10)' in text('vectors.txt') and len(VEC) == 1, 'vectors.txt is not one state about the Sun, ecliptic of J2000, AU and days')
src = sorted(set(re.findall(r'\{source: ([^}]*)\}', text('geocentre.txt') + text('palermo.txt') + text('vectors.txt'))))
if mode == 'vesta':
    seed = int(sys.argv[2]); noise = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0; rng = np.random.default_rng(seed)
    for o, w in zip(O, PAL):
        o['dec'] = float(w[7]) + noise * rng.standard_normal() * Fm.SDEC / 3600; o['ra'] = float(w[6]) + noise * rng.standard_normal() * Fm.SRA / 3600 / math.cos(math.radians(o['dec']))
    print(f'TRIAL on Vesta, made-up errors, seed {seed}, times {noise}')
else: print(open(TD + 'fetched.time').read().strip(), '(the truth)')
print('the truth files are what the sheet says (target, centre, hour, instants, frame, units); JPL\'s sources: ' + ', '.join(src))
GEO = {}
for w in GEOROWS:
    y, m, d = w[0].split()[0].split('-'); GEO[(int(y), MON[m], int(d))] = (float(w[3]), float(w[4]))
def truth(y, m, d): return GEO[(y, m, d)]
def verdict(name, v, text_): print(f'{name:4s} {v:10s} {text_}')
def three(main, rivals, settled):
    """a line's verdict from its truth for the best ending and for each rival ending"""
    if not settled: return 'NO VERDICT'
    if all([main] + rivals): return 'HELD'
    if not any([main] + rivals): return 'FAILED'
    return 'NO VERDICT'
D7 = (1801, 12, 7); T7 = A.jd(*D7, 18.0)
def dist(x, t0, day): a, d = Fm.astrometric(x, t0, A.jd(*day, 18.0)); return A.sep(a, d, *truth(*day)), a, d
# ---- the least-squares orbit
F = Fm.fit(O)
if F is None: sys.exit('the fit could not be made at all: no line is scored')
P = F['P']; el = A.elements(tuple(F['x'][:3]), tuple(F['x'][3:])); riv = [dist(r[1], F['t0'], D7)[0] for r in F['others']]
print(f"\nleast squares: {P.n} figures (RA and Dec of {len(O)} rows, less those left out), 6 free numbers; chi-square {F['chi2']:.1f} on {F['dof']} degrees; settled {F['ok']}; rival endings {F['rivals']} (of {F['nstarts']} starts)")
if not F['ok']: print('   THE FIT DID NOT SETTLE: E1, E1b and E3 get no verdict')
for r, dr in zip(F['others'], riv): print(f'   rival ending: chi-square {r[0]:.1f}; on 7 Dec {dr:.3f} deg from the truth')
print(f'   its ellipse (ecliptic of J2000): half-axis {el[0]:.4f} AU, eccentricity {el[1]:.4f}, tilt {el[2]:.3f}, node {el[3]:.3f}, perihelion {((el[3] + el[4]) % 360):.3f} deg (longitude), period {el[5]:.3f} years')
raw = P.raw(F['x']); ra_r = np.array([r[0] for r in raw]); de_r = np.array([r[1] for r in raw]); ua = np.array([o['use_ra'] for o in O]); ud = np.array([o['use_dec'] for o in O])
print(f'   left over, observed less reckoned (sec): RA on the sky rms {math.sqrt((ra_r[ua] ** 2).mean()):.2f}, Dec rms {math.sqrt((de_r[ud] ** 2).mean()):.2f}; row by row ("x" = left out of the fit):')
for o, a, d, p_, q_ in zip(O, ra_r, de_r, ua, ud): print(f"      {o['date']}  {a:+7.1f}{' ' if p_ else 'x'} {d:+7.1f}{' ' if q_ else 'x'}  {o['mark']}")
d7, a7, de7 = dist(F['x'], F['t0'], D7); at, dt = truth(*D7)
print(f'\n7 December 1801, 18 h UT, from the Earth\'s centre (J2000): the truth {at:.4f} {dt:+.4f}; least squares {a7:.4f} {de7:+.4f}; apart {d7:.3f} deg')
for day in ((1801, 12, 31), (1802, 1, 1)): print(f'   {day[0]}-{day[1]:02d}-{day[2]:02d}: apart {dist(F["x"], F["t0"], day)[0]:.3f} deg')
verdict('E1', three(d7 <= 0.50, [z <= 0.50 for z in riv], F['ok']), f'least squares within 0.50 deg on 7 Dec: {d7:.3f}'); verdict('E1b', three(d7 <= 0.25, [z <= 0.25 for z in riv], F['ok']), f'within 0.25 deg: {d7:.3f}')
dp = B + 'out/dry-like-400-s2-n1.tsv'; e400 = [float(l.split('\t')[10]) for l in open(dp).read().strip().split('\n')[1:]]
print(f'   printed with no line: of the {len(e400)} made-up planets like the printed path (Gaussian errors), {sum(1 for z in e400 if z > d7)} lay farther from their true place than this')
# ---- the best circle
Cc = Fm.fit_circle(O, P=P); dc, ac, dcc = dist(Cc['x'], Cc['t0'], D7); crv = [dist(Fm.circ_state(r[1]), Cc['t0'], D7)[0] for r in Cc['others']]
print(f"\nbest circle: radius {Cc['p'][0]:.4f} AU, tilt {A.elements(tuple(Cc['x'][:3]), tuple(Cc['x'][3:]))[2]:.2f} deg; chi-square {Cc['chi2']:.0f} on {Cc['dof']}; settled {Cc['ok']}; rival endings {Cc['rivals']}; 7 Dec at {ac:.3f} {dcc:+.3f}: apart {dc:.2f} deg")
for r, dr in zip(Cc['others'], crv): print(f'   rival circle: radius {r[1][0]:.4f}, chi-square {r[0]:.0f}; on 7 Dec {dr:.2f} deg from the truth')
verdict('E2', three(dc > 3.0, [z > 3.0 for z in crv], Cc['ok']), f'the circle more than 3 deg away: {dc:.2f}')
# ---- the fit's own region, against the place the Sun's pull alone gives the true state
V = VEC[0]; xt = np.array([float(z) for z in V[2:8]]); need(abs(float(V[0]) - F['t0']) < 2e-6, 'vectors.txt is not at the middle of the arc'); et = A.elements(tuple(xt[:3]), tuple(xt[3:]))
a2, d2 = Fm.astrometric(xt, F['t0'], T7); cost = A.sep(a2, d2, at, dt)
print(f'\nthe planets\' pull: JPL\'s true state at the middle of the arc, carried to 7 Dec by the Sun\'s pull alone, lies {cost * 3600:.0f} sec of arc ({cost:.4f} deg) from JPL\'s true place')
if F['chi2'] / max(F['dof'], 1) > 1e-8:
    p, reach, lost = Fm.inside(F, T7, a2, d2, n=2000, seed=1); pt, _, _ = Fm.inside(F, T7, at, dt, n=2000, seed=1)
    print(f'the fit\'s own region on 7 Dec: 2,000 orbits drawn from its uncertainty (seed 1); 95 in 100 of them lie within {reach:.3f} deg of its place; {lost} could not be carried to December')
    print(f'   share of them farther out (by their own spread) than the place the Sun\'s pull alone gives the true state: {p:.3f}; than the true place: {pt:.3f}')
    verdict('E3', 'NO VERDICT' if (not F['ok'] or F['rivals']) else ('HELD' if p >= 0.05 else 'FAILED'), f'that place inside the fit\'s 95-in-100 region (share beyond it {p:.3f}, to be 0.05 or more)')
else: print('E3   (no made-up errors: the fit claims no region)')
print(f'   printed with no line: the true ellipse at the middle of the arc (JPL): half-axis {et[0]:.4f}, eccentricity {et[1]:.4f}, tilt {et[2]:.3f}, node {et[3]:.3f}, perihelion {((et[3] + et[4]) % 360):.3f}')
# ---- Gauss's printed elements
G = None
def gauss(path, label):
    g = elem.load(path); out = {}
    for key, hour, day in (('as read', None, 0.0), ('the midnight before', g['epoch_h'] - 12.0, 0.0), ('the midnight after', g['epoch_h'] + 12.0, 0.0), ('a day later', None, 1.0), ('a day earlier', None, -1.0)):
        s = np.array(elem.state_from_print(g, F['t0'], hour, day)); out[key] = (dist(s, F['t0'], D7), s)
    (dg, ag, deg_), s = out['as read']; pr = elem.from_print(g)
    print(f"\nGauss's printed elements, {label} ({os.path.basename(path)}): half-axis {pr['a']:.4f}, eccentricity {pr['e']:.4f}, tilt {pr['inc']:.3f}; 7 Dec at {ag:.3f} {deg_:+.3f}: apart {dg:.3f} deg")
    print('   with the epoch read otherwise: ' + '; '.join(f'{k} {out[k][0][0]:.3f}' for k in list(out)[1:]))
    return dg, s, out, g
GP = B + ('data/gauss-elements' if mode == 'real' else 'data/vesta-elements-test')          # in the rehearsal: Vesta's own elements written in the form of 1801 (elem_jpl2.py), so that these branches are walked before the lock
if os.path.exists(GP + '.tsv'):
    dg, G, alt, g = gauss(GP + '.tsv', 'my reading'); held4 = [dg <= 1.0]; near = [d7 < dg]
    if os.path.exists(GP + '-reader.tsv'): dg2, _, _, _ = gauss(GP + '-reader.tsv', 'the second reader\'s figures where they differ from mine'); held4.append(dg2 <= 1.0); near.append(d7 < dg2)
    if not g.get('hour_stated', 0):          # the print does not say noon or midnight: the midnights count as readings too
        print('   the print does not state the hour of the epoch: mean noon is the reading, and E4b has no verdict if a midnight would turn it')
        near += [d7 < alt['the midnight before'][0][0], d7 < alt['the midnight after'][0][0]]
    verdict('E4', three(held4[0], held4[1:], True), f"Gauss's elements within 1 deg: {dg:.3f}"); verdict('E4b', three(near[0], near[1:], F['ok']), f'my orbit nearer than his: {d7:.3f} against {dg:.3f}')
    rg = P.raw(G); print(f'   his ellipse against Piazzi\'s rows (sec): RA on the sky rms {math.sqrt((np.array([r[0] for r in rg])[ua] ** 2).mean()):.1f}, Dec rms {math.sqrt((np.array([r[1] for r in rg])[ud] ** 2).mean()):.1f}')
else: print('\nE4, E4b: NO VERDICT (no file of Gauss\'s elements)')
# ---- Piazzi's rows against the truth
jr = np.array([((o['ra'] - float(w[6]) + 180) % 360 - 180) * 3600 * math.cos(math.radians(o['dec'])) for o, w in zip(O, PAL)]); jd_ = np.array([(o['dec'] - float(w[7])) * 3600 for o, w in zip(O, PAL)])
ma, md = float(np.median(jr[ua])), float(np.median(jd_[ud])); sa = math.sqrt(((jr[ua] - ma) ** 2).mean()); sd = math.sqrt(((jd_[ud] - md) ** 2).mean())
tt = np.array([o['t'] for o in O]); xx = (tt - tt[0]) / (tt[-1] - tt[0]) - 0.5
def swing(y, use): c = np.polyfit(xx[use], y[use], 2); v = np.polyval(c, np.linspace(-0.5, 0.5, 201)); return float(v.max() - v.min()), c
wa, ca = swing(jr, ua); wd, cdd = swing(jd_, ud)
print(f'\nthe rows against the truth (JPL\'s apparent place from Palermo at each instant; printed less true, sec; then the parabola through them):')
for o, a, d, p_, q_, x in zip(O, jr, jd_, ua, ud, xx): print(f"      {o['date']}  {a:+7.1f}{' ' if p_ else 'x'} {d:+7.1f}{' ' if q_ else 'x'}  {o['mark']:2s}   {np.polyval(ca, x):+6.1f} {np.polyval(cdd, x):+6.1f}")
third = len(O) // 3
print(f'   middle offset: RA on the sky {ma:+.1f}, Dec {md:+.1f}; scatter about it {sa:.2f} and {sd:.2f} ({sa / Fm.SRA:.2f} and {sd / Fm.SDEC:.2f} times the smooth-curve figures {Fm.SRA} and {Fm.SDEC})')
print(f'   swing of the parabola across the arc: RA {wa:.1f}, Dec {wd:.1f}; first third of the rows less the last third (medians): RA {np.median(jr[:third]) - np.median(jr[-third:]):+.1f}, Dec {np.median(jd_[:third]) - np.median(jd_[-third:]):+.1f}')
verdict('E5', 'HELD' if (wa <= 8.0 and wd <= 2.7) else 'FAILED', f'no slow run: the parabola swings by at most 8.0 sec in RA and 2.7 in Dec: {wa:.1f}, {wd:.1f}')
verdict('E6', 'HELD' if (abs(ma) <= 4 and abs(md) <= 4) else 'FAILED', f'middle offsets within 4 sec: {ma:+.1f}, {md:+.1f}')
# ---- which reading of the table? (no line; the sheet fixes how these are read)
print('\nwhich reading of the table (no line): the fit made under each reading, and the chance of the true state in all six of its numbers (0.05 or more = inside 95 in 100):')
for label, model in (('apparent places (the main fit)', {}), ('freed of nutation', dict(nutation=False)), ('freed of aberration', dict(aberration=False)), ('freed of both', dict(aberration=False, nutation=False))):
    Fm.MODEL.update(model)
    try: F2 = Fm.fit([dict(o) for o in O])
    finally: Fm.MODEL.update(aberration=True, nutation=True)
    print(f"   {label}: chance {Fm.inside6(F2, xt):.3f}; chi-square {F2['chi2']:.1f}; 7 Dec {dist(F2['x'], F2['t0'], D7)[0]:.3f} deg from the truth")
# ---- other ways of taking the table, printed with no line
print('\nother ways of taking the table (7 Dec, apart from the truth, deg; no line of the sheet):')
def variant(name, change=None, topo=True, rows=None):
    O2 = [dict(o) for o in (O if rows is None else [O[k] for k in rows])]
    if change: change(O2)
    F2 = Fm.fit(O2, topo=topo)
    if F2 is None: print(f'   {name}: no fit'); return
    e2 = A.elements(tuple(F2['x'][:3]), tuple(F2['x'][3:])); print(f"   {name}: {dist(F2['x'], F2['t0'], D7)[0]:.3f}   (half-axis {e2[0]:.4f}, eccentricity {e2[1]:.4f}; chi-square {F2['chi2']:.1f} on {F2['dof']}{'' if F2['ok'] else '; NOT SETTLED'}{'; rival endings ' + str(F2['rivals']) if F2['rivals'] else ''})")
def allin(Q):
    for o in Q: o['use_ra'] = o['use_dec'] = True
def colon(Q):
    for o in Q: o['use_ra'] = o['mark'] == ''
def j13(Q):
    for o in Q:
        if o['date'] == '1801-01-13': o['use_ra'] = False
def equal(Q):
    for o in Q: o['sra'] = o['sdec'] = 1.0
def decshift(date, sec):
    def f(Q):
        for o in Q:
            if o['date'] == date: o['dec'] += sec / 3600.0
    return f
variant('nothing left out', allin); variant('the RA marked ":" left out as well', colon); variant('the RA of 13 January left out as well', j13); variant('equal weights for RA and Dec', equal)
variant('the observer put at the Earth\'s centre', topo=False)
if True:          # (in the rehearsal these shift Vesta's made-up rows by the real table's amounts: only to walk the branch)
    imp = {}
    for l in open(B + 'out/implied.out'):
        m = re.match(r'(\d{4}-\d\d-\d\d): .*; Dec read .*?\(\s*([-+][\d.]+) sec\)', l)
        if m: imp[m.group(1)] = float(m.group(2))
    variant(f"the declination of 8 February as the printed latitude implies ({imp['1801-02-08']:+.1f} sec)", decshift('1801-02-08', imp['1801-02-08']))
    variant(f"the declination of 23 January as the printed latitude implies ({imp['1801-01-23']:+.1f} sec)", decshift('1801-01-23', imp['1801-01-23']))
    variant('the declination of 28 January read 51.1 (the first reader\'s other digit)', decshift('1801-01-28', -3.0)); variant('the declination of 8 February read 25.2 (the first reader\'s other digit)', decshift('1801-02-08', +2.0))
dates = [o['date'] for o in O]; three_rows = [dates.index(d) for d in ('1801-01-02', '1801-01-22', '1801-02-11')]
variant('three rows only (2 Jan, 22 Jan, 11 Feb), an ellipse through them', allin, rows=three_rows)
half = len(O) // 2; variant(f'the first {half} rows only', rows=list(range(half))); variant(f'the last {len(O) - half} rows only', rows=list(range(half, len(O))))
# ---- the track, for a picture
with open(B + f'out/track-{mode}.tsv', 'w') as f:
    f.write('date\ttrue_ra\ttrue_dec\tls_ra\tls_dec\tls_apart\tcircle_ra\tcircle_dec\tcircle_apart' + ('\tgauss_ra\tgauss_dec\tgauss_apart' if G is not None else '') + '\n')
    for day in sorted(GEO):
        if day < (1801, 2, 12) or day > (1802, 1, 10): continue          # the Earth's table ends on 15 January 1802
        r = [f'{day[0]}-{day[1]:02d}-{day[2]:02d}', *truth(*day)]
        for x, t0 in ((F['x'], F['t0']), (Cc['x'], Cc['t0'])) + (((G, F['t0']),) if G is not None else ()): dd, a, d = dist(x, t0, day); r += [a, d, dd]
        f.write('\t'.join(z if isinstance(z, str) else f'{z:.5f}' for z in r) + '\n')
print(f'\ntrack written: out/track-{mode}.tsv')
