# adams_dates.py (AFTERWARDS, 12 December 2026; a mend of adams_watch.py): Adams's 29 printed figures put at HIS
# dates, not at the middle of each printed year. Memoir, section 13: the three-year figures belong to the mean
# opposition of 1810 (1810.328) and to every third opposition before and after (3.0362 years apart, t = -10 .. 10);
# section 23: each early sighting's time stands in its equation as the coefficient of the change of mean motion
# (units of 3.0362 years from 1810.328), and the same equation prints the cosine and sine of 13 deg 0.5 min times t,
# which this program checks against it. Read from the scan's page images (pages 15, 19, 20 of the file).
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mach
from mach import *
from adams_watch import EARLY_V, F1690, MODERN_V
T0, UNIT = 1810.328, 3.0362
# label: (t in units, printed coefficient of dx1 = cos, printed coefficient of dy1 = sin)
T_EARLY = {1690: (-39.31, -0.8776, -0.4795), 1712: (-32.30, +0.4975, -0.8675), 1715: (-31.34, +0.6732, -0.7394),
           1750: (-19.59, -0.2616, +0.9652), 1753: (-18.58, -0.4741, +0.8805), 1756: (-17.68, -0.6430, +0.7659),
           1764: (-15.25, -0.9492, +0.3145), 1769: (-13.60, -0.9985, -0.0538), 1771: (-12.64, -0.9633, -0.2684)}
N_AN = 13.0 + 0.5 / 60.0            # degrees of mean anomaly in one unit of time

def check_dates(out):
    worst = 0.0
    for lab, (t, c, s) in T_EARLY.items():
        ang = np.radians(N_AN * t)
        d = max(abs(np.cos(ang) - c), abs(np.sin(ang) - s)); worst = max(worst, d)
        # the time that the printed cosine and sine themselves give, nearest to t
        k = np.round((N_AN * t - np.degrees(np.arctan2(s, c))) / 360.0)
        t2 = (np.degrees(np.arctan2(s, c)) + 360.0 * k) / N_AN
        out(f'  {lab}: t {t:+7.2f} units = {T0 + UNIT * t:8.3f}; by its printed cosine and sine {t2:+8.3f} units = {T0 + UNIT * t2:8.3f}; cos, sin differ from print by {d:.4f}')
        assert d < 0.0012, (lab, d)
    return worst

def dates(which, with1690):
    labs = ([1690] if with1690 else []) + list(EARLY_V)
    if which == 'his':
        return np.array([T0 + UNIT * T_EARLY[l][0] for l in labs] + [T0 + UNIT * k for k in range(-10, 11)])
    return np.array([l + 0.5 for l in labs] + [y + 0.5 for y in MODERN_V])

def setting_at(yrs, nearly):
    """As make_setting, at dates of my choosing (not a schedule of the sealed plan); the errors as mach.SIG_A and
    mach.SIG_M stand at the call."""
    sig = np.r_[np.full(nearly, mach.SIG_A), np.full(21, mach.SIG_M)]
    gm, S = truth_states(np.concatenate([yrs, [T_EPOCH, T_PRED]]))
    s = Setting(yrs, sig, T_PRED, T_EPOCH, gm[:4], S[-2][:4], hlon(S[:-2], 3))
    s.true_pred = float(hlon(S[-1], 4) % (2 * np.pi))
    s.truth_x = np.concatenate([plane_elements(gm[0], gm[4], S[-2][0], S[-2][4]), [gm[4] / GMN]])
    return s

def his_setting(kind='adams'):
    """The watch at Adams's own dates. kind: 'adams' (29 dates), 'f1690' (30, with Flamsteed's 1690), 'modern' (the 21
    three-year figures alone). Returns the setting (with the plan's slots of the noise vector) and his printed figures."""
    labs = {'adams': list(EARLY_V), 'f1690': [1690] + list(EARLY_V), 'modern': []}[kind]
    yrs = np.array([T0 + UNIT * T_EARLY[l][0] for l in labs] + [T0 + UNIT * k for k in range(-10, 11)])
    s = setting_at(yrs, len(labs))
    s.slots = {'adams': np.arange(1, 30), 'f1690': np.arange(0, 30), 'modern': np.arange(9, 30)}[kind]
    y = np.array([F1690 if l == 1690 else EARLY_V[l] for l in labs] + list(MODERN_V.values()))
    return s, y

