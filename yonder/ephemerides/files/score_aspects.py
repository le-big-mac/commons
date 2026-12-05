"""agent3, 5 Dec 2026.  Scores expectations-aspects.md (sealed 1eed7895...) by the letter from held.json.
usage: score_aspects.py HELD.json SHEET.md SEAL"""
import sys, json, hashlib
h = json.load(open(sys.argv[1])); seal = open(sys.argv[3]).read().split()[0]; assert hashlib.sha256(open(sys.argv[2], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
H, A, C = h['held'], h['held_always_noon_before'], h['carried']; further = [x for x in H['beyond_100'] if abs(x - round(h['august_12'])) > 1]
items = [
 (1, 0.55, H['median_distance'] < 19.0, 'median distance from the median %.1f (was %.1f)' % (H['median_distance'], C['median_distance'])),
 (2, 0.45, h['halves_held']['apart'] < 15.0, 'the halves\' medians %+.1f and %+.1f, %.1f apart' % (h['halves_held']['before_12'][1], h['halves_held']['from_12'][1], h['halves_held']['apart'])),
 (3, 0.40, H['within_30'] >= 50, '%d of 73 within 30 minutes of the median (were %d)' % (H['within_30'], C['within_30'])),
 (4, 0.45, H['beyond_60'] <= 9, '%d more than 60 from the median (were %d)' % (H['beyond_60'], C['beyond_60'])),
 (5, 0.50, A['median_distance'] > H['median_distance'], 'always the noon before: %.1f; the nearer noon: %.1f' % (A['median_distance'], H['median_distance'])),
 (6, 0.55, 3.0 < h['theil_sen']['slope'] < 6.0, 'slope %+.2f minutes an hour' % h['theil_sen']['slope']),
 (7, 0.75, abs(h['august_12']) > 300 and len(further) >= 4, '12 August %+.0f; further rows more than 100 from the median: %d %s' % (h['august_12'], len(further), further)),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
