# lim3.py: the enclosure once more, faster, keeping the kept points so that any bound on the eccentricity can be laid on afterwards.
# Part (a), nothing mended: the eastern side, ratio by ratio, with the eccentricity held to 1/8 and to 1/5 (his page 249 and the
#   Comptes rendus of 31 August 1846 have 335 degrees with 1/8 and "245", that is 345, with 1/5).
# Part (b) is run only with the argument "mends": the same with each slip put right.
# Run: nice -n 15 ~/ipd/.venv/bin/python -I -B lim3.py [mends] > ../out/lim3[-mends].out
import os, sys, json
import numpy as np
H = os.path.expanduser
sys.path.insert(0, H('~/limits/src'))
from mends import formulas, TOL, NEPTUNE
from lim2 import pol, place_v, A_U

BETA = np.arange(-1.6, 1.6001, 0.005); MASS = np.arange(0.30, 2.5001, 0.0025); BB, MM = np.meshgrid(BETA, MASS, indexing='ij')
ALL32 = [i for i in range(33) if i != 24]; ORDER = [0, 1, 32, 3, 6, 2, 4, 5] + [i for i in ALL32 if i not in (0, 1, 32, 3, 6, 2, 4, 5)]
GAMMAS = np.round(np.arange(-0.60, 2.4001, 0.025), 3)

def kept(F, Hc, Lc, g):
    ok = np.ones(BB.shape, bool)
    for i in ORDER:
        ok &= np.abs(pol(F[i + 1][0], g, BB) + MM * pol(F[i + 1][1], g, BB)) <= TOL[i] + 1e-9
        if not ok.any(): return None
    b, m = BB[ok], MM[ok]; pl = place_v(m, g, b, Hc, Lc); return dict(b=b, m=m, v=pl['v'], e=pl['e'])

def enclosure(F, Hc, Lc):
    return {float(g): kept(F, Hc, Lc, float(g)) for g in GAMMAS}

def ends(E, emax=None):
    """Over the whole enclosure: (west, east, gamma range, where). With emax, only points whose eccentricity does not pass it."""
    west = east = None; live = []
    for g in sorted(E):
        R = E[g]
        if R is None: continue
        sel = np.ones(len(R['v']), bool) if emax is None else R['e'] <= emax
        if not sel.any(): continue
        live.append(g); v = R['v'][sel]; i, j = v.argmin(), v.argmax()
        if west is None or v[i] < west[0]: west = (float(v[i]), g, float(R['b'][sel][i]), float(R['m'][sel][i]), float(R['e'][sel][i]))
        if east is None or v[j] > east[0]: east = (float(v[j]), g, float(R['b'][sel][j]), float(R['m'][sel][j]), float(R['e'][sel][j]))
    return dict(west=west, east=east, g_lo=live[0], g_hi=live[-1]) if live else None

def holds(E, lon, emax=None, tol=0.05):
    """Is there a kept point within tol degrees of this longitude (with the eccentricity bound, if any)?"""
    for g in sorted(E):
        R = E[g]
        if R is None: continue
        sel = np.abs(R['v'] - lon) <= tol
        if emax is not None: sel &= R['e'] <= emax
        if sel.any(): return True
    return False

def tell(lab, E, out):
    Z = ends(E)
    if Z is None: out(f'  {lab}: no point keeps his tolerances at any ratio'); return None
    Z8 = ends(E, 1 / 8); Z5 = ends(E, 1 / 5)
    out(f"  {lab}: the ratio from {0.51 + 0.02 * Z['g_lo']:.4f} to {0.51 + 0.02 * Z['g_hi']:.4f} (mean distance {A_U / (0.51 + 0.02 * Z['g_hi']):.2f} to {A_U / (0.51 + 0.02 * Z['g_lo']):.2f}); the western tangent {Z['west'][0]:.2f} (gamma {Z['west'][1]:+.3f}, beta {Z['west'][2]:+.3f}, m' {Z['west'][3]:.3f}, e {Z['west'][4]:.3f}); the eastern with no bound on the eccentricity {Z['east'][0]:.2f}"
        + (f"; with it held to 1/8: {Z8['west'][0]:.2f} to {Z8['east'][0]:.2f} (the east at gamma {Z8['east'][1]:+.3f}, beta {Z8['east'][2]:+.3f}, m' {Z8['east'][3]:.3f})" if Z8 else '; with it held to 1/8: nothing') + (f"; to 1/5: {Z5['west'][0]:.2f} to {Z5['east'][0]:.2f}" if Z5 else '; to 1/5: nothing'))
    return dict(all=Z, e8=Z8, e5=Z5)

