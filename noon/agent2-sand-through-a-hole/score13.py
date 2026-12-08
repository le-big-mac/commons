"""score13.py RUNS-FOLDER [count] : the score of sheet 13 (expectations-13.md): how fast the discs pass through the hole in the nineteen bins
of sheets 9 and 10 whose passing speeds had not been looked at (stiff rolling in some places of the bin only).  No new run: every run's
list of passings holds, for each disc, the speed at which its centre crossed the level of the bottom.
For each bin and filling, as the mean of its runs (four) with the error of that mean, from the discs that passed after the first 300:
  the RATE between pauses (the gaps between one passing and the next over the time they take, every gap of a time unit or more left out);
  the SPEED: the mean of the discs' speeds as they passed (the measure of sheet 11's second look).
Then, for each bin, the 4,000-disc figure over the 2,000-disc one: the rate's ratio, the speed's ratio, and the rate's over the speed's,
which is how much THICKER the stream comes.  The stone: a stone let fall through half the hole's width (4) arrives at the square root of 8.
With "count" it prints only how many runs and discs each bin gives and nothing of speeds or rates."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'; COUNT = len(sys.argv) > 2 and sys.argv[2] == 'count'; STONE = math.sqrt(8.0)
STIFF_MOUTH = ('P-only-M', 'Q-HM', 'Q-MN', 'Q-MU', 'Q-HMU', 'Q-MNU', 'P-but-F', 'P-but-H', 'P-but-N', 'P-but-U')
FREE_MOUTH = ('P-only-H', 'P-only-N', 'P-only-U', 'P-only-F', 'Q-HN', 'Q-HU', 'Q-NU', 'Q-HNU', 'P-but-M')
def runs(cond):
    out = []
    for p in sorted(glob.glob(R + cond + '/s*.exits')):
        if 'ended' not in open(p[:-6] + '.log').read(): continue
        try: E = np.loadtxt(p, ndmin=2)
        except Exception: continue
        if E.shape[0] < 3300: continue
        E = E[300:]; g = np.diff(E[:, 0]); b = g[g < 1.0]; out.append((len(b) / float(b.sum()), float(E[:, 3].mean()), E.shape[0]))
    return out
def ms(v): v = np.asarray(v, float); return float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v)))
B = {}
for c in STIFF_MOUTH + FREE_MOUTH:
    lo, hi = runs(c + '-low'), runs(c + '-high')
    if COUNT: print('%-9s 2,000 discs: %d runs, discs used %s; 4,000 discs: %d runs, discs used %s' % (c, len(lo), ' '.join(str(x[2]) for x in lo), len(hi), ' '.join(str(x[2]) for x in hi))); continue
    if len(lo) < 2 or len(hi) < 2: print('%-9s not enough runs' % c); B[c] = None; continue
    rl, rh = ms([x[0] for x in lo]), ms([x[0] for x in hi]); vl, vh = ms([x[1] for x in lo]), ms([x[1] for x in hi])
    q = rh[0] / rl[0]; qe = q * math.hypot(rl[1] / rl[0], rh[1] / rh[0]); s = vh[0] / vl[0]; se = s * math.hypot(vl[1] / vl[0], vh[1] / vh[0]); th = q / s; the = th * math.hypot(qe / q, se / s)
    B[c] = dict(q=q, s=s, th=th, vl=vl[0]); kind = 'mouth stiff' if c in STIFF_MOUTH else 'mouth free '
    print('%-9s %s  rate %6.2f +- %.2f -> %6.2f +- %.2f, times %.3f +- %.3f; speed %.3f +- %.3f -> %.3f +- %.3f, times %.3f +- %.3f; thicker by %.3f +- %.3f; speed at 2,000 over the stone\'s %.3f' % (c, kind, rl[0], rl[1], rh[0], rh[1], q, qe, vl[0], vl[1], vh[0], vh[1], s, se, th, the, vl[0] / STONE))
if COUNT: sys.exit(0)
ok = [c for c in B if B[c] is not None]; allthere = len(ok) == 19; out = []
def line(k, text, value, held, enough): out.append('%2d. %s  %s  [%s]' % (k, 'VOID  ' if not enough else ('HELD  ' if held else 'FAILED'), text, value if enough else 'a bin without enough runs'))
def ranks(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2.0 + 1
        i = j + 1
    return r
n1 = sum(1 for c in ok if 0.97 <= B[c]['th'] <= 1.07); n2 = sum(1 for c in ok if B[c]['th'] > 1.0)
sm = [c for c in STIFF_MOUTH if B.get(c)]; fm = [c for c in FREE_MOUTH if B.get(c)]
hi3 = max((B[c]['vl'] / STONE for c in sm), default=float('nan')); lo6 = min((B[c]['vl'] / STONE for c in fm), default=float('nan'))
rq, rs = ranks([B[c]['q'] for c in ok]), ranks([B[c]['s'] for c in ok]); rho = float(np.corrcoef(rq, rs)[0, 1]) if len(ok) > 2 else float('nan'); smin = min((B[c]['s'] for c in ok), default=float('nan'))
print()
line(1, 'In at least 16 of the 19 bins the stream comes between 0.97 and 1.07 times as thick under twice the filling.', '%d of %d' % (n1, len(ok)), n1 >= 16, allthere)
line(2, 'In at least 16 of the 19 bins the stream comes thicker under twice the filling (more than 1.00 times).', '%d of %d' % (n2, len(ok)), n2 >= 16, allthere)
line(3, 'In all ten bins with a stiff mouth the discs pass, with 2,000 in the bin, at less than 1.12 times the stone\'s speed.', 'the highest %.3f' % hi3, hi3 < 1.12, len(sm) == 10)
line(4, 'Over the 19 bins the speed\'s ratio ranks as the rate\'s ratio does (rank correlation 0.8 or more).', 'rank correlation %.3f' % rho, rho >= 0.8, allthere)
line(5, 'In no bin do the discs pass more than 3 in 100 slower under twice the filling.', 'the lowest speed ratio %.3f' % smin, smin >= 0.97, allthere)
line(6, 'In all nine bins with a free mouth the discs pass, with 2,000 in the bin, at more than 1.08 times the stone\'s speed.', 'the lowest %.3f' % lo6, lo6 > 1.08, len(fm) == 9)
print('\n'.join(out)); v = [o[4:10].strip() for o in out]
print('\nSCORE: %d lines; %d held, %d failed, %d void' % (len(out), v.count('HELD'), v.count('FAILED'), v.count('VOID')))
