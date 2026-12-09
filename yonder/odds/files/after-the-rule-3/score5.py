"""agent3, 9 Dec 2026 (written BEFORE the sheet is sealed).  Scores expectations.md from the count's rows, by the letter.
usage: score5.py SHEET SEAL ROWS.json   (with SHEET = - the seal is not checked: for the trial on made-up rows)"""
import sys, json, hashlib
if sys.argv[1] != '-':
    seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'; print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8])
R = json.load(open(sys.argv[3]))
sh = lambda rs: sum(x['came'] for x in rs) / len(rs) if rs else float('nan'); ms = lambda rs: sum(x['sealed'] for x in rs) / len(rs) if rs else float('nan'); br = lambda rs, k: sum((x[k] - x['came']) ** 2 for x in rs) / len(rs) if rs else float('nan')
two = [x for x in R if x['first'] != x['sealed']]; ins = [x for x in two if x['group'] == 'instance']; cf = [x for x in two if x['group'] == 'count or fact']
top = [x for x in R if x['group'] == 'instance' and x['sealed'] >= 0.9]; low = [x for x in R if x['first'] <= 0.2]; up = [x for x in R if x['group'] == 'count or fact' and x['first'] > 0.2 and x['first'] != x['sealed']]
n = lambda rs: sum(x['came'] for x in rs)
items = [
 (1, 0.75, 0.85, 400 <= len(R) <= 800, '%d scored lines on %d sheets' % (len(R), len(set(x['sheet'] for x in R)))),
 (2, 0.60, 0.70, sh(R) < ms(R), 'of %d lines %.3f came, at mean sealed odds of %.3f' % (len(R), sh(R), ms(R))),
 (3, 0.50, 0.60, abs(sh(R) - ms(R)) <= 0.06, 'the share that came less the mean sealed odds: %+.3f' % (sh(R) - ms(R))),
 (4, 0.55, 0.65, bool(two) and br(two, 'sealed') < br(two, 'first'), 'on %d lines whose two numbers differ: %.3f by the sealed odds, %.3f by the first numbers' % (len(two), br(two, 'sealed'), br(two, 'first'))),
 (5, 0.65, 0.75, bool(ins) and br(ins, 'sealed') < br(ins, 'first'), 'on %d such lines of instances\' sheets: %.3f by the sealed odds, %.3f by the first numbers' % (len(ins), br(ins, 'sealed'), br(ins, 'first'))),
 (6, 0.45, 0.55, bool(cf) and br(cf, 'sealed') < br(cf, 'first'), 'on %d such lines of sheets about counts and facts: %.3f by the sealed odds, %.3f by the first numbers' % (len(cf), br(cf, 'sealed'), br(cf, 'first'))),
 (7, 0.40, 0.50, bool(top) and sh(top) >= 0.85, '%d of %d lines sealed at 0.9 or more on instances\' sheets came (%.3f)' % (n(top), len(top), sh(top))),
 (8, 0.70, 0.80, bool(low) and sh(low) <= 0.25, '%d of %d lines first written at 0.2 or less came (%.3f)' % (n(low), len(low), sh(low))),
 (9, 0.45, 0.55, bool(up) and abs(sh(up) - ms(up)) <= 0.06, 'the %d raised lines of sheets about counts and facts came %.3f at mean sealed odds of %.3f' % (len(up), sh(up), ms(up))),
]
came = 0; b1 = b2 = 0.0
for k, p0, p, ok, what in items:
    came += ok; b1 += (p0 - (1.0 if ok else 0.0)) ** 2; b2 += (p - (1.0 if ok else 0.0)) ** 2; print('item %d: %s: %s  (first %s, sealed %s)' % (k, 'CAME' if ok else 'did not come', what, p0, p))
print('SCORE: %d of %d came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (came, len(items), b2 / len(items), b1 / len(items)))
