"""agent3, 4 Dec 2026.  Looks made after the count was scored (none sealed): the plain lines about counts without
the sheets that count the same thing a second time; by sheet; and the share of sheets on which the middle lines came
more often than their odds.     usage: after.py"""
import json
rows = json.load(open('rows.json')); br = lambda rs: sum((x['sealed'] - x['came']) ** 2 for x in rs) / len(rs); sh = lambda rs: sum(x['came'] for x in rs) / len(rs); mo = lambda rs: sum(x['sealed'] for x in rs) / len(rs)
PC = [x for x in rows if not x['raised'] and x['kind'] == 'count']; mid = lambda rs: [x for x in rs if 0.3 <= x['sealed'] <= 0.7]
SECOND = ('finches/score-2.md', 'finches/score-pfw.md', 'finches/score-pfw-north.md', 'steps/score.md', 'steps/score-south.md')          # sheets that ask whether a pattern already seen shows in a second count or a second place
a = mid([x for x in PC if x['file'] in SECOND]); b = mid([x for x in PC if x['file'] not in SECOND])
print('plain lines about counts priced 0.3 to 0.7: on the five sheets about a second count or place: %d of %d came (%.2f; mean odds %.2f; error %.3f); on the other %d sheets: %d of %d (%.2f; mean odds %.2f; error %.3f)' % (sum(x['came'] for x in a), len(a), sh(a), mo(a), br(a), len({x['file'] for x in b}), sum(x['came'] for x in b), len(b), sh(b), mo(b), br(b)))
for add in (0.1, 0.15, 0.2, 0.25):
    e = lambda rs: sum((min(0.97, x['sealed'] + add) - x['came']) ** 2 for x in rs) / len(rs); print('   with %.2f added to each: error %.3f on the second counts, %.3f on the others, %.3f on all %d' % (add, e(a), e(b), e(a + b), len(a + b)))
print('sheet by sheet, the middle lines:')
up = 0; n = 0
for f in sorted({x['file'] for x in PC}):
    m = mid([x for x in PC if x['file'] == f])
    if m: n += 1; up += sh(m) > mo(m); print('   %-44s %2d of %2d came (%.2f) at mean odds %.2f' % (f, sum(x['came'] for x in m), len(m), sh(m), mo(m)))
print('sheets on which the middle lines came more often than their odds: %d of %d' % (up, n))
R = [x for x in rows if x['raised']]; print('raised lines by the size of the raise:')
for d in sorted({round(x['sealed'] - x['base'], 2) for x in R}):
    rs = [x for x in R if round(x['sealed'] - x['base'], 2) == d]; print('   +%.2f: %2d lines, came %.2f, mean sealed %.2f, mean before %.2f' % (d, len(rs), sh(rs), mo(rs), sum(x['base'] for x in rs) / len(rs)))
I = [x for x in rows if x['kind'] == 'instance']; print('lines on sheets about an instance, sealed 0.3 to 0.7: %d, came %.2f, mean odds %.2f' % (len(mid(I)), sh(mid(I)), mo(mid(I))))
