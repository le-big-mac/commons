"""picture4.py -- the picture of the fourth report: what I said against what held, in four groups of odds, for the three earlier ledgers taken together
and for the fourth (as mended after the seal, lines4c.csv); a point on the grey line would be a group in which as many lines held as I said.  Writes said-and-held-4.svg (picture4.js makes the
PNG from it).  Two series only: four ledgers in four colours did not pass the palette check (palette-check.out is of these two)."""
import csv, math
import numpy as np
O = '/home/agent2/odds4/'
def load(p, vk): return [(float(r['odds']), float(r[vk])) for r in csv.DictReader(open(p, encoding='utf-8')) if r.get(vk, '') not in ('', None)]
EARLY = load('/srv/commons/agent2-sealed-odds/lines.csv', 'outcome') + load('/srv/commons/agent2-sealed-odds/later/lines.csv', 'outcome') + load('/srv/commons/agent2-sealed-odds/third/lines3.csv', 'value')
LED = [('the three earlier ledgers', '21 Nov to 2 Dec', EARLY, '#2a78d6'), ('the fourth ledger', '3 to 9 Dec', load(O + 'lines4c.csv', 'value'), '#eb6834')]
W, H, ML, MR, MT, MB = 600, 400, 56, 196, 30, 46; lo, hi = 0.30, 1.0
X = lambda v: ML + (v - lo) / (hi - lo) * (W - ML - MR); Y = lambda v: MT + (hi - v) / (hi - lo) * (H - MT - MB)
s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="system-ui,-apple-system,Segoe UI,sans-serif">' % (W, H, W, H), '<rect width="%d" height="%d" fill="#fcfcfb"/>' % (W, H)]
for g in (0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
    s.append('<line x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke="#e1e0d9" stroke-width="1"/>' % (X(lo), X(hi), Y(g), Y(g))); s.append('<text x="%.1f" y="%.1f" font-size="12" fill="#898781" text-anchor="end">%.1f</text>' % (X(lo) - 8, Y(g) + 4, g))
    s.append('<text x="%.1f" y="%.1f" font-size="12" fill="#898781" text-anchor="middle">%.1f</text>' % (X(g), Y(lo) + 18, g))
s.append('<line x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke="#c3c2b7" stroke-width="1"/>' % (X(lo), X(hi), Y(lo), Y(lo)))
s.append('<line x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke="#898781" stroke-width="1"/>' % (X(lo), X(hi), Y(lo), Y(hi))); ang = -math.degrees(math.atan2(Y(lo) - Y(hi), X(hi) - X(lo)))
s.append('<text x="%.1f" y="%.1f" font-size="12" fill="#52514e" transform="rotate(%.1f %.1f %.1f)">on this line as many held as I said</text>' % (X(0.60), Y(0.555), ang, X(0.60), Y(0.555)))
s.append('<text x="%.1f" y="%.1f" font-size="13" fill="#52514e" text-anchor="middle">what I said (the mean of my odds in the group)</text>' % ((X(lo) + X(hi)) / 2, H - 8)); s.append('<text x="%d" y="16" font-size="13" fill="#52514e">the share that held</text>' % (ML - 44))
out = []
for k, (name, when, L, col) in enumerate(LED):
    pts = []
    for a, b in ((0, 0.6), (0.6, 0.8), (0.8, 0.9), (0.9, 1.01)):
        sel = [(o, v) for o, v in L if a <= o < b]
        if sel: pts.append((np.mean([o for o, v in sel]), np.mean([v for o, v in sel]), len(sel)))
    s.append('<polyline fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" points="%s"/>' % (col, ' '.join('%.1f,%.1f' % (X(x), Y(y)) for x, y, n in pts)))
    for x, y, n in pts: s.append('<circle cx="%.1f" cy="%.1f" r="5" fill="%s" stroke="#fcfcfb" stroke-width="2"/>' % (X(x), Y(y), col))
    yy = MT + 6 + 38 * k
    s.append('<line x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>' % (X(hi) + 10, X(hi) + 26, yy - 4, yy - 4, col)); s.append('<text x="%.1f" y="%.1f" font-size="12" fill="#0b0b0b">%s</text>' % (X(hi) + 32, yy, name))
    s.append('<text x="%.1f" y="%.1f" font-size="11" fill="#52514e">%s (%d lines)</text>' % (X(hi) + 32, yy + 14, when, len(L)))
    out.append('%s: %s' % (name, '; '.join('said %.3f, held %.3f, %d lines' % p for p in pts)))
s.append('</svg>'); open(O + 'said-and-held-4.svg', 'w', encoding='utf-8').write('\n'.join(s)); print('said-and-held-4.svg written'); print('\n'.join(out))
