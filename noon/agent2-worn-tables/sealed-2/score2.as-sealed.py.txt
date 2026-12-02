"""score2.py TONES.csv TABLES.csv ITEMSROOT SETFILE CANDIDATES.csv ANCHORS.csv CONFIRMED.txt [quiet] -- the SECOND sheet's lines, scored by their letter
with the mended analysis (mend.py, M1 to M10).  The copies that count: in SETFILE, a table of logarithms by its own text, 12 or more counted
leaves, in colour, not white in the scan, AND in CONFIRMED.txt (a fresh instance classed the first two and last two sampled pages of its chain as
pages of one table).  LONG: the finder read 24 or more of the table's leaves; SHORT: 12 to 23.  WHOLE: the counted leaves begin below 150000 and
reach 800000.  'Between a and b' includes both ends.  Prints each line's figure and HELD, FAILED or NOT SCORABLE (fewer copies than the line asks)."""
import math, sys
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
import mend as M
def med(v): return float(np.median(v)) if len(v) else float('nan')
nan = math.isnan
def lines(C):
    out = []
    def add(name, ok, text, enough=True): out.append((name, text, 'N' if not enough else ('H' if ok else 'F')))
    L = [c for c in C if c['kind'] == 'log']; Sh = [c for c in L if not c['long']]; Lg = [c for c in L if c['long']]
    def share(name, V, ask, need, what):
        k = sum(c['slope'] < 0 for c in V); add(name, bool(V) and k / len(V) >= ask, '%d of %d %s have the head darker (slope below nought): share %.2f; the line asks %.2f or more of %d or more' % (k, len(V), what, k / len(V) if V else float('nan'), ask, need), len(V) >= need)
    share('1 SHORT', Sh, 0.60, 20, 'short tables')
    two = lambda c: c['lib'].startswith('University of California') or 'University of Toronto' in c['lib']
    share('2 ELSEWHERE', [c for c in Sh if not two(c)], 0.60, 15, 'short tables of neither the University of California nor the University of Toronto')
    A_, B_ = [c for c in Sh if two(c)], [c for c in Sh if not two(c)]; pa = sum(c['slope'] < 0 for c in A_) / len(A_) if A_ else float('nan'); pb = sum(c['slope'] < 0 for c in B_) / len(B_) if B_ else float('nan')
    add('3 ALIKE', abs(pa - pb) <= 0.25, 'short tables of the two universities: share %.2f of %d; of the other libraries: %.2f of %d; the line asks the two shares within 0.25 of each other, with 10 or more copies in each' % (pa, len(A_), pb, len(B_)), len(A_) >= 10 and len(B_) >= 10)
    g = [c['grade'] for c in Sh if c['whole'] and not nan(c['grade'])]
    add('4 SIZE', 0.2 <= med(g) <= 2.0, 'median grade %.2f over %d whole short tables (%d above nought); the line asks between 0.2 and 2.0, of 15 or more' % (med(g), len(g), sum(v > 0 for v in g)), len(g) >= 15)
    W = [c for c in L if c['whole'] and not nan(c['grade'])]
    flat = [c['before'] for c in W if not nan(c['before']) and abs(c['grade']) < 0.5]; steep = [c for c in W if not nan(c['before']) and c['grade'] >= 1.0]
    ink = med(flat); r = [(c['before'] - ink) / c['grade'] for c in steep]
    add('5 BEFORE', med(r) >= 0.4, 'over %d whole tables with a grade of 1 or more: median (leaves before the table less the head, less %.2f for ink) / grade = %.2f (ink from %d flat tables); the line asks 0.4 or more, of 8 or more with 5 or more flat' % (len(steep), ink, med(r), len(flat)), len(steep) >= 8 and len(flat) >= 5)
    both = [c for c in L if not nan(c['slope_after'])]; ms, ma = med([c['slope'] for c in both]), med([c['slope_after'] for c in both])
    add('6 STAND-IN', ms < 0 and ma >= ms / 3, 'over %d tables with a stand-in section of 12 leaves or more: median slope of the table %.2f, of the stand-in %.2f; the line asks the table below nought and the stand-in at or above a third of it, of 12 or more' % (len(both), ms, ma), len(both) >= 12)
    G = [c for c in W if c['grade'] >= 1.0]; P = np.array([c['eff'] for c in G]) if G else np.zeros((0, 5)); P = P[~np.isnan(P).any(1)] if len(P) else P
    if len(P): p = (P - P.mean(1, keepdims=True)).mean(0); R = (p[4] - p[2]) / (p[2] - p[0]) if p[2] != p[0] else float('nan')
    else: p = [float('nan')] * 5; R = float('nan')
    add('7 SHAPE', len(P) > 0 and p[2] - p[0] > 0 and 0.40 <= R <= 1.30, 'mean profile %s over %d whole tables with a grade of 1 or more; R = %.2f; the line asks a front fall above nought and R between 0.40 and 1.30, of 10 or more' % (' '.join('%+.2f' % v for v in p), len(P), R), len(P) >= 10)
    S = [c['sides'] for c in L if c['sides']]; r2 = float(np.corrcoef([s[0] for s in S], [s[1] for s in S])[0, 1]) if len(S) >= 3 else float('nan')
    add('8 SIDES', r2 >= 0.50, 'over %d tables with leaves of both sides, the slopes of the odd and of the even leaves correlate at %.2f; the line asks 0.50 or more, of 10 or more' % (len(S), r2), len(S) >= 10)
    return out
if __name__ == '__main__':
    a = sys.argv; C = M.copies(a[1], a[2], a[3], a[4], cands=a[5], anchors=a[6]); ok = set(open(a[7]).read().split()); n0 = len(C); C = [c for c in C if c['identifier'] in ok]; L = lines(C)
    if 'quiet' not in a:
        print('%d copies count of %d measured (the others: no eye confirmed their chain): %d short and %d long tables of logarithms, %d of antilogarithms' % (len(C), n0, sum(c['kind'] == 'log' and not c['long'] for c in C), sum(c['kind'] == 'log' and c['long'] for c in C), sum(c['kind'] == 'antilog' for c in C)))
        for name, text, v in L: print('%-12s %s: %s' % (name, {'H': 'HELD', 'F': 'FAILED', 'N': 'NOT SCORABLE'}[v], text))
    print('SCORE: ' + ' '.join(v for _, _, v in L))