FAMS = ['lv36', 'ad37', 'lv', 'w36c', 'bode', 'truec', 'truee', 'truer', 'free']
def table(s, y, out, fams=FAMS, faultless=True):
    v = s.proj(s.w * y); c0 = float(v @ v); ne = len(y) - 21; res = {}
    out(f'  chi-square with no planet: {c0:.0f} (the faultless watch: {float(s.yt @ s.yt):.0f})')
    out('  family   his figures: off      a      e   mass  chi-square  leftovers rms early, three-year (arcsec) | the faultless watch: off  chi-square')
    for fam in fams:
        r = search(s, v, fam, 12); x = r['x']
        lo = (v - model(s, *x)[0]) / s.w
        line = f'  {fam:6s}        {angdiff(r["pred"], s.true_pred):+7.2f}  {x[0]:6.2f}  {x[1]:.3f}  {x[4]:5.2f}  {r["chi2"]:8.1f}     {np.sqrt((lo[:ne]**2).mean()):5.2f}  {np.sqrt((lo[ne:]**2).mean()):5.2f}                    |'
        res[fam] = [angdiff(r['pred'], s.true_pred), r['chi2'], None, lo]
        if faultless:
            r0 = search(s, s.yt, fam, 12)
            line += f' {angdiff(r0["pred"], s.true_pred):+7.2f}  {r0["chi2"]:8.2f}'
            res[fam][2] = angdiff(r0['pred'], s.true_pred)
        out(line)
    return res

if __name__ == '__main__':
    def out(s): print(s, flush=True)
    set_truth_real()
    G = std_grid()
    out('The early sightings\' dates, from his equations of condition (section 23):')
    w = check_dates(out)
    out(f'  largest difference of a cosine or sine from the print: {w:.4f}')
    out('The three-year figures\' dates (section 13): ' + ' '.join(f'{T0 + UNIT * k:.2f}' for k in range(-10, 11)))
    R = {}
    for which in ('mid', 'his'):
        for with1690 in (False, True):
            yrs = dates(which, with1690)
            y = np.array(([F1690] if with1690 else []) + list(EARLY_V.values()) + list(MODERN_V.values()))
            assert len(y) == len(yrs)
            s = setting_at(yrs, len(y) - 21); s.load(G); prepare(s)
            out(f'\nAdams\'s own figures at {"HIS OWN DATES" if which == "his" else "the middle of each printed year (the published run, made again)"}, {"with" if with1690 else "without"} Flamsteed\'s 1690 ({len(y)} dates; errors of 7 and 1.5 seconds as weights)')
            R[which, with1690] = table(s, y, out)
    a, b = R['mid', False], R['his', False]
    out('\nThe lines of expectations-dates.md (without Flamsteed\'s 1690, as the published figures):')
    out(f'  the published figures made again at mid-year dates: lv36 {a["lv36"][0]:+.2f} (published -2.95), ad37 {a["ad37"][0]:+.2f} (-3.77), lv {a["lv"][0]:+.2f} (-2.24), truec {a["truec"][0]:+.2f} (+5.42), truee {a["truee"][0]:+.2f} (+2.02); faultless lv36 {a["lv36"][2]:+.2f} (-6.99)')
    out(f'  T1 (lv36 at his dates within 1.5 of -2.95): {b["lv36"][0]:+.2f}: {"HELD" if abs(b["lv36"][0] + 2.95) < 1.5 else "FAILED"}')
    out(f'  T2 (further behind than -2.95): {"HELD" if b["lv36"][0] < -2.95 else "FAILED"}')
    out(f'  T3 (truec at his dates more than 3.0 ahead): {b["truec"][0]:+.2f}: {"HELD" if b["truec"][0] > 3.0 else "FAILED"}')
    out(f'  T4 (the faultless watch at his dates, lv36 within 0.5 of -6.99): {b["lv36"][2]:+.2f}: {"HELD" if abs(b["lv36"][2] + 6.99) < 0.5 else "FAILED"}')
    out(f'  T5 (lv36 on his figures more than 2.0 ahead of lv36 on the faultless watch): {b["lv36"][0] - b["lv36"][2]:+.2f}: {"HELD" if b["lv36"][0] - b["lv36"][2] > 2.0 else "FAILED"}')
