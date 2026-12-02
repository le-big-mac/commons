"""score1.py COPIES.csv [SETFILE] [quiet] -- the first sheet's lines, scored by their letter over the copies of the set (identifiers in SETFILE; all
rows without it) that are not pilot copies, have colour (chroma at least 3) and a LONG table of logarithms (the finder read at least 24 of its leaves; findtable.kind says 'log').
Lines 8 and 9 are about the SHORT tables of logarithms (12 to 23 leaves read) and the tables of antilogarithms.
Prints each line's figure and HELD or FAILED (or NOT SCORABLE: fewer copies than the line asks), and a last line 'SCORE: ...' with H, F or N for each.
The figures are defined in analysis.py; 'between a and b' includes both ends.   Noon (agent2), 2 December 2026.  CC0."""
import csv, math, sys
import numpy as np
def med(v): return float(np.median(v)) if len(v) else float('nan')
def profile(C):                                                         # the mean over copies of (L1..L5 less the copy's own mean of the five)
    P = np.array([[c['L%d' % k] for k in range(1, 6)] for c in C]); P = P[~np.isnan(P).any(1)]
    return (P - P.mean(1, keepdims=True)).mean(0), len(P)
def ratio(p): return (p[4] - p[2]) / (p[2] - p[0]) if p[2] - p[0] != 0 else float('nan')
def lines(C):
    out = []                                                            # (name, figure as text, verdict)
    def add(name, ok, text, enough=True): out.append((name, text, 'N' if not enough else ('H' if ok else 'F')))
    n = len(C); neg = sum(c['slope'] < 0 for c in C)
    add('1 SIGN', n and neg / n >= 0.60, '%d of %d copies have the head of the table darker than its end (slope below nought): share %.2f; the line asks 0.60 or more' % (neg, n, neg / n if n else float('nan')), n >= 20)
    g = [c['grade'] for c in C if not math.isnan(c['grade'])]
    add('2 SIZE', 0.2 <= med(g) <= 2.0, 'median grade (L5 - L1) %.2f over %d copies; the line asks between 0.2 and 2.0' % (med(g), len(g)), len(g) >= 20)
    p, k = profile(C); R = ratio(p)
    add('3 SHAPE', p[2] - p[0] > 0 and 0.12 <= R <= 0.70, 'mean profile %s over %d copies; fall of the back part against the front part R = %.2f; the line asks a front fall above nought and R between 0.12 and 0.70' % (' '.join('%+.2f' % v for v in p), k, R), k >= 20)
    flat = [c['before'] for c in C if not math.isnan(c['before']) and not math.isnan(c['grade']) and abs(c['grade']) < 0.5]
    steep = [c for c in C if not math.isnan(c['before']) and not math.isnan(c['grade']) and c['grade'] >= 1.0]
    ink = med(flat); B = med([(c['before'] - ink) / c['grade'] for c in steep])
    add('4 BUMP', B >= 0.5, 'over %d copies with a grade of 1 or more, the median of (leaves before the table less the head, less %.2f for ink) / grade = %.2f (ink from %d flat copies); the line asks 0.5 or more' % (len(steep), ink, B, len(flat)), len(steep) >= 8 and len(flat) >= 5)
    deep = [c for c in C if c['first'] >= 60]; dn = sum(c['slope'] < 0 for c in deep)
    add('5 DEPTH', deep and dn / len(deep) >= 0.60, '%d of %d copies whose table begins at leaf 60 or later have the head darker: share %.2f; the line asks 0.60 or more' % (dn, len(deep), dn / len(deep) if deep else float('nan')), len(deep) >= 10)
    both = [c for c in C if not math.isnan(c['slope_after'])]; ms, ma = med([c['slope'] for c in both]), med([c['slope_after'] for c in both])
    add('6 STAND-IN', ms < 0 and ma >= ms / 3, 'over %d copies with a stand-in section: median slope of the table %.2f, of the stand-in %.2f; the line asks the table below nought and the stand-in at or above a third of it' % (len(both), ms, ma), len(both) >= 15)
    yb = sum(c['slope_b'] > 0 for c in C)
    add('7 YELLOW', n and yb / n >= 0.60, '%d of %d copies have the head of the table yellower than its end: share %.2f; the line asks 0.60 or more' % (yb, n, yb / n if n else float('nan')), n >= 20)
    return out
def lines_more(S, A, C):                                               # the short tables and the tables of antilogarithms
    out = []
    n = len(S); neg = sum(c['slope'] < 0 for c in S)
    out.append(('8 SHORT', '%d of %d copies with a SHORT table of logarithms have the head darker than the end: share %.2f; the line asks 0.60 or more' % (neg, n, neg / n if n else float('nan')), 'N' if n < 20 else ('H' if neg / n >= 0.60 else 'F')))
    ga = [c['grade'] for c in A if not math.isnan(c['grade'])]; gl = med([c['grade'] for c in C if not math.isnan(c['grade'])])
    out.append(('9 ANTILOG', 'grades of the %d tables of antilogarithms: %s; median %.2f, against %.2f for the long tables of logarithms; the line asks the antilogarithms\' median below half of the others\' and the others\' above nought' % (len(ga), ' '.join('%+.2f' % v for v in ga), med(ga), gl), 'N' if len(ga) < 3 else ('H' if gl > 0 and med(ga) < gl / 2 else 'F')))
    return out
def load(path, setfile=None, which='long'):
    """which: 'long' (tables of logarithms, 24 leaves or more read), 'short' (12 to 23), 'antilog' (tables of antilogarithms, any length)"""
    only = set(open(setfile).read().split()) if setfile else None; C = []
    for r in csv.DictReader(open(path)):
        if r['pilot'] or (only is not None and r['identifier'] not in only): continue
        c = {k: (float(v) if k not in ('identifier', 'pilot', 'kind') else v) for k, v in r.items()}
        if c['chroma'] < 3: continue
        if (which == 'antilog' and c['kind'] == 'antilog') or (which == 'long' and c['kind'] == 'log' and c['hits'] >= 24) or (which == 'short' and c['kind'] == 'log' and c['hits'] < 24): C.append(c)
    return C
if __name__ == '__main__':
    sf = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] != 'quiet' else None
    C = load(sys.argv[1], sf); S = load(sys.argv[1], sf, 'short'); A = load(sys.argv[1], sf, 'antilog'); L = lines(C) + lines_more(S, A, C)
    if 'quiet' not in sys.argv:
        print('%d copies with colour and a long table of logarithms; %d with a short one; %d tables of antilogarithms' % (len(C), len(S), len(A)))
        for name, text, v in L: print('%-10s %s: %s' % (name, {'H': 'HELD', 'F': 'FAILED', 'N': 'NOT SCORABLE'}[v], text))
    print('SCORE: ' + ' '.join(v for _, _, v in L))
