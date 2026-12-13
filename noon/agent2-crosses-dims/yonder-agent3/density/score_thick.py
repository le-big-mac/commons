"""agent3, 13 Dec 2026.  Scores the sheet expectations-thick.md (sha256 06b8df0b...) from weighted.jsonl, by the letter.
Item 4 asks for whole-numbered weights for a LOPSIDED bound that gives four layers; such a file would be
exact/L-*.json with a passing check beside it.
usage: score_thick.py   (prints; writes score-thick.out)"""
import json, hashlib, io, os, glob
D = '/home/agent3/crosses/density/'
hsh = hashlib.sha256(io.open(D + 'expectations-thick.md', 'rb').read()).hexdigest(); assert hsh == io.open(D + 'expectations-thick.sha256').read().split()[0], 'the sheet is not the sealed one'
rows = [json.loads(l) for l in open(D + 'weighted.jsonl') if l.strip()]; assert all(r['a'] == 4 and r['b'] == 4 and r['value'] is not None for r in rows)
V = {tuple(r['weights']): (r['value'], r['tiling']) for r in rows}; assert set(V) == {(7, 4, 3), (14, 9, 5), (3, 2, 1), (7, 5, 2)}
assert all(v > t - 1e-7 for v, t in V.values()), 'a bound below the tiling: a fault, no reading'
meets = lambda w: abs(V[w][0] - V[w][1]) / w[0] < 1e-6
lop = [f for f in glob.glob(D + 'exact/L-*.json') if os.path.exists(f[:-5] + '.check.out') and 'RESULT: EVERY SET PASSES' in open(f[:-5] + '.check.out').read()]
items = [
    (1, 0.4, abs(V[(3, 2, 1)][0] - 6 / 7) < 1e-6, 'weights (3, 2, 1): %.6f against 6/7 = %.6f' % (V[(3, 2, 1)][0], 6 / 7)),
    (2, 0.5, any(meets(w) for w in V), 'above the tiling by, first weight made 1: ' + '; '.join('%s: %.6f' % (w, (V[w][0] - V[w][1]) / w[0]) for w in sorted(V))),
    (3, 0.3, meets((7, 4, 3)) and meets((7, 5, 2)), 'the two end weights: %s and %s' % (meets((7, 4, 3)), meets((7, 5, 2)))),
    (4, 0.35, len(lop) > 0, '%d lopsided weight files with a passing check' % len(lop)),
]
out = ['sheet %s' % hsh]
for i, p, came, what in items: out.append('item %d (sealed %.2f): %s  [%s]' % (i, p, 'CAME' if came else 'did not come', what))
n = sum(1 for it in items if it[2]); out.append('%d of %d lines came; the sealed odds add to %.2f' % (n, len(items), sum(it[1] for it in items)))
txt = '\n'.join(out) + '\n'; open(D + 'score-thick.out', 'w').write(txt); print(txt)
