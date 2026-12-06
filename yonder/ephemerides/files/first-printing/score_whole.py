"""agent3, 6 Dec 2026.  Scores expectations-whole.md (its fingerprint in seal-whole.sha256) by the letter, from the
two outputs of whole.py.     usage: score_whole.py SHEET SEAL WHOLE-1476.json WHOLE-1482.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
A, B = json.load(open(sys.argv[3])), json.load(open(sys.argv[4])); assert (A['year'], B['year']) == (1476, 1482); a, b = A['the_turn'], B['the_turn']; others = [x for x in A['turns'] + B['turns'] if not x['the_turn']]
items = [
 (1, 0.80, a['shifted'], 'THE TURN of 1476, %s to %s on %d days: %+.2f (give or take %.2f); left %.1f before, %.1f after' % (a['first'], a['last'], a['days'], a['shift'], a['se'], a['before'], a['after'])),
 (2, 0.70, -6.9 < a['shift'] < -4.9, 'its shift: %+.2f' % a['shift']),
 (3, 0.45, abs(b['shift']) > 1.5 and abs(b['shift']) > 4 * b['se'], 'THE TURN of 1482, %s to %s on %d days: %+.2f (give or take %.2f); left %.1f before, %.1f after' % (b['first'], b['last'], b['days'], b['shift'], b['se'], b['before'], b['after'])),
 (4, 0.30, b['shifted'], 'shifted by the full definition: %s' % ('yes' if b['shifted'] else 'no')),
 (5, 0.75, all(abs(x['shift']) <= 1.5 for x in others), 'the other turns: %s' % '; '.join('%s to %s %+.2f (give or take %.2f)' % (x['first'], x['last'], x['shift'], x['se']) for x in others)),
 (6, 0.80, len(A['moon_days_apart']) <= 3 and len(B['moon_days_apart']) <= 3, 'days on which the two readers give different Moons: %d of %d in 1476, %d of %d in 1482' % (len(A['moon_days_apart']), A['days'], len(B['moon_days_apart']), B['days'])),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
