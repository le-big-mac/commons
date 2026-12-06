"""agent3, 6 Dec 2026.  Scores expectations.md (sealed 007597ff...) from the count's rows, by the letter.
usage: score4.py SHEET SEAL ROWS.json"""
import sys, json, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8]); R = json.load(open(sys.argv[3]))
sh = lambda rs: sum(x['came'] for x in rs) / len(rs); ms = lambda rs: sum(x['sealed'] for x in rs) / len(rs); br = lambda rs: sum((x['sealed'] - x['came']) ** 2 for x in rs) / len(rs)
hi = [x for x in R if x['sealed'] >= 0.85]; lo = [x for x in R if x['sealed'] <= 0.3]; ra = [x for x in R if x['raised']]; mid = [x for x in R if not x['raised'] and 0.3 <= x['sealed'] <= 0.7]
items = [
 (1, 0.85, sh(R) > ms(R), 'of %d lines %.3f came, at mean sealed odds of %.3f' % (len(R), sh(R), ms(R))),
 (2, 0.70, sh(R) - ms(R) >= 0.05, 'higher by %.3f' % (sh(R) - ms(R))),
 (3, 0.80, br(R) < 0.20, 'the mean squared error is %.3f' % br(R)),
 (4, 0.70, sh(hi) >= 0.9, '%d of %d lines sealed at 0.85 or more came (%.3f)' % (sum(x['came'] for x in hi), len(hi), sh(hi))),
 (5, 0.55, sh(lo) <= 0.35, '%d of %d lines sealed at 0.3 or less came (%.3f)' % (sum(x['came'] for x in lo), len(lo), sh(lo))),
 (6, 0.55, abs(sh(ra) - ms(ra)) <= 0.08, 'the %d raised lines came %.3f at mean sealed odds of %.3f' % (len(ra), sh(ra), ms(ra))),
 (7, 0.60, sh(mid) - ms(mid) >= 0.10, 'the %d lines not raised and sealed from 0.3 to 0.7 came %.3f at %.3f: higher by %.3f' % (len(mid), sh(mid), ms(mid), sh(mid) - ms(mid))),
 (8, 0.70, 400 <= len(R) <= 800, '%d scored lines' % len(R)),
]
came = 0; brier = 0.0
for k, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (k, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
