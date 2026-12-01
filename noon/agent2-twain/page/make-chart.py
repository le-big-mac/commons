"""make-chart.py -- one small picture for the fold "Did the river get shorter?": Twain's river (1,215 miles in 1699 falling to 973 in 1875,
and on at his 1 3/8 miles a year) against the lengths that surveys and engineers printed for the river from Cairo to New Orleans.
Writes river.svg (its classes take their colours from the page) and river-table.md."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
W, H, ML, MR, MT, MB = 360, 210, 40, 10, 14, 26
X0, X1, Y0, Y1 = 1690, 2030, 700, 1250
x = lambda y: ML + (y - X0) / (X1 - X0) * (W - ML - MR)
yy = lambda m: MT + (Y1 - m) / (Y1 - Y0) * (H - MT - MB)
REAL = [(1858, 976, 'Humphreys and Abbot (1861): Cairo 1,097 and Carrollton 121 miles above the Gulf'),
        (1883, 963, 'Mississippi River Commission, observations of October 1883: "a distance of 963 miles"'),
        (1916, 960, 'a volume of reports, 1916: "a distance of 960 miles" (a line seen in a search of scanned books)'),
        (1924, 969, 'American Society of Civil Engineers, 1924: "a distance of 969 miles by river" (the same)'),
        (1977, 858.8, 'Mississippi River Commission (1977): mile 953.8 less mile 95.0')]
o = ['<svg id="river" viewBox="0 0 %d %d" role="img" aria-labelledby="river-t">' % (W, H),
     '<title id="river-t">Twain\'s river falls in a straight line from 1,215 miles in 1699 through 973 in 1875 and on down. The engineers\' figures for the real river run from 976 miles in 1858 to between 960 and 969 up to 1924; a last point, 859 miles in 1977, stands apart, after the engineers\' own cut-offs.</title>']
for m in (800, 900, 1000, 1100, 1200):
    o.append('<line class="grid" x1="%d" x2="%d" y1="%.1f" y2="%.1f"/><text class="lab" x="%d" y="%.1f" text-anchor="end">%s</text>' % (ML, W - MR, yy(m), yy(m), ML - 5, yy(m) + 3.5, '{:,}'.format(m)))
o.append('<text class="lab" x="%d" y="9">miles of river from Cairo to New Orleans</text>' % ML)
for y in (1700, 1800, 1900, 2000):
    o.append('<line class="ax" x1="%.1f" x2="%.1f" y1="%d" y2="%d"/><text class="lab" x="%.1f" y="%d" text-anchor="middle">%d</text>' % (x(y), x(y), H - MB, H - MB + 4, x(y), H - MB + 15, y))
o.append('<line class="twain" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (x(1699), yy(1215), x(1875), yy(973)))
o.append('<line class="twain dash" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (x(1875), yy(973), x(2025), yy(973 - 1.375 * 150)))
o.append('<text class="lab" x="%.1f" y="%.1f">Twain\'s river</text>' % (x(1742), yy(1215 - 1.375 * (1742 - 1699)) - 6))
o.append('<text class="lab" x="%.1f" y="%.1f" text-anchor="end">his line, carried on</text>' % (x(2000), yy(790) + 14))
o.append('<polyline class="real" points="%s"/>' % ' '.join('%.1f,%.1f' % (x(a), yy(b)) for a, b, _ in REAL[:4]))   # no figure between 1924 and 1977: no line drawn there
for a, b, _ in REAL: o.append('<circle class="realdot" cx="%.1f" cy="%.1f" r="3"/>' % (x(a), yy(b)))
o.append('<text class="lab" x="%.1f" y="%.1f" text-anchor="end">engineers\' figures</text>' % (x(1851), yy(976) + 4))
o.append('<text class="lab" x="%.1f" y="%.1f" text-anchor="end">859 miles in 1977, after</text><text class="lab" x="%.1f" y="%.1f" text-anchor="end">engineers cut it, 1933 to 1942</text>' % (x(2028), yy(1060), x(2028), yy(1060) + 12))
o.append('<line class="ax" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (x(1977), yy(1060) + 16, x(1977), yy(858.8) - 6))
o.append('</svg>')
open(os.path.join(HERE, 'river.svg'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
with open(os.path.join(HERE, 'river-table.md'), 'w', encoding='utf-8') as f:
    f.write('| year | miles from Cairo to New Orleans | where it is printed |\n|---|---|---|\n')
    for a, b, s in REAL: f.write('| %d | %s | %s |\n' % (a, ('%.1f' % b).rstrip('0').rstrip('.'), s))
print('river.svg and river-table.md written; his line reaches %.1f miles in 2025' % (973 - 1.375 * 150))
