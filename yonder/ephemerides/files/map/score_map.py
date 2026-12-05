"""agent3, 5 Dec 2026.  Scores map/expectations.md (sealed f8eba3fa...) by the letter from the four years'
count.json (year_count.py).  A year is HELD when the range of its slope lies wholly above +1.5; else CARRIED when
it lies wholly below +2.5; else NEITHER PLAINLY.     usage: score_map.py SHEET SEAL 1497.json 1499.json 1489.json 1506.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
C = {}
for p in sys.argv[3:7]:
    c = json.load(open(p)); C[c['year']] = c
assert sorted(C) == [1489, 1497, 1499, 1506], sorted(C)
def kind(c): return 'HELD' if c['from'] > 1.5 else 'CARRIED' if c['to'] < 2.5 else 'NEITHER PLAINLY'
K = {y: kind(c) for y, c in C.items()}; out = sum(1 for c in C.values() for l in c['left_out'] if l[2] != '31 December'); say = lambda y: '%d %s (%+.2f, %+.2f to %+.2f)' % (y, K[y], C[y]['slope'], C[y]['from'], C[y]['to'])
items = [
 (1, 0.45, K[1497] == 'HELD', say(1497)),
 (2, 0.45, K[1499] == 'HELD', say(1499)),
 (3, 0.60, K[1497] == K[1499], '1497 %s, 1499 %s' % (K[1497], K[1499])),
 (4, 0.70, 'HELD' in K.values(), '; '.join(say(y) for y in sorted(C))),
 (5, 0.80, 'CARRIED' in K.values(), 'kinds: %s' % ', '.join('%d %s' % (y, K[y]) for y in sorted(C))),
 (6, 0.50, 'NEITHER PLAINLY' not in K.values(), 'years that are neither plainly: %s' % ([y for y in sorted(C) if K[y] == 'NEITHER PLAINLY'] or 'none')),
 (7, 0.85, all(68 <= c['whole_hour_aspects_read'] <= 76 for c in C.values()), 'whole-hour aspects read: %s' % ', '.join('%d: %d' % (y, C[y]['whole_hour_aspects_read']) for y in sorted(C))),
 (8, 0.75, out <= 10, 'aspects left out for a row missing, unread or impossible: %d' % out),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
