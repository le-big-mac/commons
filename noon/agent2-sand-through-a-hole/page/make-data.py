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
assert s.count('<!--CHART-STIFF-->') == 1; s = s.replace('<!--CHART-STIFF-->', '\n'.join(svg))
# ---- the map of the bin's lower part (../looks/inside-map.out): where the discs stand and how fast they sink, free rolling above, stiff rolling below
im = open(U + 'looks/inside-map.out', encoding='utf-8').read(); maps = {}
for m in re.finditer(r'== (I-\w+-low): .*\n((?: *\d+ .*\n)+)', im): maps[m.group(1)] = {int(l.split()[0]): l.split()[1:] for l in m.group(2).strip('\n').split('\n')}
assert set(maps) == {'I-free-low', 'I-stiff-low'} and all(len(maps[c]) == 24 and all(len(r) == 40 for r in maps[c].values()) for c in maps), 'the map is not 24 lines of 40 squares'
CELL, NR, X0 = 8.5, 20, 10.0; MH = NR * CELL; svg = ['<svg id="chart-inside" viewBox="0 0 360 %d" role="img" aria-labelledby="cap-inside">' % int(2 * MH + 112)]; nstand = {}
def klass(tok): return 'st' if tok == 'S' else None if tok == '-' else 'q1' if float(tok) < 0.05 else 'q2' if float(tok) < 0.2 else 'q3' if float(tok) < 0.5 else 'q4'
for k, (c, name) in enumerate((('I-free-low', 'free-rolling discs'), ('I-stiff-low', 'discs that roll stiffly'))):
    top = 14 + k * (MH + 50); cells = []; nstand[c] = 0
    for y in range(NR):          # squares of one kind that lie side by side in a line are drawn as one bar (data-n says how many squares it is)
        x = 0
        while x < 40:
            kl = klass(maps[c][y][x]); x1 = x
            while x1 + 1 < 40 and klass(maps[c][y][x1 + 1]) == kl: x1 += 1
            if kl is not None: nstand[c] += (x1 - x + 1) * (kl == 'st'); cells.append('<rect class="%s" data-n="%d" x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="var(--%s)"/>' % (kl, x1 - x + 1, X0 + x * CELL, top + (NR - 1 - y) * CELL, (x1 - x + 1) * CELL + 0.3, CELL + 0.3, 'sandB' if kl == 'st' else kl))
            x = x1 + 1
    svg.append('<text class="val" x="%.1f" y="%.1f">%s</text><g id="inside-%s">%s</g>' % (X0, top - 4, name, c.split('-')[1], ''.join(cells)))
    yb = top + MH; svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--wall)" stroke-width="2"/><line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--wall)" stroke-width="2"/>' % (X0, yb + 1, X0 + 16 * CELL, yb + 1, X0 + 24 * CELL, yb + 1, X0 + 40 * CELL, yb + 1))
    svg.append('<text x="%.1f" y="%.1f" text-anchor="middle">the hole</text>' % (X0 + 20 * CELL, yb + 12))
    ly = yb + 20; lx = X0
    # the key stands under each of the two pictures, so that neither is seen without it on a phone
    for kl, label, w in (('st', 'standing', 72), ('q1', 'under 0.05', 82), ('q2', 'to 0.2', 58), ('q3', 'to 0.5', 58), ('q4', 'over 0.5', 0)):
        svg.append('<rect class="key" x="%.1f" y="%.1f" width="9" height="9" fill="var(--%s)"/><text class="val" x="%.1f" y="%.1f">%s</text>' % (lx, ly, 'sandB' if kl == 'st' else kl, lx + 12, ly + 8, label)); lx += w
svg.append('</svg>'); assert nstand['I-stiff-low'] > 2 * nstand['I-free-low'] > 0, nstand
assert s.count('<!--CHART-INSIDE-->') == 1; s = s.replace('<!--CHART-INSIDE-->', '\n'.join(svg))
# ---- the five places of the ninth sheet: a drawing of the bin's lower part (no data: the places as the program has them)
PX, PX0, PT, PH = 8.5, 10.0, 6.0, 24; pyb = PT + PH * PX; pmid = PX0 + 20 * PX; wtop = pyb - 16 * math.tan(math.radians(30)) * PX
svg = ['<svg id="chart-places" viewBox="0 0 360 %d" role="img" aria-labelledby="cap-places">' % int(pyb + 22)]
svg.append('<rect id="place-F" x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="var(--muted)" fill-opacity="0.16"/>' % (PX0, PT, 40 * PX, PH * PX))
for pid, r, op in (('place-U', 20, 0.30), ('place-N', 8, 0.46), ('place-M', 4, 0.68)):
    svg.append('<path id="%s" d="M%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f Z" fill="var(--muted)" fill-opacity="%s" stroke="var(--bg)" stroke-width="1.5"/>' % (pid, pmid - r * PX, pyb, r * PX, r * PX, pmid + r * PX, pyb, op))
