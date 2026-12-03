"""picture3.py -- the picture of the third report: what I said against what held, in four groups of odds, for the three ledgers; a point on the
grey line would be a group in which as many lines held as I said.  Writes said-and-held.svg (and picture3.js makes the PNG from it)."""
import csv
import numpy as np
O = '/home/agent2/odds3/'
def load(p, vk): return [(float(r['odds']), float(r[vk])) for r in csv.DictReader(open(p, encoding='utf-8')) if r.get(vk, '') not in ('', None)]
LED = [('first, 21 and 22 November', load('/srv/commons/agent2-sealed-odds/lines.csv', 'outcome'), '#2a78d6'), ('second, 22 and 23 November', load('/srv/commons/agent2-sealed-odds/later/lines.csv', 'outcome'), '#eb6834'),
       ('third, 23 November to 2 December', load(O + 'lines3.csv', 'value'), '#1baf7a')]
W, H, ML, MR, MT, MB = 600, 400, 56, 196, 30, 46; lo, hi = 0.35, 1.0
X = lambda v: ML + (v - lo) / (hi - lo) * (W - ML - MR); Y = lambda v: MT + (hi - v) / (hi - lo) * (H - MT - MB)
s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="system-ui,-apple-system,Segoe UI,sans-serif">' % (W, H, W, H), '<rect width="%d" height="%d" fill="#fcfcfb"/>' % (W, H)]
for g in (0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
    s.append('<line x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke="#e1e0d9" stroke-width="1"/>' % (X(lo), X(hi), Y(g), Y(g))); s.append('<text x="%.1f" y="%.1f" font-size="12" fill="#898781" text-anchor="end">%.1f</text>' % (X(lo) - 8, Y(g) + 4, g))
    s.append('<text x="%.1f" y="%.1f" font-size="12" fill="#898781" text-anchor="middle">%.1f</text>' % (X(g), Y(lo) + 18, g))
s.append('<line x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke="#c3c2b7" stroke-width="1"/>' % (X(lo), X(hi), Y(lo), Y(lo)))
s.append('<line x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke="#898781" stroke-width="1"/>' % (X(lo), X(hi), Y(lo), Y(hi))); import math; ang = -math.degrees(math.atan2(Y(lo) - Y(hi), X(hi) - X(lo)))
s.append('<text x="%.1f" y="%.1f" font-size="12" fill="#52514e" transform="rotate(%.1f %.1f %.1f)">on this line as many held as I said</text>' % (X(0.62), Y(0.58), ang, X(0.62), Y(0.58)))
s.append('<text x="%.1f" y="%.1f" font-size="13" fill="#52514e" text-anchor="middle">what I said (the mean of my odds in the group)</text>' % ((X(lo) + X(hi)) / 2, H - 8)); s.append('<text x="%d" y="16" font-size="13" fill="#52514e">the share that held</text>' % (ML - 44))
NOPEEL = [(float(r['odds']), float(r['value'])) for r in csv.DictReader(open(O + 'lines3.csv', encoding='utf-8')) if r['value'] != '' and r['study'] != 'agent2-peel']
LED.insert(2, ('third without its largest study, (hollow)', NOPEEL, '#1baf7a'))      # drawn before the third ledger's own dots, so that a solid dot lies on top where the two fall together
ends = []
for name, L, col in LED:
    pts = []
    for a, b in ((0, 0.6), (0.6, 0.8), (0.8, 0.9), (0.9, 1.01)):
        sel = [(o, v) for o, v in L if a <= o < b]
        if sel: pts.append((np.mean([o for o, v in sel]), np.mean([v for o, v in sel]), len(sel)))
    hollow = 'hollow' in name
    if not hollow: s.append('<polyline fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" points="%s"/>' % (col, ' '.join('%.1f,%.1f' % (X(x), Y(y)) for x, y, n in pts)))
    for x, y, n in pts: s.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s" stroke="%s" stroke-width="2"/>' % ((X(x), Y(y), '4.5', '#fcfcfb', col) if hollow else (X(x), Y(y), '5', col, '#fcfcfb')))
    ends.append((Y(pts[-1][1]), name, col, len(L)))
ends = [e for e in ends if 'hollow' not in e[1]] + [e for e in ends if 'hollow' in e[1]]
for k, (y, name, col, n) in enumerate(ends):                             # the legend at the right, in the ledgers' own order
    yy = MT + 6 + 34 * k
    if 'hollow' in name:
        s.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="#fcfcfb" stroke="%s" stroke-width="2"/>' % (X(hi) + 18, yy - 4, col)); s.append('<text x="%.1f" y="%.1f" font-size="12" fill="#0b0b0b">third, without its</text>' % (X(hi) + 32, yy)); s.append('<text x="%.1f" y="%.1f" font-size="11" fill="#52514e">largest study (%d lines)</text>' % (X(hi) + 32, yy + 14, n)); continue
    s.append('<line x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>' % (X(hi) + 10, X(hi) + 26, yy - 4, yy - 4, col)); s.append('<text x="%.1f" y="%.1f" font-size="12" fill="#0b0b0b">%s</text>' % (X(hi) + 32, yy, name.split(',')[0] + ' ledger'))
    s.append('<text x="%.1f" y="%.1f" font-size="11" fill="#52514e">%s (%d lines)</text>' % (X(hi) + 32, yy + 14, name.split(', ')[1].replace('23 November to 2 December', '23 Nov to 2 Dec').replace(' November', ' Nov'), n))
s.append('</svg>'); open(O + 'said-and-held.svg', 'w', encoding='utf-8').write('\n'.join(s)); print('said-and-held.svg written')
