"""score2.py RUNS-FOLDER : the score of sheet 2 (expectations-2.md).  For each set of steady runs at two fillings: the rate at each (discs a
time unit after the first 300, stops left out, mean over the runs), the fillings' heights (the mean "surface" of the .samples files after the
opening), and the power n in rate ~ height^n between the two: n = ln(rate high / rate low) / ln(height high / height low), with its error
from the scatter of the runs.  A set counts with two runs or more at each filling."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'
def rate(p, skip=300):
    try: E = np.loadtxt(p + '.exits', ndmin=2)
    except Exception: return None
    if E.shape[0] < skip + 200: return None
    g = np.diff(E[skip:, 0]); g = g[g < 15.0]; return len(g) / float(np.sum(g))
def height(p):
    S = np.loadtxt(p + '.samples', ndmin=2); return float(np.mean(S[S[:, 0] > 5, 2])) if S.shape[0] > 10 else None
def one(cond):
    v = [(rate(p[:-8]), height(p[:-8])) for p in sorted(glob.glob(R + cond + '/s*.samples'))]; v = [x for x in v if x[0] is not None and x[1] is not None]
    if len(v) < 2: return None
    r = np.array([x[0] for x in v]); return float(r.mean()), float(r.std(ddof=1) / math.sqrt(len(r))), float(np.mean([x[1] for x in v])), len(v)
N = {}
for name in ('base', 'rough', 'kn1e4', 'kn1e6', 'kn1e7', 'mu0.2', 'mu0.8', 'mur0.1', 'mur0.3', 'en0.9', 'dt100', 'poly0.1'):
    lo, hi = one('S-%s-low' % name), one('S-%s-high' % name)
    if lo is None or hi is None: print('%-8s  not enough runs' % name); continue
    L = math.log(hi[2] / lo[2]); n = math.log(hi[0] / lo[0]) / L; se = math.sqrt((lo[1] / lo[0]) ** 2 + (hi[1] / hi[0]) ** 2) / L; N[name] = (n, se)
    print('%-8s  filling %5.1f: %6.2f +- %.2f (%d runs);  filling %5.1f: %6.2f +- %.2f (%d runs);  n = %+.3f +- %.3f' % (name, lo[2], lo[0], lo[1], lo[3], hi[2], hi[0], hi[1], hi[3], n, se))
lines = []
def line(k, text, value, held, enough=True):
    lines.append((k, 'VOID' if not enough else ('HELD' if held else 'FAILED'))); print('%2d. %-6s %s\n           %s' % (k, lines[-1][1], text, value))
def n(name): return N[name][0] if name in N else float('nan')
b = n('base'); have = lambda *a: all(x in N for x in a)
line(1, 'smooth side walls, filling kept the same: n is between 0.15 and 0.35', 'n = %.3f' % b, 0.15 <= b <= 0.35, have('base'))
line(2, 'rough walls: n is smaller than with smooth side walls by 0.03 or more', 'rough %.3f, smooth %.3f' % (n('rough'), b), n('rough') <= b - 0.03, have('base', 'rough'))
line(3, 'springs ten times stiffer (kn 1e6): n is under 0.8 of the base', 'n = %.3f, base %.3f, ratio %.2f' % (n('kn1e6'), b, n('kn1e6') / b if b else float('nan')), n('kn1e6') < 0.8 * b, have('base', 'kn1e6'))
line(4, 'springs a hundred times stiffer (kn 1e7): n is under 0.6 of the base', 'n = %.3f, ratio %.2f' % (n('kn1e7'), n('kn1e7') / b if b else float('nan')), n('kn1e7') < 0.6 * b, have('base', 'kn1e7'))
line(5, 'springs ten times softer (kn 1e4): n is over 1.2 of the base', 'n = %.3f, ratio %.2f' % (n('kn1e4'), n('kn1e4') / b if b else float('nan')), n('kn1e4') > 1.2 * b, have('base', 'kn1e4'))
line(6, 'rolling resistance 0.3: n is under half the base', 'n = %.3f, ratio %.2f' % (n('mur0.3'), n('mur0.3') / b if b else float('nan')), n('mur0.3') < 0.5 * b, have('base', 'mur0.3'))
line(7, 'rolling resistance 0.1: n is under 0.8 of the base', 'n = %.3f, ratio %.2f' % (n('mur0.1'), n('mur0.1') / b if b else float('nan')), n('mur0.1') < 0.8 * b, have('base', 'mur0.1'))
line(8, 'friction 0.8 gives a smaller n than friction 0.2', 'n(0.8) = %.3f, n(0.2) = %.3f' % (n('mu0.8'), n('mu0.2')), n('mu0.8') < n('mu0.2'), have('mu0.2', 'mu0.8'))
line(9, 'friction 0.2: n is over 1.2 of the base', 'n = %.3f, ratio %.2f' % (n('mu0.2'), n('mu0.2') / b if b else float('nan')), n('mu0.2') > 1.2 * b, have('base', 'mu0.2'))
line(10, 'half the time step: n within 0.04 of the base', 'n = %.3f, base %.3f' % (n('dt100'), b), abs(n('dt100') - b) <= 0.04, have('base', 'dt100'))
line(11, 'restitution 0.9 in place of 0.5: n within 0.05 of the base', 'n = %.3f' % n('en0.9'), abs(n('en0.9') - b) <= 0.05, have('base', 'en0.9'))
line(12, 'sizes 0.9 to 1.1 in place of 0.8 to 1.2: n within 0.05 of the base', 'n = %.3f' % n('poly0.1'), abs(n('poly0.1') - b) <= 0.05, have('base', 'poly0.1'))
h = sum(1 for _, s in lines if s == 'HELD'); f = sum(1 for _, s in lines if s == 'FAILED'); v = sum(1 for _, s in lines if s == 'VOID')
print('SCORE: %d lines; %d held, %d failed, %d void' % (len(lines), h, f, v))
