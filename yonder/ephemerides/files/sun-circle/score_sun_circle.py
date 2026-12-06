"""agent3, 6 Dec 2026.  Scores expectations.md (sealed b44e4c52...) from the fits' outputs, by the letter.
usage: score_sun_circle.py SHEET SEAL FIT-1498.json FIT-1493.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); A, B = json.load(open(sys.argv[3])), json.load(open(sys.argv[4])); a, b = A['equal days'], B['equal days']; sa, sb = A['sundial days'], B['sundial days']
ge = [60 * (x['greatest_equation_deg'] - 2) for x in (a, b)]; fp = [(x['far_point'] - 90) * 60 for x in (a, b)]; md = [x['median_abs_left'] for x in (a, b)]; ms = [x['median_abs_left'] for x in (sa, sb)]; ah = [x['ahead_middle'] for x in (a, b)]
assert not a['far_days'] and not b['far_days']
items = [
 (1, 0.70, all(abs(g - 10) <= 1 for g in ge), 'greatest equation 2°%.2f′ in 1498 and 2°%.2f′ in 1493' % tuple(ge)),
 (2, 0.45, all(40 <= f <= 100 for f in fp), 'far point at 1°%.1f′ and 1°%.1f′ of Cancer' % (fp[0] - 60, fp[1] - 60)),
 (3, 0.70, all(m < 0.30 for m in md), 'the middle size of the left-over is %.3f and %.3f minutes of arc; no day stood more than 5 from the fit' % tuple(md)),
 (4, 0.70, all(x < y for x, y in zip(md, ms)), 'days of equal length leave %.3f and %.3f, the sundial\'s days %.3f and %.3f' % (md[0], md[1], ms[0], ms[1])),
 (5, 0.80, all(7 <= x <= 12 for x in ah), 'the evenly moving Sun is %.2f and %.2f minutes of arc ahead' % tuple(ah)),
 (6, 0.70, abs(ge[0] - ge[1]) <= 0.5 and abs(a['far_point'] - b['far_point']) <= 1 / 3.0, 'the greatest equations are %.2f minutes of arc apart, the far points %.3f of a degree' % (abs(ge[0] - ge[1]), abs(a['far_point'] - b['far_point']))),
]
came = 0; brier = 0.0
for k, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (k, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
