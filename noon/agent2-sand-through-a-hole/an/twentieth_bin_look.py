"""twentieth_bin_look.py RUNS-FOLDER SCORE-13 : a look made after the plain reader's narrow look of 8 December.  It counted, from the page's
two tables, TWENTY bins with stiff rolling in some places only, eleven of them with a stiff mouth; sheet 13 speaks of nineteen and ten.
The reader is right: the sheet's list (and so score13.py's) lacks one bin of sheet 10, the one with stiff rolling in the wedges, the mouth
and the inner ring (Q-HMN).  My mistake in typing the list; the sheet is sealed and stays as it is.  Here: that bin's own figures, taken
as score13.py takes them (the rate between pauses, the speed of the discs as they pass, from the discs after the first 300; the mean of
the runs), and what each of the sheet's six lines would read with twenty bins, eleven of them with a stiff mouth."""
import sys, glob, math, re, numpy as np
R = sys.argv[1].rstrip('/') + '/'; STONE = math.sqrt(8.0)
def runs(cond):
    out = []
    for p in sorted(glob.glob(R + cond + '/s*.exits')):
        if 'ended' not in open(p[:-6] + '.log').read(): continue
        E = np.loadtxt(p, ndmin=2)
        if E.shape[0] < 3300: continue
        E = E[300:]; g = np.diff(E[:, 0]); b = g[g < 1.0]; out.append((len(b) / float(b.sum()), float(E[:, 3].mean()), E.shape[0]))
    return out
def ms(v): v = np.asarray(v, float); return float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v)))
lo, hi = runs('Q-HMN-low'), runs('Q-HMN-high'); rl, rh = ms([x[0] for x in lo]), ms([x[0] for x in hi]); vl, vh = ms([x[1] for x in lo]), ms([x[1] for x in hi])
q = rh[0] / rl[0]; qe = q * math.hypot(rl[1] / rl[0], rh[1] / rh[0]); s = vh[0] / vl[0]; se = s * math.hypot(vl[1] / vl[0], vh[1] / vh[0]); th = q / s; the = th * math.hypot(qe / q, se / s)
print('Q-HMN     mouth stiff  (%d and %d runs)  rate %6.2f +- %.2f -> %6.2f +- %.2f, times %.3f +- %.3f; speed %.3f +- %.3f -> %.3f +- %.3f, times %.3f +- %.3f; thicker by %.3f +- %.3f; speed at 2,000 over the stone\'s %.3f' % (len(lo), len(hi), rl[0], rl[1], rh[0], rh[1], q, qe, vl[0], vl[1], vh[0], vh[1], s, se, th, the, vl[0] / STONE))
print('FIG q %.7f\nFIG s %.7f\nFIG th %.7f\nFIG stone %.7f' % (q, s, th, vl[0] / STONE))
# the nineteen, from the sealed score's own table (three places)
B = {}
for l in open(sys.argv[2], encoding='utf-8'):
    m = re.match(r'(\S+)\s+mouth (stiff|free)\s+rate .*?times ([\d.]+) \+- [\d.]+; speed .*?times ([\d.]+) \+- [\d.]+; thicker by ([\d.]+) \+- [\d.]+; speed at 2,000 over the stone\'s ([\d.]+)', l)
    if m: B[m.group(1)] = dict(kind=m.group(2), q=float(m.group(3)), s=float(m.group(4)), th=float(m.group(5)), st=float(m.group(6)))
assert len(B) == 19 and 'Q-HMN' not in B; B['Q-HMN'] = dict(kind='stiff', q=round(q, 3), s=round(s, 3), th=round(th, 3), st=round(vl[0] / STONE, 3))
def ranks(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2.0 + 1
        i = j + 1
    return r
def rho(names): return float(np.corrcoef(ranks([B[c]['q'] for c in names]), ranks([B[c]['s'] for c in names]))[0, 1])
all20 = list(B); old19 = [c for c in all20 if c != 'Q-HMN']; sm = [c for c in all20 if B[c]['kind'] == 'stiff']; ten = [c for c in all20 if c.startswith('Q-')]
print('with twenty bins (the table\'s three places for the nineteen):')
print('FIG n1 %d   (of %d between 0.97 and 1.07 times as thick; the sheet: at least 16 of 19)' % (sum(1 for c in all20 if 0.97 <= B[c]['th'] <= 1.07), len(all20)))
print('FIG n2 %d   (of %d thicker than 1.00)' % (sum(1 for c in all20 if B[c]['th'] > 1.0), len(all20)))
print('FIG hi3 %.3f   (the highest speed over the stone\'s among the %d bins with a stiff mouth; the sheet: under 1.12 in all ten)' % (max(B[c]['st'] for c in sm), len(sm)))
print('FIG rho20 %.7f   (rank correlation of the rate\'s ratio and the speed\'s over the twenty; over the nineteen by the same three places %.3f)' % (rho(all20), rho(old19)))
print('FIG rho10 %.7f   (over the ten bins of sheet 10 alone, of which I had seen no speed; the nine of them in the sheet gave 0.800)' % rho(ten))
print('FIG smin %.3f   (the lowest speed ratio of the twenty)' % min(B[c]['s'] for c in all20))
print('FIG th_lo %.3f\nFIG th_hi %.3f   (the stream\'s thickening, lowest and highest of the twenty)' % (min(B[c]['th'] for c in all20), max(B[c]['th'] for c in all20)))
print('FIG ten_th_lo %.3f\nFIG ten_th_hi %.3f   (the same over sheet 10\'s ten)' % (min(B[c]['th'] for c in ten), max(B[c]['th'] for c in ten)))
big = sum(1 for c in all20 if (B[c]['s'] - 1) > (B[c]['th'] - 1)); print('FIG big %d   (bins of the twenty in which the gain in speed is the larger part of the gain in rate)' % big)
