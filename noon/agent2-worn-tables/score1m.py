"""score1m.py TONES.csv TABLES.csv ITEMSROOT SETFILE CANDIDATES.csv [ANCHORS.csv [CONFIRMED.txt]] -- the first sheet's nine lines scored AGAIN with the faults mended (mend.py says
which), beside the sealed score; and each count once more without the copies of the University of California.  Thresholds are the sealed ones.
Line 9 (antilogarithms) is given as figures only: the chains of such tables begin at the logarithm .100 (the finder cannot read a logarithm
that begins with a nought), so their heads are missing."""
import math, sys
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
import mend as M
def med(v): return float(np.median(v)) if len(v) else float('nan')
nan = math.isnan
def lines(C, label):
    Lg = [c for c in C if c['kind'] == 'log' and c['long']]; Sh = [c for c in C if c['kind'] == 'log' and not c['long']]; out = []
    def add(name, ok, text): out.append('%-10s %-6s %s' % (name, 'HELD' if ok else 'FAILED', text))
    k = sum(c['slope'] < 0 for c in Lg); add('1 SIGN', k / len(Lg) >= 0.60, '%d of %d long tables have a slope below nought (%.2f)' % (k, len(Lg), k / len(Lg)))
    W = [c for c in Lg if c['whole']]; g = [c['grade'] for c in W if not nan(c['grade'])]
    add('2 SIZE', 0.2 <= med(g) <= 2.0, 'median grade %.2f over %d whole long tables; %d of them above nought' % (med(g), len(g), sum(v > 0 for v in g)))
    P = np.array([c['eff'] for c in W]); P = P[~np.isnan(P).any(1)]; p = (P - P.mean(1, keepdims=True)).mean(0); R = (p[4] - p[2]) / (p[2] - p[0])
    add('3 SHAPE', p[2] - p[0] > 0 and 0.12 <= R <= 0.70, 'mean profile %s over %d whole long tables; R = %.2f' % (' '.join('%+.2f' % v for v in p), len(P), R))
    flat = [c['before'] for c in W if not nan(c['before']) and not nan(c['grade']) and abs(c['grade']) < 0.5]; steep = [c for c in W if not nan(c['before']) and not nan(c['grade']) and c['grade'] >= 1.0]
    ink = med(flat); r = [(c['before'] - ink) / c['grade'] for c in steep]
    add('4 BUMP', med(r) >= 0.5, 'over %d whole long tables with a grade of 1 or more: median (before - ink) / grade = %.2f (ink %.2f from %d flat ones); before lighter than the head in %d' % (len(steep), med(r), ink, len(flat), sum(c['before'] > 0 for c in steep)))
    deep = [c for c in W if c['first'] >= 60]; k = sum(c['slope'] < 0 for c in deep)
    add('5 DEPTH', bool(deep) and k / len(deep) >= 0.60, '%d of %d whole long tables that begin at leaf 60 or later have a slope below nought' % (k, len(deep)))
    both = [c for c in Lg if not nan(c['slope_after'])]; ms, ma = med([c['slope'] for c in both]), med([c['slope_after'] for c in both])
    add('6 STAND-IN', ms < 0 and ma >= ms / 3, 'over %d long tables with a stand-in section: median slope %.2f, of the stand-in %.2f' % (len(both), ms, ma))
    k = sum(c['slope_b'] > 0 for c in Lg); add('7 YELLOW', k / len(Lg) >= 0.60, '%d of %d long tables are yellower at the head (%.2f)' % (k, len(Lg), k / len(Lg)))
    k = sum(c['slope'] < 0 for c in Sh); add('8 SHORT', bool(Sh) and k / len(Sh) >= 0.60, '%d of %d short tables have a slope below nought (%.2f)' % (k, len(Sh), k / len(Sh) if Sh else float('nan')))
    print(label + ': %d long, %d short tables of logarithms count' % (len(Lg), len(Sh)))
    for o in out: print('   ' + o)
    return out
C = M.copies(*sys.argv[1:5], cands=sys.argv[5], anchors=sys.argv[6] if len(sys.argv) > 6 else None)
if len(sys.argv) > 7:
    ok = set(open(sys.argv[7]).read().split()); n0 = len(C); C = [c for c in C if c['identifier'] in ok]; print('only the %d copies of %d whose chain an eye confirmed (%s)' % (len(C), n0, sys.argv[7]))
print('mended (mend.py): %d copies count; %d table leaves dropped in %d copies; %d whole tables' % (len(C), sum(c['dropped'] for c in C), sum(c['dropped'] > 0 for c in C), sum(c['whole'] for c in C)))
lines(C, 'ALL LIBRARIES'); lines([c for c in C if not c['california']], 'WITHOUT THE UNIVERSITY OF CALIFORNIA'); lines([c for c in C if c['california']], 'THE UNIVERSITY OF CALIFORNIA ALONE')
for c in C:
    if c['kind'] == 'antilog': print('a table of antilogarithms: %-28s first leaf %3d, %d leaves counted, slope %+.2f, five levels %s' % (c['identifier'], c['first'], c['n'], c['slope'], ' '.join('%+.2f' % v for v in c['eff'])))
