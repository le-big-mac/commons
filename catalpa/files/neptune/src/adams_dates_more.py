# adams_dates_more.py (AFTERWARDS, 12 December 2026): the three other looks at Adams's own figures, made again with
# the figures at HIS dates (see adams_dates.py). Each part is the earlier program's sums with only the dates changed.
#   weights   as adams_weights.py: the early sightings weighed differently, and left out
#   theirs    as the last part of theirs.py: the two men's printed orbits against his figures
#   tries     400 made-up tries on a faultless watch at his dates (the plan's noise vectors, seed and slots), and how
#             many land as far toward the planet as his figures put the answer
#   y1780     the figure for 1780, which he interpolated, weighed more lightly or left out (the checker's look, made again)
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mach
from mach import *
from adams_dates import his_setting
from multiprocessing import Pool
def out(s): print(s, flush=True)

def weights():
    mach.FAMILIES['lv36e'] = (36.15, 36.15, 0.40); mach.FAMILIES['ad37e'] = (37.25, 37.25, 0.40)
    G = np.vstack([std_grid(), grid([36.15, 37.25], [0.25, 0.30, 0.35, 0.40], 12, 120)])
    FAMS = ['lv36', 'ad37', 'lv36e', 'ad37e', 'truec', 'truee']
    out('error on an early sighting (arcsec) | off on Adams\'s figures at his dates: ' + '  '.join(f'{f:>6s}' for f in FAMS) + ' | off on the faultless watch at his dates: lv36   ad37')
    for sa in (1.5, 3.5, 7.0, 14.0, 28.0, 70.0, None):
        if sa is None:
            S, y = his_setting('modern')
        else:
            mach.SIG_A = sa; S, y = his_setting('adams')
        S.load(G); prepare(S); v = S.proj(S.w * y)
        row = [angdiff(search(S, v, f, 12)['pred'], S.true_pred) for f in FAMS]
        r0 = [angdiff(search(S, S.yt, f, 12)['pred'], S.true_pred) for f in ('lv36', 'ad37')]
        out(f'{"left out" if sa is None else f"{sa:8.1f}":>8s}                            |                                     ' + '  '.join(f'{x:+6.2f}' for x in row) + f' |                                          {r0[0]:+6.2f} {r0[1]:+6.2f}')
    mach.SIG_A = 7.0

def theirs():
    def prec(year):                         # general precession in longitude from the equinox of the year to J2000 (degrees, to be ADDED)
        T = (year - 2000.0) / 100.0
        return -(5028.796195 * T + 1.1054348 * T * T) / 3600.0
    yr = lambda jd_: 2000.0 + (jd_ - J2000) / 365.25
    ORBITS = [  # as theirs.py: name, epoch (year), mean longitude, a, e, perihelion (degrees, equinox of the epoch), mass (Suns)
        ("Le Verrier (a 36.15)", yr(2395662.5), 318 + 47.4 / 60, 36.1539, 0.107610, 284 + 45.8 / 60, 0.00010727),
        ("Adams, second orbit (a 37.25)", yr(2395575.5), 323 + 2 / 60, 37.2474, 0.120615, 299 + 11 / 60, 0.00015003),
        ("Adams, first orbit (a 38.4)", yr(2395575.5), 325 + 7 / 60, 2 * 19.191, 0.16103, 315 + 57 / 60, 0.0001656),
    ]
    S, y = his_setting('adams')
    v = S.yt; c0 = float(v @ v); vA = S.proj(S.w * y); cA = float(vA @ vA)
    out(f'at Adams\'s own dates (29): chi-square with no planet, a faultless watch {c0:.0f}; his printed figures {cA:.0f}')
    for name, ep, lam, a, e, vp, mass in ORBITS:
        p = prec(ep); mN = mass * GMALL[0] / GMN
        gm_e, Se = truth_states(np.array([ep])); gm4, st4 = gm_e[:4], Se[0][:4]
        ps = kepler_state(gm4[0] + mN * GMN, np.array([a]), np.array([e]), np.array([np.radians(vp + p)]), np.array([np.radians(lam + p)]), jd(ep), jd(ep))[0]
        w_ = run(gm4, st4, jd(ep), S.times, np.concatenate([[mN * GMN], ps]), 'lon', 8.0)[0]
        wo = run(gm4, st4, jd(ep), S.times, DUMMY, 'lon', 8.0)[0]
        pull = ((w_[:, 0] - wo[:, 0] + np.pi) % (2 * np.pi) - np.pi) * AS
        m = S.proj(S.w * pull)
        k = float(m @ v) / float(m @ m); kA = float(m @ vA) / float(m @ m); rA = (vA - m) / S.w
        out(f'{name}: mass {mN:.2f} Neptunes')
        out(f'    against the faultless watch at his dates: chi-square {float((v-m)@(v-m)):.0f} with its own mass; {c0 - float(m@v)**2/float(m@m):.0f} with the best mass for its shape ({k*mN:.2f} Neptunes)')
        out(f'    against Adams\'s own 29 printed figures at his dates: chi-square {float((vA-m)@(vA-m)):.0f} with its own mass; {cA - float(m@vA)**2/float(m@m):.0f} with the best mass for its shape ({kA*mN:.2f} Neptunes); leftovers with its own mass, root mean square: early sightings {np.sqrt((rA[:8]**2).mean()):.1f}, three-year places {np.sqrt((rA[8:]**2).mean()):.1f} arcsec (his own printed leftovers: 6.2 and 1.24)')

