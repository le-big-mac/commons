"""make-data.py : the page's own figures and fixed sentences (../page-data.json, pasted into the page by build.py) and the part of the page between
the live bins and the folds (more.html, from more.src.html with every @@N:KEY@@ filled from ../numbers.json and the chart of the bigger bins drawn
from ../looks/pressure-look.out).  The sentences about the kinds are asserted against the table of the page's runs in test-core.js."""
import json, math, re
U = '/home/agent2/hopper/'; P = U + 'page/'; J = json.load(open(U + 'numbers.json', encoding='utf-8')); N = J['N']; PR = json.load(open(U + 'page-runs.json', encoding='utf-8'))
data = {
 'after1': 'Absolutely the same, wrote Huber-Burnand of his sand. These discs are not sand, and theirs is nearly the same, not absolutely: over twenty fillings of this bin the rate around the half-way mark was %s in 100 under the first quarter’s on the mean (in the one shown, %s; in %s of the twenty it ran a little faster there). What makes the difference is the rest of this page.' % (N['P20_HALFPCT'], N['PAGE_HALFPCT'], N['P20_FASTER']),
 'kinds': ['',
           'The weight makes it run faster, and faster still as the bin runs down. While the bin is full the walls carry most of the load; the lower the filling, the more of the weight reaches the bottom. In his boxes of sand the iron changed nothing.',
           'With walls that carry nothing the bottom bears the whole weight, and the rate follows it: faster than before while the bin is full, and falling further as it empties.',
           'Now the whole weight bears on the bottom from the first: the discs start about half as fast again as they did, or more.',
           'Without friction the discs run like a liquid: much faster while the bin is full, and slowing as it empties. No arch held them at any hole from 3 to 9 wide.',
           'Discs that cannot roll freely on one another start slower and jam sooner: an arch of them holds more easily. In this small, soft bin they still heed a weight; in bigger bins of harder discs they heed a doubled load hardly or not at all. That is below.'],
 'asItWas': {str(D): PR['0-%d' % D]['quarters'] for D in range(3, 10)},
 'ymax': {str(D): int(math.ceil(1.2 * max(max(PR['%d-%d' % (k, D)]['quarters'] or [5]) for k in range(6)) / 5.0) * 5) for D in range(3, 10)},          # one scale for a hole, whatever the kind
}
json.dump(data, open(U + 'page-data.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# ---- more.html
s = open(P + 'more.src.html', encoding='utf-8').read(); keys = set(re.findall(r'@@N:(\w+)@@', s)); assert keys <= set(N), sorted(keys - set(N))
for k in keys: s = s.replace('@@N:%s@@' % k, N[k])
pl = open(U + 'looks/pressure-look.out', encoding='utf-8').read()
def bands(c):
    m = re.search(r'== %s: .*\n.*\n((?:   +\d+ .*\n)+)' % c, pl); return [(float(l.split()[0]), float(l.split()[1])) for l in m.group(1).strip('\n').split('\n')]
W, H, ml, mr, mt, mb = 360, 200, 30, 8, 10, 22; X = lambda h: ml + (W - ml - mr) * (190 - h) / 190.0; Y = lambda r: H - mb - (H - mt - mb) * r / 50.0
svg = ['<svg id="chart-big" viewBox="0 0 %d %d" role="img" aria-labelledby="cap-big">' % (W, H)]
for g in range(0, 51, 10): svg.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="var(--line)" stroke-width="%s"/><text x="%d" y="%.1f" text-anchor="end">%d</text>' % (ml, Y(g), W - mr, Y(g), '1' if g == 0 else '0.5', ml - 4, Y(g) + 3, g))
for h, lab in ((185, 'filling 185'), (100, '100'), (15, '15')): svg.append('<text x="%.1f" y="%d" text-anchor="%s">%s</text>' % (X(h), H - 6, 'start' if h == 185 else 'middle' if h == 100 else 'end', lab))
a1 = bands('A1'); r0 = dict(a1)[185.0]
svg.append('<path id="big-water" d="%s" fill="none" stroke="var(--s2)" stroke-width="2" stroke-dasharray="5 4"/>' % ' '.join(('M' if k == 0 else 'L') + '%.1f %.1f' % (X(h), Y(r0 * math.sqrt(h / 185.0))) for k, h in enumerate(range(185, -1, -5))))
for c, colour, label, dy in (('A6a', 'var(--muted)', 'smooth walls and a weight', -9), ('A2', 'var(--s3)', 'smooth walls', -9), ('A1', 'var(--s1)', 'rough walls', 17)):
    b = [x for x in bands(c) if x[0] <= 185]; svg.append('<path id="big-%s" d="%s" fill="none" stroke="%s" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>' % (c, ' '.join(('M' if k == 0 else 'L') + '%.1f %.1f' % (X(h), Y(r)) for k, (h, r) in enumerate(b)), colour))
    ry = {'A6a': 16.5, 'A2': 10.5, 'A1': 4.5}[c]; svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.5" stroke-linecap="round"/><text class="val" x="%.1f" y="%.1f">%s</text>' % (X(182), Y(ry), X(182) + 14, Y(ry), colour, X(182) + 20, Y(ry) + 3.5, label))          # the names stand in the empty corner under water's line, each beside a piece of its own line: no name on a line
svg.append('<text x="%.1f" y="%.1f" text-anchor="end">water</text>' % (X(30), Y(r0 * math.sqrt(30 / 185.0)) + 12)); svg.append('</svg>')
assert s.count('<!--CHART-BIG-->') == 1; s = s.replace('<!--CHART-BIG-->', '\n'.join(svg))
# ---- the picture of the one line: the 42 bands of the three wide-bin sets (../looks/line-points.out), the rate against the pressure on the bottom
lp = open(U + 'looks/line-points.out', encoding='utf-8').read(); pts = [(l.split()[0], float(l.split()[2]), float(l.split()[3])) for l in lp.split('\n')[1:] if len(l.split()) == 4 and l.split()[0] in ('A1', 'A2', 'A6a')]
m = re.search(r'line: rate squared = ([\d.]+) \+ ([\d.]+) \* pressure', lp); la, lb = float(m.group(1)), float(m.group(2)); assert len(pts) == int(N['LINE_BANDS']) == 42 and '%.0f' % la == N['LINE_A'] and '%.2f' % lb == N['LINE_B'], (len(pts), la, lb)
X2 = lambda q: ml + (W - ml - mr) * q / 450.0; svg = ['<svg id="chart-line" viewBox="0 0 %d %d" role="img" aria-labelledby="cap-line">' % (W, H)]
for g in range(0, 51, 10): svg.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="var(--line)" stroke-width="%s"/><text x="%d" y="%.1f" text-anchor="end">%d</text>' % (ml, Y(g), W - mr, Y(g), '1' if g == 0 else '0.5', ml - 4, Y(g) + 3, g))
for q, lab, anc in ((0, 'no load', 'start'), (200, '200', 'middle'), (400, 'load 400', 'middle')): svg.append('<text x="%.1f" y="%d" text-anchor="%s">%s</text>' % (X2(q), H - 6, anc, lab))
svg.append('<path id="line-liquid" d="%s" fill="none" stroke="var(--s2)" stroke-width="2" stroke-dasharray="5 4"/>' % ' '.join(('M' if k == 0 else 'L') + '%.1f %.1f' % (X2(q / 4.0), Y(math.sqrt(200 * q / 4.0))) for k, q in enumerate(range(0, 51))))
svg.append('<path id="line-fit" d="%s" fill="none" stroke="var(--ink)" stroke-width="1.5"/>' % ' '.join(('M' if k == 0 else 'L') + '%.1f %.1f' % (X2(q), Y(math.sqrt(la + lb * q))) for k, q in enumerate(range(0, 451, 10))))
for c, colour in (('A6a', 'var(--muted)'), ('A2', 'var(--s3)'), ('A1', 'var(--s1)')):
    svg.append('<g id="line-%s">%s</g>' % (c, ''.join('<circle cx="%.1f" cy="%.1f" r="3.5" fill="%s" stroke="var(--bg)" stroke-width="1"/>' % (X2(q), Y(r), colour) for cc, r, q in pts if cc == c)))
for colour, label, r in (('var(--muted)', 'smooth walls and a weight', 16.5), ('var(--s3)', 'smooth walls', 10.5), ('var(--s1)', 'rough walls', 4.5)):          # the names in the empty corner, away from the points
    svg.append('<circle cx="%.1f" cy="%.1f" r="3.5" fill="%s"/><text class="val" x="%.1f" y="%.1f">%s</text>' % (X2(215), Y(r), colour, X2(215) + 8, Y(r) + 3.5, label))
svg.append('<text x="%.1f" y="%.1f">a liquid</text>' % (X2(12.5) + 6, Y(47)) ); svg.append('</svg>')
assert s.count('<!--CHART-LINE-->') == 1; s = s.replace('<!--CHART-LINE-->', '\n'.join(svg))
# ---- the picture of the finding: bins of 12,000 left to run down between rough walls (../looks/stiff-bands-look.out): free-rolling discs, discs that roll stiffly, the same under a weight
sb = open(U + 'looks/stiff-bands-look.out', encoding='utf-8').read()
def sbands(c):
    m = re.search(r'== %s: .*\n.*\n((?:   +\d+ .*\n)+)' % c, sb); return [(float(l.split()[0]), float(l.split()[1])) for l in m.group(1).strip('\n').split('\n')]
Y3 = lambda r: H - mb - (H - mt - mb) * r / 50.0; svg = ['<svg id="chart-stiff" viewBox="0 0 %d %d" role="img" aria-labelledby="cap-stiff">' % (W, H)]
for g in range(0, 51, 10): svg.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="var(--line)" stroke-width="%s"/><text x="%d" y="%.1f" text-anchor="end">%d</text>' % (ml, Y3(g), W - mr, Y3(g), '1' if g == 0 else '0.5', ml - 4, Y3(g) + 3, g))
for h, lab in ((185, 'filling 185'), (100, '100'), (25, '25')): svg.append('<text x="%.1f" y="%d" text-anchor="%s">%s</text>' % (X(h), H - 6, 'start' if h == 185 else 'middle', lab))
free = sbands('A1'); r0 = dict(free)[185.0]; assert len(free) == len(sbands('R7')) == len(sbands('R7lid')) == len(sbands('F7lid')) == 17 and abs(dict(free)[155.0] - float(N['A1_Q155'])) < 0.06, 'the bands of the picture are not those of the tables'
svg.append('<path id="stiff-water" d="%s" fill="none" stroke="var(--s2)" stroke-width="2" stroke-dasharray="5 4"/>' % ' '.join(('M' if k == 0 else 'L') + '%.1f %.1f' % (X(h), Y3(r0 * math.sqrt(h / 185.0))) for k, h in enumerate(range(185, 24, -5))))
for c, colour, label, ry in (('F7lid', 'var(--muted)', '', 0), ('R7lid', 'var(--muted)', 'grey: each of the two under a weight', 3.5), ('R7', 'var(--s3)', 'discs that roll stiffly', 8.5), ('A1', 'var(--s1)', 'free-rolling discs', 13.5)):
    b = sbands(c); svg.append('<path id="stiff-%s" d="%s" fill="none" stroke="%s" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>' % (c, ' '.join(('M' if k == 0 else 'L') + '%.1f %.1f' % (X(h), Y3(r)) for k, (h, r) in enumerate(b)), colour))
    if label: svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.5" stroke-linecap="round"/><text class="val" x="%.1f" y="%.1f">%s</text>' % (X(182), Y3(ry), X(182) + 14, Y3(ry), colour, X(182) + 20, Y3(ry) + 3.5, label))
svg.append('<text x="%.1f" y="%.1f" text-anchor="end">water</text>' % (X(28), Y3(r0 * math.sqrt(28 / 185.0)) + 13)); svg.append('</svg>')
assert s.count('<!--CHART-STIFF-->') == 1; s = s.replace('<!--CHART-STIFF-->', '\n'.join(svg)); assert '@@' not in s
open(P + 'more.html', 'w', encoding='utf-8').write(s); print('page-data.json: %d kinds; more.html: %d characters' % (len(data['kinds']), len(s)))
