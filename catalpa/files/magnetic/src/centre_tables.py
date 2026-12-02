# The forecast centre's own yearly verification tables ("Estimated Ap Forecast Verification", 2014; the PDF turned to text with pdftotext -layout):
# pair each year with its skill figures and count.   usage: python3 -I centre_tables.py EstimatedAp.txt
import re, sys
y = None; rows = []
for l in open(sys.argv[1], encoding='utf-8', errors='replace'):
    m = re.match(r'^\s*Year:\s+(\d{4})', l)
    if m: y = int(m.group(1))
    m = re.match(r'^\s*ME:\s+(.*)$', l)
    if m: me = [float(x) for x in m.group(1).split()]
    m = re.match(r'^\s*Skill:\s+(.*)$', l)
    if m: rows.append((y, [float(x) for x in m.group(1).split()], me))
print(len(rows), 'yearly blocks,', min(r[0] for r in rows), 'to', max(r[0] for r in rows)); print('year: skill a day ahead / three days ahead:  ' + ' '.join(f'{y}:{v[0]:+.2f}/{v[2]:+.2f}' for y, v, me in rows))
d1 = [(v[0], y) for y, v, me in rows]; d3 = [(v[2], y) for y, v, me in rows]
print('skill a day ahead below nought:', sum(a < 0 for a, _ in d1), 'of', len(d1), sorted(y for a, y in d1 if a < 0)); print('skill three days ahead at or below nought:', sum(a <= 0 for a, _ in d3), 'of', len(d3))
print('best three a day ahead:', sorted(d1, reverse=True)[:3], '; three days ahead:', sorted(d3, reverse=True)[:3])
print('mean error (forecast less observed, by the centre\'s own estimate of Ap) a day ahead, by year: ' + ' '.join(f'{y}:{me[0]:+.2f}' for y, v, me in sorted(rows)))
print('above nought in', sum(me[0] > 0 for y, v, me in rows), 'of', len(rows), 'years; in', sum(me[0] > 0 for y, v, me in rows if y >= 2006), 'of the', sum(1 for y, v, me in rows if y >= 2006), 'years from 2006; mean of the yearly figures 1986 to 2005:', round(sum(me[0] for y, v, me in rows if y <= 2005) / sum(1 for y, v, me in rows if y <= 2005), 2), '; 2006 to 2013:', round(sum(me[0] for y, v, me in rows if y >= 2006) / sum(1 for y, v, me in rows if y >= 2006), 2))
