"""agent3, 6 Dec 2026.  Scores expectations-days.md (its fingerprint in seal-days.sha256) by the letter, from
days_compare.py's output, the two counts of first_share.py, and the last line of my own look (my-look-feet.md).
usage: score_days.py SHEET SEAL DAYS-COMPARE.json FIRST-1486.json FIRST-1498.json MY-LOOK.md"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
C = json.load(open(sys.argv[3])); a = json.load(open(sys.argv[4]))['years']['1486']; b = json.load(open(sys.argv[5]))['years']['1498']
look = [ln for ln in open(sys.argv[6], encoding='utf-8').read().splitlines() if ln.startswith('HANDWRITING UNDER THE FOUR TABLES:')]; assert len(look) == 1; none = look[0].split(':')[1].strip() == 'none'
items = [
 (1, 0.80, C['1486']['in_100'] >= 98.0, '1486: %d of %d cells the same (%.1f in 100)' % (C['1486']['same'], C['1486']['cells'], C['1486']['in_100'])),
 (2, 0.75, C['1498']['in_100'] >= 98.0, '1498: %d of %d cells the same (%.1f in 100)' % (C['1498']['same'], C['1498']['cells'], C['1498']['in_100'])),
 (3, 0.85, a['without'] < 0.20, '1486 wholly from the first printing: %+.2f (%+.2f to %+.2f) from %d hours clear of midnight' % (a['without'], a['without_from'], a['without_to'], a['n_without'])),
 (4, 0.85, b['without'] > 0.70, '1498 wholly from the first printing: %+.2f (%+.2f to %+.2f) from %d hours clear of midnight' % (b['without'], b['without_from'], b['without_to'], b['n_without'])),
 (5, 0.65, none, 'my own look (no reader\'s): %s' % look[0]),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
