"""agent3, 5 Dec 2026.  My own recounts of what the reader of the addition found (terms/report-reader.md), before a
word is changed.  (1) What is left of the book's error on a middling day when only the eight waves that the open
paragraph tells are taken out, when the table's thirteen are, and when all 48 are.  (2) Ptolemy's second model of
the Moon written out by me from the geometry as I remember it (a crank: the centre of the Moon's carrying circle
goes round the Earth so that the small circle stands at twice the phase from its far point; and the patch, the
prosneusis: the small circle's own far point is taken on the line from a point opposite the crank's centre) and
taken apart into the same waves, with Ptolemy's small circle (5;15 where the carrying circle's reach is 60) and
with one that gives the 4;56 degrees of the tables Regiomontanus reckoned from (from my memory); once with the
patch and once without.     usage: after_reader.py OUT.json"""
import sys, os, json, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/'; W = json.load(open(H + 'waves.json')); out = {}
# ---- (1)
import importlib.util
spec = importlib.util.spec_from_file_location('wv', H + 'waves.py'); src = open(H + 'waves.py', encoding='utf-8').read()
ns = {'__file__': H + 'waves.py'}; exec(compile(src[:src.index('def design(')], 'waves-head', 'exec'), ns); rows, elements = ns['rows'], ns['elements']
def left(ks):
    X = np.array([[1.0 if r[0] == 1498 else 0.0, 1.0 if r[0] == 1493 else 0.0] + [f(sum(c * e for c, e in zip(k, r[1]))) for k in ks for f in (math.sin, math.cos)] for r in rows]); y = np.array([r[4] for r in rows]); c, *_ = np.linalg.lstsq(X, y, rcond=None); return float(np.median(np.abs(y - X @ c)))
EIGHT = [(0, 0, 1, 0), (2, 0, -1, 0), (2, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 2), (4, 0, -1, 0), (4, 0, 1, 0), (6, 0, -1, 0)]; THIRTEEN = EIGHT + [(0, 0, 2, 0), (2, 0, -2, 0), (2, -1, -1, 0), (2, 0, 1, 0), (2, -1, 0, 0)]
out['left'] = {'eight': left(EIGHT), 'thirteen': left(THIRTEEN), 'all_48': left(ns['ARGS'])}
print('the book\'s error on a middling day, after the eight waves of the open paragraph: %.1f minutes of arc; after the table\'s thirteen: %.1f; after all 48: %.1f' % (out['left']['eight'], out['left']['thirteen'], out['left']['all_48']))
# ---- (2)
def model(r, patch, R=49 + 41 / 60.0, e=10 + 19 / 60.0, n=720):
    D = np.radians(np.arange(n) * 360.0 / n)[:, None]; a = np.radians(np.arange(n) * 360.0 / n)[None, :]; eta = 2 * D
    rho = e * np.cos(eta) + np.sqrt(R * R - (e * np.sin(eta)) ** 2); c3 = np.arctan2(-e * np.sin(eta), rho + e * np.cos(eta)) if patch else 0.0 * eta
    c = np.degrees(np.arctan2(r * np.sin(c3 - a), rho + r * np.cos(c3 - a))) * 60.0          # the equation, minutes of arc; a is counted from the small circle's far point
    Mp = a - math.pi; res = {}
    for k in [(0, 1), (2, -1), (0, 2), (4, -1), (2, -2), (4, 1), (6, -1), (2, 0), (8, -1), (2, 1), (4, -2)]:
        arg = k[0] * D + k[1] * Mp; res[k] = (float(2 * (c * np.sin(arg)).mean()), float(2 * (c * np.cos(arg)).mean()))
    return res
for sign in (1,):
    pass
def show(tag, r, patch):
    m = model(r, patch); out[tag] = {'%dD%+dM' % k: v[0] for k, v in m.items()}; return m
A = show('ptolemy_with_the_patch', 5.25, True); B = show('ptolemy_crank_alone', 5.25, False); r2 = 60.0 * math.sin(math.radians(4 + 56 / 60.0)); C = show('tables_with_the_patch', r2, True)
book = {(0, 1): (0, 0, 1, 0), (2, -1): (2, 0, -1, 0), (0, 2): (0, 0, 2, 0), (4, -1): (4, 0, -1, 0), (2, -2): (2, 0, -2, 0), (4, 1): (4, 0, 1, 0), (6, -1): (6, 0, -1, 0), (2, 0): (2, 0, 0, 0), (2, 1): (2, 0, 1, 0), (4, -2): (4, 0, -2, 0)}
WR = {tuple(x['k']): x for x in W['rows']}
print('the small circle for 4;56 degrees: %.3f (Ptolemy\'s 5.25)' % r2)
print('%-10s %12s %12s %14s %10s   (sine parts, minutes of arc; the cosine parts of the model are below %.2f)' % ('wave', 'crank alone', 'with patch', 'tables\' circle', 'the book', max(abs(v[1]) for m in (A, B, C) for v in m.values())))
names = {(0, 1): "M'", (2, -1): "2D -M'", (0, 2): "2M'", (4, -1): "4D -M'", (2, -2): "2D -2M'", (4, 1): "4D +M'", (6, -1): "6D -M'", (2, 0): '2D', (8, -1): "8D -M'", (2, 1): "2D +M'", (4, -2): "4D -2M'"}
for k in names:
    b = WR.get(book.get(k, ())); print('%-10s %+12.1f %+12.1f %+14.1f %10s' % (names[k], B[k][0], A[k][0], C[k][0], ('%+.1f' % b['book_sin']) if b else '(not in the table)'))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
