# Can the King James companies be told apart by their choice between two renderings of one Hebrew word?  The scoring.
# usage: python -I score_words.py MODE   (needs numpy)
#   MODE dry    : no King James state is used by book: made-up targets built from the Bishops' and Geneva (nothing planted; a habit planted on Westminster's side in a fifth of the markers
#                 at two strengths, and in all the markers at a small strength), held equal on the Bishops' and Geneva
#   MODE sealed : the sealed lines
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wcore as w
MODE = sys.argv[1] if len(sys.argv) > 1 else 'dry'; BD = w.boundaries()
print(f'markers: {len(w.MARKS)}; verses: {w.NV}; boundaries scored: {len(BD)} (a side is the {w.WIN} verses next to the boundary, inside the book\'s own company; {w.MIN} or more are asked); a marker stands clear at p of {w.PCLEAR} or less by {w.NPERM} shuffles of whole chapters')
B, G = w.states('bishops'), w.states('geneva')
if MODE == 'dry':
    K = w.states('kjv1769'); share = [float((k == 0).sum()) / max(int((k < 2).sum()), 1) for k in K]          # each marker's share of x over the WHOLE Old Testament: a whole-book total, the only King James figure used here
    del K
    for plant in (0.0, 0.35, 0.2, 0.1):
        rng = np.random.default_rng(1); planted = rng.random(len(w.MARKS)) < (0.25 if plant != 0.1 else 1.0); T = []
        for j in range(len(w.MARKS)):
            b, g = B[j], G[j]; n = len(b); r = rng.random(n); coin = (rng.random(n) >= share[j]).astype(int)
            t = np.where((b < 2) & (g < 2), np.where(r < 0.5, b, g), np.where(b < 2, np.where(r < 0.8, b, coin), np.where(g < 2, np.where(r < 0.8, g, coin), coin)))
            t = np.where(rng.random(n) < 0.15, 2, t)                                   # some verses have neither rendering
            if plant and planted[j]: wside = w.UIDX[j] < w.CEND['W']; t = np.where(wside & (t == 1) & (rng.random(n) < plant), 0, t)
            T.append(t)
        for win, mn in ((1500, 700), (2600, 1300)): w.show_pooled(w.pooled_table(T, B, G, win=win, mn=mn), f'\nmade-up target, {"nothing planted" if not plant else f"a habit planted in {int(planted.sum())} markers (y turned to x {plant} of the time on Westminster side)"}; all markers pooled; held equal on the Bishops\' and Geneva; a side is {win} verses', win, mn)
    sys.exit()
# ---- sealed
C = w.states('coverdale'); K69 = w.states('kjv1769'); K11 = w.states('kjv1611'); UNSEEN = [m['seen'] == '0' for m in w.MARKS]
SCALES = ((2600, 1300, 'wide'), (1500, 700, 'near'))
step = lambda r: float(np.sign(r['E']) * np.sqrt(abs(r['E'])))
RUNS = (('kj', 'the King James (1769 text), held equal on the Bishops\' and Geneva', K69, B, G, None), ('kj11', 'the King James (1611 text), held equal on the Bishops\' and Geneva', K11, B, G, None),
        ('kjun', 'the King James (1769 text), without the seven markers that have a word whose rates I had seen', K69, B, G, UNSEEN), ('kjraw', 'the King James (1769 text), not held equal on anything (no test: any Bible\'s renderings change with the matter from book to book)', K69, None, None, None),
        ('bish', 'the Bishops\' Bible in the King James\'s place, held equal on Geneva and Coverdale', B, G, C, None), ('gen', 'Geneva in the King James\'s place, held equal on the Bishops\' and Coverdale', G, B, C, None))
R = {}
for key, title, T, C1, C2, only in RUNS:
    for win, mn, sc in SCALES:
        tab = w.pooled_table(T, C1, C2, win=win, mn=mn, only=only, detail=(key == 'kj')); R[(key, sc)] = tab
        w.show_pooled(tab, f'\n{title}; a side is {win} verses ({sc})', win, mn)
