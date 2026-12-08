"""score10.py RUNS-FOLDER : the score of sheet 10 (expectations-10.md).  The bin of sheets 2, 8 and 9, run with sheet 9's program with the
resistance to rolling of 0.3 in every pair and every three of the four places within 20 of the hole's middle: H the wedges, M the mouth
(under 4), N the inner ring (4 to 8), U the outer ring (8 to 20); far above (beyond 20) rolls freely in all of them.  The sets are Q-HM,
Q-HN, Q-HU, Q-MN, Q-MU, Q-NU and Q-HMN, Q-HMU, Q-HNU, Q-MNU.  The reckoning is score9.py's: the rate (discs a time unit after the first
300, gaps of 15 time units or more left out; the mean of the runs with its error), the rate BETWEEN PAUSES (every gap of a time unit or
more left out), and n as the logarithm to the base 2 of the higher filling's rate over the lower's.  The same is printed for the sets of
sheets 2 and 9 that complete the sixteen combinations (none; each place alone; all four, which is sheet 9's "everywhere but far above"),
and for all five places; no line scores those.
A set counts with two runs or more at each filling.  Line 11 looks at each pair and each three that contains it (twelve couples): it holds
if in none of them the three's n is higher than the pair's by more than 0.05; it is void if a set is missing and no couple that is there
breaks it.  Line 13 fails as soon as one set that counts has its two powers on different sides of 0.14; it is void only if none does and a
set is missing."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'; TH = 0.14
def ended(p): return 'ended' in open(p + '.log').read()
def rates(p, skip=300):
    try: E = np.loadtxt(p + '.exits', ndmin=2)
    except Exception: return None
    if E.shape[0] < skip + 200: return None
    g = np.diff(E[skip:, 0]); a = g[g < 15.0]; b = g[g < 1.0]; return len(a) / float(np.sum(a)), len(b) / float(np.sum(b)), int((g >= 1.0).sum()), int((g >= 15.0).sum())
def one(cond):
    v = [rates(p[:-6]) for p in sorted(glob.glob(R + cond + '/s*.exits')) if ended(p[:-6])]; v = [x for x in v if x is not None]
    if len(v) < 2: return None
    a = np.array([x[:2] for x in v]); se = a.std(axis=0, ddof=1) / math.sqrt(len(v)); return dict(r=float(a[:, 0].mean()), rse=float(se[0]), b=float(a[:, 1].mean()), bse=float(se[1]), k=len(v), pauses=sum(x[2] for x in v), stops=sum(x[3] for x in v))
def power(lo, hi, key, kse):
    return math.log(hi[key] / lo[key]) / math.log(2), math.sqrt((lo[kse] / lo[key]) ** 2 + (hi[kse] / hi[key]) ** 2) / math.log(2)
NAME = {'H': 'the wedges', 'M': 'the mouth', 'N': 'the inner ring', 'U': 'the outer ring'}
PAIRS = ('HM', 'HN', 'HU', 'MN', 'MU', 'NU'); THREES = ('HMN', 'HMU', 'HNU', 'MNU')
SETS = [('Q-' + c, 'resistance in ' + ' and '.join(NAME[p] for p in c)) for c in PAIRS] + [('Q-' + c, 'resistance in ' + ', '.join(NAME[p] for p in c)) for c in THREES]
OTHER = [('S-base', 'none of the four (sheet 2)')] + [('P-only-' + p, NAME[p] + ' alone (sheet 9)') for p in 'HMNU'] + [('P-but-F', 'all four (sheet 9: everywhere but far above)'), ('S-mur0.3', 'all four and far above (sheet 2)')]
P = {}
for c, what in SETS + OTHER:
    lo, hi = one(c + '-low'), one(c + '-high')
    if lo is None or hi is None: print('%-9s %-60s not enough runs' % (c, what)); P[c] = None; continue
    n, nse = power(lo, hi, 'r', 'rse'); nb, nbse = power(lo, hi, 'b', 'bse'); P[c] = dict(n=n, nse=nse, nb=nb, nbse=nbse, lo=lo, hi=hi)
    print('%-9s %-60s\n     2,000 discs (%d runs): rate %6.2f +- %.2f; between pauses %6.2f +- %.2f; gaps of a time unit or more %d, of 15 or more %d' % (c, what, lo['k'], lo['r'], lo['rse'], lo['b'], lo['bse'], lo['pauses'], lo['stops']))
    print('     4,000 discs (%d runs): rate %6.2f +- %.2f; between pauses %6.2f +- %.2f; gaps of a time unit or more %d, of 15 or more %d' % (hi['k'], hi['r'], hi['rse'], hi['b'], hi['bse'], hi['pauses'], hi['stops']))
    print('     n = %+.3f +- %.3f; between pauses n = %+.3f +- %.3f' % (n, nse, nb, nbse))
lines = []
def line(k, text, value, held, enough=True):
    lines.append((k, 'VOID' if not enough else ('HELD' if held else 'FAILED'))); print('%2d. %-6s %s\n           %s' % (k, lines[-1][1], text, value))
def nline(k, c, above, text):
    q = P['Q-' + c]; line(k, text, '-' if q is None else 'n = %+.3f +- %.3f (between pauses %+.3f +- %.3f); %.1f errors from %.2f' % (q['n'], q['nse'], q['nb'], q['nbse'], abs(q['n'] - TH) / max(q['nse'], 1e-9), TH), q is not None and ((q['n'] > TH) if above else (q['n'] < TH)), q is not None)
nline(1, 'HM', True, 'the wedges and the mouth: n is over 0.14')
nline(2, 'MU', True, 'the mouth and the outer ring: n is over 0.14')
nline(3, 'MN', False, 'the mouth and the inner ring: n is under 0.14')
nline(4, 'HN', False, 'the wedges and the inner ring: n is under 0.14')
nline(5, 'HU', False, 'the wedges and the outer ring: n is under 0.14')
nline(6, 'NU', False, 'the two rings: n is under 0.14')
nline(7, 'HNU', False, 'the wedges and the two rings: n is under 0.14')
nline(8, 'MNU', False, 'the mouth and the two rings: n is under 0.14')
nline(9, 'HMN', False, 'the wedges, the mouth and the inner ring: n is under 0.14')
nline(10, 'HMU', False, 'the wedges, the mouth and the outer ring: n is under 0.14')
couples = [(a, b) for a in PAIRS for b in THREES if set(a) <= set(b)]; there = [(a, b) for a, b in couples if P['Q-' + a] is not None and P['Q-' + b] is not None]; broke = [(a, b, P['Q-' + b]['n'] - P['Q-' + a]['n']) for a, b in there if P['Q-' + b]['n'] - P['Q-' + a]['n'] > 0.05]
line(11, 'a third place never makes it worse: in none of the twelve couples of a pair and a three that contains it is the three\'s n higher than the pair\'s by more than 0.05', ('broken by: ' + ', '.join('%s to %s (%+.3f)' % x for x in broke)) if broke else ('%d couples, the greatest rise %+.3f' % (len(there), max([P['Q-' + b]['n'] - P['Q-' + a]['n'] for a, b in there] or [0])) if there else '-'), len(there) == 12 and not broke, len(there) == 12 or bool(broke))
pr = [(P['Q-' + c]['n'], c) for c in PAIRS if P['Q-' + c] is not None]; ok = len(pr) == 6
line(12, 'of the six pairs, the one with the lowest n has the inner ring in it', '-' if not ok else 'the lowest: %s (%+.3f); the six: %s' % (min(pr)[1], min(pr)[0], ', '.join('%s %+.3f' % (c, n) for n, c in pr)), ok and 'N' in min(pr)[1], ok)
okall = all(P[c] is not None for c, _ in SETS); side = [c for c, _ in SETS if P[c] is not None and (P[c]['n'] > TH) != (P[c]['nb'] > TH)]
line(13, 'for each of the ten sets the rate between pauses puts n on the same side of 0.14 as the whole rate does', ('on different sides: ' + ', '.join(side)) if side else ('the same side in all ten' if okall else '-'), okall and not side, okall or bool(side))
h = sum(1 for _, s in lines if s == 'HELD'); f = sum(1 for _, s in lines if s == 'FAILED'); v = sum(1 for _, s in lines if s == 'VOID')
print('SCORE: %d lines; %d held, %d failed, %d void' % (len(lines), h, f, v))
