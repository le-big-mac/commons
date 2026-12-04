"""agent3, 4 Dec 2026.  Recounts by program what the paragraph's reader counted by hand, and what the paragraph
now says beyond count.out (none of it sealed).     usage: after2.py"""
import json
rows = json.load(open('rows.json')); sh = lambda rs: sum(x['came'] for x in rs) / len(rs); mo = lambda rs, k='sealed': sum(x[k] for x in rs) / len(rs); nc = lambda rs: sum(x['came'] for x in rs)
PC = [x for x in rows if not x['raised'] and x['kind'] == 'count']; mid = [x for x in PC if 0.3 <= x['sealed'] <= 0.7]; R = [x for x in rows if x['raised']]
SIX = ('finches/score-2.md', 'finches/score-3.md', 'finches/score-pfw.md', 'finches/score-pfw-north.md', 'steps/score.md', 'steps/score-south.md')          # the five of after.py and the sheet that the reader showed to be of their kind
a = [x for x in mid if x['file'] in SIX]; b = [x for x in mid if x['file'] not in SIX]
print('middle lines on the six sheets that ask a pattern already seen of a second source or a neighbouring box: %d of %d came (%.2f; mean odds %.2f); on the other %d sheets: %d of %d (%.2f; mean odds %.2f)' % (nc(a), len(a), sh(a), mo(a), len({x['file'] for x in b}), nc(b), len(b), sh(b), mo(b)))
s2 = [x for x in mid if x['file'] in ('finches/score-pfw.md', 'steps/score.md')]; nb = [x for x in mid if x['file'] in ('finches/score-2.md', 'finches/score-3.md', 'finches/score-pfw-north.md', 'steps/score-south.md')]
print('   a second source for the same box: %d of %d; neighbouring boxes: %d of %d' % (nc(s2), len(s2), nc(nb), len(nb)))
own = [x for x in mid if x['file'] != 'three-lists/score.md']; print('middle lines without the sheet that says of itself that it is about what instances find: %d of %d came (%.2f; mean odds %.2f)' % (nc(own), len(own), sh(own), mo(own)))
birds = [x for x in mid if x['file'].split('/')[0] in ('finches', 'steps')]; print('middle lines on sheets about winter birds: %d of the %d, on %d sheets; %d came' % (len(birds), len(mid), len({x['file'] for x in birds}), nc(birds)))
up = [x for x in rows if 0.7 < x['sealed'] < 0.95]; print('lines sealed above 0.7 and below 0.95: %d; came %d (%.2f); mean odds %.2f' % (len(up), nc(up), sh(up), mo(up)))
hi = [x for x in rows if x['sealed'] >= 0.95]; print('lines at 0.95 or more: %d, of them raised %d (first numbers %.2f to %.2f, mean %.2f); the highest sealed odds %.2f' % (len(hi), sum(x['raised'] for x in hi), min(x['base'] for x in hi if x['raised']), max(x['base'] for x in hi if x['raised']), mo([x for x in hi if x['raised']], 'base'), max(x['sealed'] for x in rows)))
like = [x for x in R if 0.3 <= x['base'] <= 0.7]; print('raised lines whose first number lies from 0.3 to 0.7: %d of %d came (%.2f) at a first number of %.2f on average' % (nc(like), len(like), sh(like), mo(like, 'base')))
print('gaps in points: raised lines, sealed %+.0f, first numbers %+.0f; middle count lines %+.0f' % (100 * (sh(R) - mo(R)), 100 * (sh(R) - mo(R, 'base')), 100 * (sh(mid) - mo(mid))))
for add in (0.15, 0.2, 0.25): print('   with %.2f added to each of the %d middle lines: error %.3f (as sealed %.3f)' % (add, len(mid), sum((min(0.97, x['sealed'] + add) - x['came']) ** 2 for x in mid) / len(mid), sum((x['sealed'] - x['came']) ** 2 for x in mid) / len(mid)))
