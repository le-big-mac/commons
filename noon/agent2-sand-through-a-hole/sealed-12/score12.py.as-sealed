"""score12.py FOLDER : the score of sheet 12 (expectations-12.md): a second program, written by another instance from a description in
words, with the resistance to rolling added.  FOLDER holds one file for each of its runs, rr-low-SEED.exits (2,000 discs) and
rr-high-SEED.exits (4,000 discs): one line for every disc that passed the hole, its first figure the time; lines beginning with # are
not read.  A run is counted if it has at least 3,300 such lines.  The rule for a rate is the one of every sheet from the second on: the
first 300 discs are left out; the rate is the number of gaps between one disc and the next over the time they take, with every gap of
15 time units or more left out (a stop, broken by taking the discs at the hole away); "between pauses" leaves out every gap of one time
unit or more.  For a set the mean of its runs, with the error of that mean from the runs' scatter.  n is the logarithm to the base two of
the rate with 4,000 discs over the rate with 2,000.  A set with fewer than two counted runs makes the lines that need it void."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'; MINE_B = 11.76
def rates(f, skip=300):
    try: t = np.array([float(l.split()[0]) for l in open(f) if l.strip() and not l.startswith('#')])
    except Exception: return None
    if len(t) < 3300: return None
    g = np.diff(t[skip:]); a = g[g < 15.0]; b = g[g < 1.0]; return len(a) / float(np.sum(a)), len(b) / float(np.sum(b)), int((g >= 1.0).sum()), int((g >= 15.0).sum())
def one(tag):
    F = sorted(glob.glob(R + 'rr-%s-*.exits' % tag)); v = [rates(f) for f in F]; short = sum(1 for x in v if x is None); v = [x for x in v if x is not None]
    print('%s: %d files, %d counted, %d with fewer than 3,300 discs passed or not readable' % ('2,000 discs' if tag == 'low' else '4,000 discs', len(F), len(v), short))
    for f, x in zip([f for f in F if rates(f) is not None], v): print('     %-22s rate %6.2f; between pauses %6.2f; gaps of a time unit or more %d, of 15 or more %d' % (f.split('/')[-1], x[0], x[1], x[2], x[3]))
    if len(v) < 2: return None
    a = np.array([x[:2] for x in v]); se = a.std(axis=0, ddof=1) / math.sqrt(len(v))
    return dict(r=float(a[:, 0].mean()), rse=float(se[0]), b=float(a[:, 1].mean()), bse=float(se[1]), k=len(v), pauses=sum(x[2] for x in v), stops=sum(x[3] for x in v), withstop=sum(1 for x in v if x[3] > 0))
def power(lo, hi, key, kse): return math.log(hi[key] / lo[key]) / math.log(2), math.sqrt((lo[kse] / lo[key]) ** 2 + (hi[kse] / hi[key]) ** 2) / math.log(2)
lo, hi = one('low'), one('high'); out = []
def line(k, text, value, held, enough): out.append('%2d. %s  %s  [%s]' % (k, 'VOID  ' if not enough else ('HELD  ' if held else 'FAILED'), text, value if enough else 'not enough runs'))
both = lo is not None and hi is not None
if lo is not None: print('2,000 discs (%d runs): rate %6.2f +- %.2f; between pauses %6.2f +- %.2f; gaps of a time unit or more %d, of 15 or more %d; runs with a stop %d' % (lo['k'], lo['r'], lo['rse'], lo['b'], lo['bse'], lo['pauses'], lo['stops'], lo['withstop']))
if hi is not None: print('4,000 discs (%d runs): rate %6.2f +- %.2f; between pauses %6.2f +- %.2f; gaps of a time unit or more %d, of 15 or more %d; runs with a stop %d' % (hi['k'], hi['r'], hi['rse'], hi['b'], hi['bse'], hi['pauses'], hi['stops'], hi['withstop']))
if both:
    n, nse = power(lo, hi, 'r', 'rse'); nb, nbse = power(lo, hi, 'b', 'bse'); print('n = %+.3f +- %.3f; between pauses n = %+.3f +- %.3f' % (n, nse, nb, nbse))
else: n = nse = nb = nbse = float('nan')
print()
line(1, 'The second program, rolling resisted: n by the whole rate is under 0.14.', 'n = %+.3f +- %.3f' % (n, nse), n < 0.14, both)
line(2, 'Between pauses its n is under 0.10.', 'n = %+.3f +- %.3f' % (nb, nbse), nb < 0.10, both)
line(3, 'With 2,000 discs its rate between pauses is within 8 in 100 of my program\'s %.2f.' % MINE_B, ('%.2f +- %.2f, %+.1f in 100' % (lo['b'], lo['bse'], 100 * (lo['b'] / MINE_B - 1))) if lo is not None else '', lo is not None and abs(lo['b'] / MINE_B - 1) < 0.08, lo is not None)
k = (lo['k'] if lo else 0) + (hi['k'] if hi else 0); w = (lo['withstop'] if lo else 0) + (hi['withstop'] if hi else 0)
line(4, 'At least half of its runs have a stop (no disc for 15 time units) after the first 300 discs.', '%d of %d runs' % (w, k), 2 * w >= k, both)
line(5, 'Its runs with 4,000 discs have more stops to a run than those with 2,000.', ('%.2f to a run against %.2f' % (hi['stops'] / hi['k'], lo['stops'] / lo['k'])) if both else '', both and hi['stops'] / hi['k'] > lo['stops'] / lo['k'], both)
print('\n'.join(out)); v = [o[4:10].strip() for o in out]
print('\nSCORE: %d lines; %d held, %d failed, %d void' % (len(out), v.count('HELD'), v.count('FAILED'), v.count('VOID')))
