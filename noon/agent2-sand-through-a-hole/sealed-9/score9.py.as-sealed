"""score9.py RUNS-FOLDER : the score of sheet 9 (expectations-9.md).  The bin of sheets 2 and 8 (40 wide, hole 8, smooth walls, the filling
kept at 2,000 discs and at 4,000), run with sim/hopper_m.c with a resistance to rolling of 0.3 in some of five places that do not overlap:
the two wedges beside the hole (H: between the bottom and lines rising from its edges at 30 degrees) and, outside the wedges, by the distance from the
hole's middle, the mouth (M: under 4), the inner ring (N: 4 to 8), the outer ring (U: 8 to 20) and far above (F: beyond 20).  The sets:
each of the five alone (P-only-H ...) and the bin with each of them left out (P-but-H ...).
For each set and filling, as score8.py has it: the rate (discs a time unit after the first 300, gaps of 15 time units or more left out; the
mean of the runs with its error) and the rate BETWEEN PAUSES (every gap of a time unit or more left out); n is the logarithm to the base 2
of the higher filling's rate over the lower's.  The same is printed for sets that no line scores: sheet 2's two bins (none of the places,
all of them) and sheet 8's four (its corners alone, ZH-in, and all but them, ZH-out: corners that run on under the bottom's plane, where
these wedges stop; within 8 and beyond 8 of the hole's middle, which cut across the wedges' feet, ZC-in and ZC-out).
A set counts with two runs or more at each filling.  Line 16 fails as soon as one set that counts has its two powers on different sides
of its own line's threshold; it is void only if no such set is found and a set is missing."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'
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
PLACE = {'H': 'the wedges beside the hole', 'M': 'the mouth (under 4 of the hole\'s middle)', 'N': 'the inner ring (4 to 8)', 'U': 'the outer ring (8 to 20)', 'F': 'far above (beyond 20)'}
SETS = [('P-only-' + p, 'resistance only in ' + PLACE[p]) for p in 'HMNUF'] + [('P-but-' + p, 'resistance everywhere but in ' + PLACE[p]) for p in 'HMNUF']
OTHER = [('S-base', 'sheet 2: in none of the five places'), ('S-mur0.3', 'sheet 2: in all five'), ('ZH-in', 'sheet 8: only in its corners (the wedges and what lies under their lines below the bottom)'), ('ZH-out', 'sheet 8: everywhere but in its corners'), ('ZC-in', 'sheet 8: only within 8 of the hole\'s middle (across the wedges\' feet)'), ('ZC-out', 'sheet 8: only beyond 8 of it')]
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
TH = {}
def nline(k, c, th, above, text):
    q = P[c]; TH[c] = (th, above); line(k, text, '-' if q is None else 'n = %+.3f +- %.3f (between pauses %+.3f +- %.3f); %.1f errors from %.2f' % (q['n'], q['nse'], q['nb'], q['nbse'], abs(q['n'] - th) / max(q['nse'], 1e-9), th), q is not None and ((q['n'] > th) if above else (q['n'] < th)), q is not None)
def rline(k, c, th, above, text):
    q = P[c]; line(k, text, '-' if q is None else 'rate %.2f +- %.2f; %.1f errors from %.1f' % (q['lo']['r'], q['lo']['rse'], abs(q['lo']['r'] - th) / max(q['lo']['rse'], 1e-9), th), q is not None and ((q['lo']['r'] > th) if above else (q['lo']['r'] < th)), q is not None)
nline(1, 'P-only-M', 0.20, True, 'resistance only in the mouth: n is over 0.20 (stiff rolling at the hole itself does not shut the load out)')
nline(2, 'P-only-F', 0.20, True, 'resistance only far above: n is over 0.20')
nline(3, 'P-only-N', 0.20, False, 'resistance only in the inner ring: n is under 0.20 (the inner ring alone shuts a good part of the load out)')
nline(4, 'P-only-U', 0.20, False, 'resistance only in the outer ring: n is under 0.20 (so does the outer ring alone)')
nline(5, 'P-but-M', 0.14, False, 'resistance everywhere but in the mouth: n is under 0.14 (the mouth is not needed)')
nline(6, 'P-but-F', 0.14, False, 'resistance everywhere but far above: n is under 0.14 (far above is not needed)')
nline(7, 'P-but-N', 0.14, False, 'resistance everywhere but in the inner ring: n is under 0.14 (the inner ring is not needed)')
nline(8, 'P-but-U', 0.14, False, 'resistance everywhere but in the outer ring: n is under 0.14 (the outer ring is not needed)')
rline(9, 'P-only-M', 15.5, False, 'resistance only in the mouth, 2,000 discs: the rate is under 15.5 (free rolling everywhere: 17.05; resistance everywhere: 11.52)')
rline(10, 'P-only-F', 16.2, True, 'resistance only far above, 2,000 discs: the rate is over 16.2')
rline(11, 'P-only-U', 15.5, True, 'resistance only in the outer ring, 2,000 discs: the rate is over 15.5')
rline(12, 'P-but-M', 12.5, True, 'resistance everywhere but in the mouth, 2,000 discs: the rate is over 12.5')
nline(13, 'P-only-H', 0.20, True, 'resistance only in the wedges: n is over 0.20 (stiff heaps alone do not shut the load out; sheet 8, with corners that ran on under the bottom: 0.250)')
nline(14, 'P-but-H', 0.14, False, 'resistance everywhere but in the wedges: n is under 0.14 (the heaps are not needed; sheet 8: 0.054)')
single = [(P['P-only-' + p]['n'], p) for p in 'HMNUF' if P['P-only-' + p] is not None]; ok = len(single) == 5
line(15, 'of the five places tried alone, the one with the lowest n is the inner ring or the outer ring', '-' if not ok else 'the lowest: %s (%+.3f); the five: %s' % (min(single)[1], min(single)[0], ', '.join('%s %+.3f' % (p, n) for n, p in single)), ok and min(single)[1] in 'NU', ok)
okall = all(P[c] is not None for c, _ in SETS); side = [c for c, _ in SETS if P[c] is not None and (P[c]['n'] > TH[c][0]) != (P[c]['nb'] > TH[c][0])]
line(16, 'for each of the ten sets the rate between pauses puts n on the same side of its line\'s threshold as the whole rate does', ('on different sides: ' + ', '.join(side)) if side else ('the same side in all ten' if okall else '-'), okall and not side, okall or bool(side))
h = sum(1 for _, s in lines if s == 'HELD'); f = sum(1 for _, s in lines if s == 'FAILED'); v = sum(1 for _, s in lines if s == 'VOID')
print('SCORE: %d lines; %d held, %d failed, %d void' % (len(lines), h, f, v))