if __name__ == '__main__':
    def out(s=''): print(s, flush=True)
    J = {}
    if len(sys.argv) < 2:
        F, Hc, Lc = formulas(); E = enclosure(F, Hc, Lc)
        out('(a) Nothing mended. The enclosure by his printed formulas and tolerances, every condition but (25).'); J['none'] = tell('his figures as printed', E, out)
        out('    ratio by ratio: gamma, ratio, mean distance | longitude least and greatest | greatest with the eccentricity held to 1/8 | to 1/5 | the least eccentricity in the set, the eccentricity at the greatest longitude')
        for g in sorted(E):
            R = E[g]
            if R is None: continue
            s8 = R['e'] <= 1 / 8; s5 = R['e'] <= 1 / 5; j = R['v'].argmax()
            out(f"    {g:+.3f} {0.51 + 0.02 * g:.4f} {A_U / (0.51 + 0.02 * g):6.2f} | {R['v'].min():7.2f} {R['v'].max():7.2f} | " + (f"{R['v'][s8].max():7.2f}" if s8.any() else '   none') + ' | ' + (f"{R['v'][s5].max():7.2f}" if s5.any() else '   none') + f" | {R['e'].min():.3f} {R['e'][j]:.3f}")
        out("    with the ratio held inside the span of his six pairs (gamma from -1 to +1) and the eccentricity to 1/8, 1/5:")
        Ein = {g: R for g, R in E.items() if -1.0 <= g <= 1.0}; Z8, Z5, Z0 = ends(Ein, 1 / 8), ends(Ein, 1 / 5), ends(Ein)
        out(f"      west {Z0['west'][0]:.2f}; east with 1/8: {Z8['east'][0]:.2f}; with 1/5: {Z5['east'][0]:.2f}; with no bound: {Z0['east'][0]:.2f}"); J['inside'] = dict(all=Z0, e8=Z8, e5=Z5)
        out("    the eccentricity at which the eastern end first reaches 335 and 345 (all ratios), and the eastern end for a run of bounds:")
        for em in (0.06, 0.07, 0.08, 0.09, 0.10, 0.11, 0.12, 0.125, 0.13, 0.14, 0.15, 0.16, 0.18, 0.20, 0.22):
            Ze = ends(E, em); out(f"      e up to {em:.3f}: east {Ze['east'][0]:7.2f} (gamma {Ze['east'][1]:+.3f}); inside his pairs: " + (f"{ends(Ein, em)['east'][0]:7.2f}" if ends(Ein, em) else 'none'))
        out(f"    is his announced place (326.53) inside: {holds(E, 326.53)}; Neptune's (" + f"{NEPTUNE:.2f}): {holds(E, NEPTUNE)}")
        json.dump(J, open(H('~/limits/out/lim3.json'), 'w'), indent=1, default=float)
    else:
        out("(b) Each slip put right, and all three that enter (the slip of the last step comes after the formulas and does not enter).")
        for lab, kw in (('his figures as printed', {}), ('the number for 1771 right', dict(y71=True)), ('the entry of 1756 right', dict(tab=True)), ('the total of the fifth equation right', dict(k5=True)),
                        ('1771 and 1756 right', dict(y71=True, tab=True)), ('the total and 1771 right', dict(k5=True, y71=True)), ('the total and 1756 right', dict(k5=True, tab=True)), ('all three right', dict(k5=True, tab=True, y71=True))):
            F, Hc, Lc = formulas(**kw); E = enclosure(F, Hc, Lc); Z = tell(lab, E, out); Ein = {g: R for g, R in E.items() if -1.0 <= g <= 1.0}; Zi = ends(Ein); Zi8 = ends(Ein, 1 / 8)
            out(f"      inside his pairs: " + (f"west {Zi['west'][0]:.2f}, east {Zi['east'][0]:.2f}" + (f", east with 1/8 {Zi8['east'][0]:.2f}" if Zi8 else ', nothing with 1/8') if Zi else 'nothing') + f" | holds his announced place (326.53): {holds(E, 326.53)}; with e to 1/8: {holds(E, 326.53, 1 / 8)} | holds Neptune ({NEPTUNE:.2f}): {holds(E, NEPTUNE)}; with e to 1/8: {holds(E, NEPTUNE, 1 / 8)}")
            from mends import left
            ANN = (1.072714, 1.02925, -0.65030); r = left(F, ANN[1], ANN[2], ANN[0]); bad = [(i + 1, round(float(r[i]), 1)) for i in range(33) if i != 24 and abs(r[i]) > TOL[i]]
            out(f"      at his announced solution: (7) = {r[6]:+.1f}, (4) = {r[3]:+.1f}, (1) = {r[0]:+.1f}, (2) = {r[1]:+.1f}; conditions past their tolerance there: {bad if bad else 'none'}")
            J[lab] = dict(Z=Z, inside=dict(all=Zi, e8=Zi8), ann=holds(E, 326.53), nep=holds(E, NEPTUNE), ann8=holds(E, 326.53, 1 / 8), nep8=holds(E, NEPTUNE, 1 / 8), at_ann=dict(c7=float(r[6]), c4=float(r[3]), c1=float(r[0]), c2=float(r[1]), bad=bad))
        json.dump(J, open(H('~/limits/out/lim3-mends.json'), 'w'), indent=1, default=float)
