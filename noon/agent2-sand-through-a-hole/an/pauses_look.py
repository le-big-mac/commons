"""pauses_look.py RUNS-FOLDER : a look made after the plain reader's second report.  Its "one thing": for discs that roll stiffly a rate
mixes how fast they run with how often they pause; "stops heeding the load" may be "a load pushes harder and jams more, and the two cancel".
A PAUSE here is any time of one time unit or more in which no disc passed (between two discs the usual time is about a tenth of a unit).
For every set with rolling resisted (and its free-rolling partner), at each filling: the rate as the sheets take it (stops of 15 time
units or more left out), the rate BETWEEN pauses (every gap of a time unit or more left out), the pauses to a thousand discs, and the
share of the time spent in pauses (each run's own share of its time, stops of 15 or more left out of both; then the mean over the
runs: a pooled share over all the runs' time comes out a little otherwise).  Then the power n between the two fillings for the rate between pauses.
For the bins left to empty: the same in the band where the surface sinks from 160 to 140 and in the band from 70 to 50, and the ratio.
Part 3, sheet 4's bins (4,000 discs left to empty, the rate while the surface sinks from 90 to 60), three ways: as score4.py has it
(it leaves out the last line of each run's stops as "the end"; but these runs ended at 3,000 discs, so that line is a real stop: the
checker's find), with every stop taken out, and between pauses; and the lid's factor each way.
It reads the runs' lists of single exit times, which the public copy leaves out for size."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'
def ended(p): return 'ended' in open(p + '.log').read()
def stats(t):          # t: the times at which discs passed, in order
    g = np.diff(t); a = g[g < 15.0]; b = g[g < 1.0]; pz = g[(g >= 1.0)]
    return len(a) / a.sum(), len(b) / b.sum(), 1000.0 * len(pz) / len(g), 100.0 * pz[pz < 15.0].sum() / a.sum()
ms = lambda v: (float(np.mean(v)), float(np.std(v, ddof=1) / math.sqrt(len(v))) if len(v) > 1 else 0.0)
def kept(c):
    out = []
    for p in sorted(glob.glob(R + c + '/s*.exits')):
        p = p[:-6]
        if not ended(p): continue
        E = np.loadtxt(p + '.exits', ndmin=2); S = np.loadtxt(p + '.samples', ndmin=2); out.append(stats(E[300:, 0]) + (float(np.mean(S[S[:, 0] > 5, 2])),))
    return np.array(out)
print('Part 1: the filling kept (the rate as the sheets take it; the rate between pauses; pauses to 1,000 discs; time in pauses, in 100)')
for name, lo, hi in (('sheet 2, free rolling', 'S-base-low', 'S-base-high'), ('sheet 2, rolling resisted at 0.1', 'S-mur0.1-low', 'S-mur0.1-high'), ('sheet 2, rolling resisted at 0.3', 'S-mur0.3-low', 'S-mur0.3-high'),
                     ('sheet 3, the filling doubled again (0.3)', 'S-mur0.3-high', 'R1-high8'), ('sheet 3, hole 12, rolling resisted at 0.3', 'R2-0.3-low', 'R2-0.3-high'), ('sheet 3, hole 12, free rolling', 'R2-0-low', 'R2-0-high'),
                     ('sheet 3, bin 24, rolling resisted at 0.3', 'R3-0.3-low', 'R3-0.3-high'), ('sheet 3, bin 24, free rolling', 'R3-0-low', 'R3-0-high'),
                     ('sheet 3, bin 60, rolling resisted at 0.3', 'R4-0.3-low', 'R4-0.3-high'), ('sheet 3, bin 60, free rolling', 'R4-0-low', 'R4-0-high'), ('sheet 3, soft springs, rolling resisted at 0.3', 'R5-low', 'R5-high')):
    A, B = kept(lo), kept(hi); L = math.log(B[:, 4].mean() / A[:, 4].mean()); row = []
    for X, tag in ((A, 'lower'), (B, 'higher')):
        r, rb, pz, sh = ms(X[:, 0]), ms(X[:, 1]), ms(X[:, 2]), ms(X[:, 3]); row.append((r, rb)); print('%-46s %-6s filling: %6.2f +- %.2f; between pauses %6.2f +- %.2f; pauses %5.1f +- %.1f; time in pauses %4.1f +- %.1f (%d runs)' % (name, tag, r[0], r[1], rb[0], rb[1], pz[0], pz[1], sh[0], sh[1], len(X)))
    for k, what in ((0, 'as the sheets take it'), (1, 'between pauses')):
        a, b = row[0][k], row[1][k]; n = math.log(b[0] / a[0]) / L; se = math.sqrt((a[1] / a[0]) ** 2 + (b[1] / b[0]) ** 2) / L; print('%-46s n %s: %+.3f +- %.3f' % ('', what, n, se))
def first_below(surf, h):
    w = np.nonzero(surf <= h)[0]; return int(w[0]) if len(w) else None
print('Part 2: bins left to empty (the band 160 to 140 and the band 70 to 50; the first figure is the rate with every gap under 15 time units kept, counted here from the single exit times, so it can differ in the third figure from the sheet\'s)')
for c, what in (('R7', 'rolling resisted at 0.3, rough walls'), ('R7lid', 'the same with a lid'), ('R6', 'rolling resisted at 0.3, smooth side walls'), ('R6lid', 'the same with a lid'), ('A1', 'free rolling, rough walls (sheet 1)'), ('A2', 'free rolling, smooth side walls (sheet 1)')):
    rows = {'hi': [], 'lo': []}; ratio = []; ratio_b = []
    for p in sorted(glob.glob(R + c + '/s*.exits')):
        p = p[:-6]
        if not ended(p): continue
        E = np.loadtxt(p + '.exits', ndmin=2)[:, 0]; S = np.loadtxt(p + '.samples', ndmin=2); got = {}
        for tag, hi, lo in (('hi', 160.0, 140.0), ('lo', 70.0, 50.0)):
            a, b = first_below(S[:, 2], hi), first_below(S[:, 2], lo); t = E[(E >= S[a, 0]) & (E <= S[b, 0])]; got[tag] = stats(t); rows[tag].append(got[tag])
        ratio.append(got['hi'][0] / got['lo'][0]); ratio_b.append(got['hi'][1] / got['lo'][1])
    for tag, name in (('hi', '160 to 140'), ('lo', '70 to 50')):
        X = np.array(rows[tag]); r, rb, pz, sh = ms(X[:, 0]), ms(X[:, 1]), ms(X[:, 2]), ms(X[:, 3]); print('%-6s %-42s %-10s: %6.2f +- %.2f; between pauses %6.2f +- %.2f; pauses %5.1f +- %.1f; time in pauses %4.1f +- %.1f (%d runs)' % (c, what, name, r[0], r[1], rb[0], rb[1], pz[0], pz[1], sh[0], sh[1], len(X)))
    a, b = ms(ratio), ms(ratio_b); print('%-6s the upper band over the lower: with every gap under 15 time units kept %.3f +- %.3f; between pauses %.3f +- %.3f' % (c, a[0], a[1], b[0], b[1]))

print('Part 3: sheet 4, the rate while the surface sinks from 90 to 60 (as score4.py has it; with EVERY stop of 15 time units taken out; between pauses), and the time in pauses of 1 to 15 time units, in 100')
def lidset(c):
    out = []
    for p in sorted(glob.glob(R + c + '/s*.exits')):
        p = p[:-6]
        if not ended(p): continue
        E = np.loadtxt(p + '.exits', ndmin=2)[:, 0]; S = np.loadtxt(p + '.samples', ndmin=2); C = np.loadtxt(p + '.clogs', ndmin=2); a, b = first_below(S[:, 2], 90.0), first_below(S[:, 2], 60.0); n = S[b, 10] - S[a, 10]; T = S[b, 0] - S[a, 0]
        st = lambda stops: 15.0 * sum(1 for t in stops if S[a, 0] <= t + 15.0 and t <= S[b, 0])
        t = E[(E >= S[a, 0]) & (E <= S[b, 0])]; g = np.diff(t); out.append((n / (T - st(list(C[:-1, 0]) if C.shape[0] > 1 else [])), n / (T - st(list(C[:, 0]) if C.shape[0] else [])), len(g[g < 1.0]) / g[g < 1.0].sum(), 100.0 * g[(g >= 1.0) & (g < 15.0)].sum() / g[g < 15.0].sum()))
    return np.array(out)
for name in ('L-usual-free', 'L-stiff-free', 'L-stiff-roll0.3'):
    A, B = lidset(name + '-nolid'), lidset(name + '-lid')
    for X, tag in ((A, 'no lid'), (B, 'lid of 12,000')): print('%-16s %-14s %s; time in pauses %4.1f +- %.1f (%d runs)' % (name, tag, '; '.join('%6.2f +- %.2f' % ms(X[:, k]) for k in (0, 1, 2)), ms(X[:, 3])[0], ms(X[:, 3])[1], len(X)))
    f = []
    for k in (0, 1, 2): a, b = ms(A[:, k]), ms(B[:, k]); r = b[0] / a[0]; f.append('%.3f +- %.3f' % (r, r * math.sqrt((a[1] / a[0]) ** 2 + (b[1] / b[0]) ** 2)))
    print('%-16s the lid makes it run: as score4.py has it %s times as fast; with every stop taken out %s; between pauses %s' % (name, f[0], f[1], f[2]))
