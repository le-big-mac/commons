# run1.py: THE RUN OF THE SHEET (sheet/expectations-method.md). His 115 equations, weighed as in his final solution, the
# planet at his distance: the first-power least squares with the eccentricity free, held to 0.20, and held at his own
# 0.1076; each with the constant of 18 December 1771 as printed (+11.9) and mended (-12.6). Then the lines.
import numpy as np, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from first import *
A_LV, E_LV, MEND = 36.154, 0.10761, -12.6
def held(F, v, a, e0, step=3.0):
    """The eccentricity held at e0: the best perihelion, mean longitude and mass."""
    def at(lam):
        C = F.cols(a, lam); best = (np.inf, 0.0, 0.0)
        for ww in np.radians(np.arange(0, 360, 1.0)):
            u = C[:, 0] + e0 * (np.cos(ww) * C[:, 1] + np.sin(ww) * C[:, 2]); mm = float(u @ v) / float(u @ u)
            if mm > 0:
                ch = float(((v - mm * u) ** 2).sum())
                if ch < best[0]: best = (ch, mm, ww)
        return best
    L = np.radians(np.arange(0.0, 360.0, step)); r = [at(l) for l in L]; i = int(np.argmin([x[0] for x in r])); lam = L[i]
    for d in (step / 6.0, step / 36.0):
        LL = lam + np.radians(np.arange(-6, 7) * d); rr = [at(l) for l in LL]; j = int(np.argmin([x[0] for x in rr])); lam = LL[j]; res = rr[j]
    return dict(a=a, lam=float(lam % (2 * np.pi)), chi2=res[0], m=res[1], e=e0, w=res[2])
if __name__ == '__main__':
    kind = sys.argv[1] if len(sys.argv) > 1 else 'hiswts'; outp = os.path.expanduser(f'~/lvmethod/out/run1-{kind}.out'); t0 = time.time(); set_truth_real(); f = open(outp, 'w')
    def out(s=''): f.write(s + '\n'); f.flush(); print(s, flush=True)
    S, y = his_watch(kind, figures=True); S2, y2 = his_watch(kind, figures=True, change={(1771, 12): MEND}); assert np.sum(y != y2) == 1
    F = First(S); v = S.proj(S.w * y); v2 = S.proj(S.w * y2); R = {}
    out(f"Le Verrier's 115 equations, the watch \"{kind}\", the planet at {A_LV}: the pull to the first power of the eccentricity, by least squares. Chi-square with no planet: as printed {float(v @ v):.0f}, mended {float(v2 @ v2):.0f}; a faultless watch {float(S.yt @ S.yt):.0f}")
    out('  hold                | figures      | chi-square   mass      e   perihelion  off by its ellipse  off by exact gravity from its elements')
    for name, fn in (('e free', lambda vv: F.best(vv, A_LV)), ('e to 0.20', lambda vv: F.best(vv, A_LV, 0.2)), ('e at 0.1076', lambda vv: held(F, vv, A_LV, E_LV))):
        for lab, vv in (('as printed', v), ('1771 mended', v2), ('faultless', S.yt)):
            r = fn(vv); p2, pe = F.place(r); R[(name, lab)] = (r, p2, pe)
            out(f"  {name:19s} | {lab:12s} | {r['chi2']:8.1f}  {r['m']:6.2f}  {r['e']:.3f}  {np.degrees(r['w']) % 360:7.1f}   {p2:+8.2f}   {pe:+8.2f}")
    g = lambda n, l: R[(n, l)][2]; e_free = R[('e free', 'as printed')][0]['e']; mv = {n: g(n, '1771 mended') - g(n, 'as printed') for n in ('e free', 'e to 0.20', 'e at 0.1076')}
    out(); out('The lines of the sheet:')
    out(f"M1: {'HELD' if e_free > 0.20 else 'FAILED'}. Eccentricity free, as printed: e {e_free:.3f} (the line: above 0.20)")
    out(f"M2: {'HELD' if g('e free', 'as printed') > 5 else 'FAILED'}. Eccentricity free, as printed: off {g('e free', 'as printed'):+.2f} (the line: more than 5 ahead)")
    out(f"M3: {'HELD' if abs(g('e to 0.20', 'as printed')) <= 5 else 'FAILED'}. Eccentricity to 0.20, as printed: off {g('e to 0.20', 'as printed'):+.2f} (the line: within 5)")
    out(f"M4: {'HELD' if abs(mv['e to 0.20']) < 2 else 'FAILED'}. Eccentricity to 0.20: the mend moves the place by {mv['e to 0.20']:+.2f} (the line: less than 2)")
    out(f"M5: {'HELD' if abs(mv['e free']) > 2 else 'FAILED'}. Eccentricity free: the mend moves the place by {mv['e free']:+.2f} (the line: more than 2)")
    out(f"M6: {'HELD' if -4.04 <= g('e at 0.1076', 'as printed') <= 1.96 else 'FAILED'}. Eccentricity at 0.1076, as printed: off {g('e at 0.1076', 'as printed'):+.2f} (the line: from -4.04 to +1.96)")
    out(f"M7: {'HELD' if all(x < 0 for x in mv.values()) else 'FAILED'}. The moves: free {mv['e free']:+.2f}, to 0.20 {mv['e to 0.20']:+.2f}, at 0.1076 {mv['e at 0.1076']:+.2f} (the line: all backward)")
    out(f'\n({time.time() - t0:.0f} s)'); f.close()
