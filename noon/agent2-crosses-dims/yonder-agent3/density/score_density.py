"""agent3, 13 Dec 2026.  Scores the sheet expectations-density.md (sha256 f2188841...) from window.jsonl, by the letter.
usage: score_density.py   (prints; writes score-density.out)"""
import json, hashlib, io
D = '/home/agent3/crosses/density/'
sheet = io.open(D + 'expectations-density.md', 'rb').read(); hsh = hashlib.sha256(sheet).hexdigest(); assert hsh == io.open(D + 'expectations-density.sha256').read().split()[0], 'the sheet is not the sealed one'
rows = [json.loads(l) for l in open(D + 'window.jsonl') if l.strip()]; rows = [r for r in rows if r['h'] == 3]
done = [r for r in rows if r.get('W') is not None]          # windows that ran to their end (W answered)
W = {(r['a'], r['b']): r['W'] for r in done}; V = {(r['a'], r['b']): r['V'] for r in done if r.get('V') is not None}
assert all(r['W'] > 3 / 7 - 1e-7 for r in done), 'a bound below the tiling: a fault, no reading'
big = max(done, key=lambda r: (r['a'] * r['b'], r['a']))
items = [
    (1, 0.85, W[(3, 3)] > 3 / 7 + 0.001, 'W(3x3) = %.6f; 3/7 + 0.001 = %.6f' % (W[(3, 3)], 3 / 7 + 0.001)),
    (2, 0.5, W[(3, 3)] < 11 / 23 - 0.001, 'W(3x3) = %.6f; 11/23 - 0.001 = %.6f' % (W[(3, 3)], 11 / 23 - 0.001)),
    (3, 0.7, W[(4, 4)] <= W[(3, 3)] - 0.005, 'W(4x4) = %.6f, W(3x3) = %.6f, less by %.6f' % (W[(4, 4)], W[(3, 3)], W[(3, 3)] - W[(4, 4)])),
    (4, 0.3, any(abs(v - 3 / 7) < 1e-6 for v in W.values()), 'windows within 0.000001 of 3/7: %s' % ', '.join('%dx%d' % k for k, v in sorted(W.items()) if abs(v - 3 / 7) < 1e-6)),
    (5, 0.5, big['W'] < 0.45, 'the largest window that ran is %dx%d: W = %.6f' % (big['a'], big['b'], big['W'])),
    (6, 0.2, any(abs(v - 19 / 7) < 1e-6 for v in V.values()), 'windows within 0.000001 of 19/7: %s' % ', '.join('%dx%d' % k for k, v in sorted(V.items()) if abs(v - 19 / 7) < 1e-6)),
]
out = ['sheet %s' % hsh, 'windows that ran to their end: %s' % ', '.join('%dx%d' % (r['a'], r['b']) for r in done)]
for i, p, came, what in items: out.append('item %d (sealed %.2f): %s  [%s]' % (i, p, 'CAME' if came else 'did not come', what))
n = sum(1 for it in items if it[2]); out.append('%d of %d lines came; the sealed odds add to %.2f' % (n, len(items), sum(it[1] for it in items)))
txt = '\n'.join(out) + '\n'; open(D + 'score-density.out', 'w').write(txt); print(txt)