def lines_of(sc): win, mn = [(a, b) for a, b, c in SCALES if c == sc][0]; return w.boundaries(win, mn)
def at(key, sc, kind): bd = lines_of(sc); return [(b, r) for b, r in zip(bd, R[(key, sc)]) if b['kind'] == kind][0]
def inside(key, sc): bd = lines_of(sc); return [(b, r) for b, r in zip(bd, R[(key, sc)]) if b['kind'].startswith('inside')]
def top(key, sc, kind): b, r = at(key, sc, kind); ins = inside(key, sc); mx = max(step(q) for _, q in ins); wh = [bb for bb, q in ins if step(q) == mx][0]; return step(r), r['p'], mx, wh['after'] + ' | ' + wh['before'], sum(step(q) >= step(r) for _, q in ins), len(ins)
print('\nthe markers that weigh most at the two lines (wide; the King James 1769 held equal on the Bishops\' and Geneva): unit, Hebrew, x / y, the share of x on the first side and on the second, verses, the marker\'s own p by the shuffles')
for kind in ('line WC', 'line CO'):
    b, r = at('kj', 'wide', kind); print(f'   {b["after"]} | {b["before"]}')
    for j, D, I, m1, m2, s1, s2, pj in sorted(r['per'], key=lambda t: -t[2] * t[1] * t[1])[:25]:
        m = w.MARKS[j]; print(f'      {m["unit"]:10s} {m["hebrew"]:>8s}  {m["x"]} / {m["y"]}:  {s1:.2f} ({m1})  {s2:.2f} ({m2})   difference at equal older Bibles {D:+.3f}   p {pj:.3f}')
def Vd(name, ok, text): print(f'{name}: {"HELD" if ok else "FAILED"}  ({text})')
print('\nthe lines, as worded')
s, p, mx, wh, nge, n = top('kj', 'wide', 'line WC'); Vd('L1', nge == 0, f'the step at the line of Westminster and Cambridge {s:+.3f}; the largest of the {n} inside boundaries {mx:+.3f} ({wh}); inside boundaries as large or larger: {nge}')
Vd('L2', p <= 0.01, f'p at the line of Westminster and Cambridge, wide: {p:.3f}')
s3, p3, mx3, wh3, nge3, n3 = top('kj', 'wide', 'line CO'); Vd('L3', nge3 == 0, f'the step at the line of Cambridge and Oxford {s3:+.3f}; the largest of the {n3} inside boundaries {mx3:+.3f} ({wh3}); inside boundaries as large or larger: {nge3}')
Vd('L4', p3 <= 0.01, f'p at the line of Cambridge and Oxford, wide: {p3:.3f}')
sb, pb, mxb, whb, ngeb, nb = top('bish', 'wide', 'line WC'); Vd('L5', ngeb > 0, f'the Bishops\' in the King James\'s place: the step at the line of Westminster and Cambridge {sb:+.3f} (p {pb:.3f}); the largest inside {mxb:+.3f} ({whb}); inside boundaries as large or larger: {ngeb} of {nb}')
sg, pg, mxg, whg, ngeg, ng = top('gen', 'wide', 'line WC'); Vd('L6', ngeg > 0, f'Geneva in the King James\'s place: the step at the line of Westminster and Cambridge {sg:+.3f} (p {pg:.3f}); the largest inside {mxg:+.3f} ({whg}); inside boundaries as large or larger: {ngeg} of {ng}')
sn, pn, mxn, whn, ngen, nn = top('kj', 'near', 'line WC'); Vd('L7', pn <= 0.05, f'near scale: the step at the line of Westminster and Cambridge {sn:+.3f}, p {pn:.3f}; inside boundaries as large or larger: {ngen} of {nn}')
s11, p11, mx11, wh11, nge11, n11 = top('kj11', 'wide', 'line WC'); Vd('L8', (nge11 == 0) == (nge == 0) and (p11 <= 0.01) == (p <= 0.01), f'the 1611 text: step {s11:+.3f}, p {p11:.3f}, inside boundaries as large or larger {nge11}; the 1769 text: {s:+.3f}, {p:.3f}, {nge}')
su, pu, mxu, whu, ngeu, nu = top('kjun', 'wide', 'line WC'); Vd('L9', (ngeu == 0) == (nge == 0) and (pu <= 0.01) == (p <= 0.01), f'without the seven markers with a seen word: step {su:+.3f}, p {pu:.3f}, inside boundaries as large or larger {ngeu}')
ins = inside('kj', 'wide'); big = sorted(ins, key=lambda t: -step(t[1]))[0][0]; Vd('L10', (big['after'], big['before']) == ('2Chr', 'Ezra'), f'the largest inside step of the King James, wide: {big["after"]} | {big["before"]} ({big["kind"]})')
npos = sum(1 for _, q in ins if q['p'] <= 0.05); Vd('L11', npos >= 4, f'inside boundaries with p of 0.05 or less, wide, the King James: {npos} of {len(ins)}')
Vd('L12', pb > 0.01 or sb < s, f'the Bishops\' in the King James\'s place at the line of Westminster and Cambridge: step {sb:+.3f}, p {pb:.3f}; the King James {s:+.3f}, {p:.3f}')