S = None
def work(args):
    k, fam = args
    z = None if k < 0 else np.random.default_rng([20261211, k]).standard_normal(NSLOT)
    r = search(S, data_vector(S, z), fam, None)
    return k, angdiff(r['pred'], S.true_pred), r['chi2']
def tries():
    global S
    S, y = his_setting('adams'); S.load(std_grid()); prepare(S)
    v = S.proj(S.w * y)
    out('400 made-up tries on a faultless watch at Adams\'s own dates (the plan\'s errors, noise vectors and search), against his own figures at his dates:')
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'adams_dates_tries.tsv'), 'w') as f:
        f.write('family\tdraw\toff\tchi2\n')
        with Pool(16) as pool:
            for fam in ('lv36', 'ad37', 'lv', 'truee', 'truec'):
                val = angdiff(search(S, v, fam, 12)['pred'], S.true_pred)
                res = pool.map(work, [(k, fam) for k in range(-1, 400)])
                for k, o, c in res: f.write(f'{fam}\t{k}\t{o:.4f}\t{c:.4f}\n')
                o = np.array([r[1] for r in res if r[0] >= 0]); o0 = [r[1] for r in res if r[0] < 0][0]
                out(f'    {fam}: his figures {val:+.2f}; without noise {o0:+.2f}; {int(np.sum(o >= val))} of {len(o)} tries are at {val:+.2f} or further ahead; the tries\' middle {np.median(o):+.2f}, spread {(np.percentile(o,84)-np.percentile(o,16))/2:.2f}; the largest {o.max():+.2f}; within 5 degrees of the planet: {int(np.sum(np.abs(o) <= 5))}')

def y1780():
    """The figure printed against 1780 Adams found "by interpolating" and thought "not entitled to the same weight as the
    others" (section 6); the plan weighs it like the rest. Here its error is 3 or 7 seconds, or it is left out."""
    from adams_dates import setting_at
    S0, y = his_setting('adams'); G = std_grid(); FAMS = ['lv36', 'ad37', 'truee', 'truec']; base = None
    out('Adams\'s figures at his dates, the figure for 1780 weighed otherwise | off: ' + '  '.join(f'{f:>6s}' for f in FAMS) + ' | largest change from the first row')
    for lab, sg in (('1.5 seconds (as the plan)', 1.5), ('3 seconds', 3.0), ('7 seconds', 7.0), ('left out', None)):
        yrs, sig, yy = S0.yrs.copy(), S0.sig.copy(), y.copy(); assert abs(yrs[8] - 1779.966) < 0.001 and yy[8] == 3.46
        if sg is None: keep = np.arange(len(yrs)) != 8; yrs, sig, yy = yrs[keep], sig[keep], yy[keep]
        else: sig[8] = sg
        gm, St = truth_states(np.concatenate([yrs, [T_EPOCH, T_PRED]]))
        s = Setting(yrs, sig, T_PRED, T_EPOCH, gm[:4], St[-2][:4], hlon(St[:-2], 3)); s.true_pred = float(hlon(St[-1], 4) % (2 * np.pi))
        s.load(G); prepare(s); v = s.proj(s.w * yy)
        row = np.array([angdiff(search(s, v, f, 12)['pred'], s.true_pred) for f in FAMS])
        if base is None: base = row
        out(f'{lab:>66s} |      ' + '  '.join(f'{x:+6.2f}' for x in row) + f' | {np.abs(row - base).max():.2f}')

if __name__ == '__main__':
    set_truth_real()
    {'weights': weights, 'theirs': theirs, 'tries': tries, 'y1780': y1780}[sys.argv[1]]()