svg.append('<path id="place-H1" d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z" fill="var(--sandB)" stroke="var(--bg)" stroke-width="1.5"/><path id="place-H2" d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z" fill="var(--sandB)" stroke="var(--bg)" stroke-width="1.5"/>' % (PX0, pyb, pmid - 4 * PX, pyb, PX0, wtop, PX0 + 40 * PX, pyb, pmid + 4 * PX, pyb, PX0 + 40 * PX, wtop))
svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--wall)" stroke-width="2"/><line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--wall)" stroke-width="2"/>' % (PX0, pyb + 1, pmid - 4 * PX, pyb + 1, pmid + 4 * PX, pyb + 1, PX0 + 40 * PX, pyb + 1))
for label, lx, ly in (('far above', pmid, PT + 16), ('the outer ring', pmid, pyb - 13.5 * PX), ('the inner ring', pmid, pyb - 5.4 * PX), ('the mouth', pmid, pyb - 1.3 * PX)):
    svg.append('<text class="val" x="%.1f" y="%.1f" text-anchor="middle" paint-order="stroke" stroke="var(--bg)" stroke-width="3" stroke-linejoin="round">%s</text>' % (lx, ly, label))
# each name has a rim of the page's ground round it, so that it reads on any of the greys and on the brown, light or dark
svg.append('<text class="val" x="%.1f" y="%.1f" paint-order="stroke" stroke="var(--bg)" stroke-width="3" stroke-linejoin="round">a wedge</text><text class="val" x="%.1f" y="%.1f" text-anchor="end" paint-order="stroke" stroke="var(--bg)" stroke-width="3" stroke-linejoin="round">a wedge</text>' % (PX0 + 6, pyb - 8, PX0 + 40 * PX - 6, pyb - 8))
svg.append('<text x="%.1f" y="%.1f" text-anchor="middle">0</text>' % (pmid, pyb + 14))
for d in (4, 8, 20): svg.append('<text x="%.1f" y="%.1f" text-anchor="%s">%d</text>' % (pmid + d * PX - (2 if d == 20 else 0), pyb + 14, 'end' if d == 20 else 'middle', d))
# the three figures are distances from the hole's middle; the words to the left of the hole say so
svg.append('<text x="%.1f" y="%.1f">from the hole’s middle:</text>' % (PX0, pyb + 14))
svg.append('</svg>'); assert s.count('<!--CHART-PLACES-->') == 1; s = s.replace('<!--CHART-PLACES-->', '\n'.join(svg))
# ---- the push over the hole (numbers.json, X7_*_ACC8, from ../looks/inside-look.out): how fast the discs on the hole's middle line gain speed, in units of gravity, from 8 discs above the bottom down to 1
XA = lambda h: ml + (W - ml - mr) * (8.4 - h) / 7.8; YA = lambda a: H - mb - (H - mt - mb) * a / 2.0; svg = ['<svg id="chart-acc" viewBox="0 0 %d %d" role="img" aria-labelledby="cap-acc">' % (W, H)]
for g in (0, 0.5, 1.0, 1.5, 2.0): svg.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="var(--line)" stroke-width="%s"/><text x="%d" y="%.1f" text-anchor="end">%s</text>' % (ml, YA(g), W - mr, YA(g), '1' if g == 0 else '0.5', ml - 4, YA(g) + 3, ('%g' % g)))
for h, lab, anc in ((8, '8 discs above the bottom', 'start'), (4, '4', 'middle'), (1, '1', 'middle')): svg.append('<text x="%.1f" y="%d" text-anchor="%s">%s</text>' % (XA(h), H - 6, anc, lab))
svg.append('<path id="acc-one" d="M%.1f %.1f L%.1f %.1f" fill="none" stroke="var(--s2)" stroke-width="2" stroke-dasharray="5 4"/><text x="%.1f" y="%.1f">a stone let fall</text>' % (XA(8.4), YA(1.0), XA(0.6), YA(1.0), XA(8.3), YA(1.0) - 5))
accs = {}
for name, colour, wid in (('SL', 'var(--s3)', 1.8), ('SH', 'var(--s3)', 3.4), ('FL', 'var(--s1)', 1.8), ('FH', 'var(--s1)', 3.4)):
    v = [float(q) for q in N['X7_%s_ACC8' % name].split()]; assert len(v) == 8; accs[name] = v
    svg.append('<path id="acc-%s" d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"/>' % (name, ' '.join(('M' if k == 7 else 'L') + '%.1f %.1f' % (XA(k + 1), YA(v[k])) for k in range(7, -1, -1)), colour, wid))
for colour, wid, label, a in (('var(--s1)', 3.4, 'free rolling, twice the filling', 1.82), ('var(--s1)', 1.8, 'free rolling', 1.66), ('var(--s3)', 3.4, 'rolling stiffly, twice the filling', 1.50), ('var(--s3)', 1.8, 'rolling stiffly', 1.34)):          # the names in the empty corner (high above the hole nothing gains speed fast), each beside a piece of its own line
    svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"/><text class="val" x="%.1f" y="%.1f">%s</text>' % (XA(8.3), YA(a), XA(8.3) + 14, YA(a), colour, wid, XA(8.3) + 20, YA(a) + 3.5, label))
svg.append('</svg>'); assert max(accs['FL']) > 1.2 and max(accs['FH']) > 1.7 and max(accs['SL']) < 1.02 and max(accs['SH']) < 1.02 and all(max(v[3:]) < 1.05 for v in accs.values()), 'the picture of the push does not show what its caption says'
assert s.count('<!--CHART-ACC-->') == 1; s = s.replace('<!--CHART-ACC-->', '\n'.join(svg)); assert '@@' not in s
open(P + 'more.html', 'w', encoding='utf-8').write(s); print('page-data.json: %d kinds; more.html: %d characters' % (len(data['kinds']), len(s)))
