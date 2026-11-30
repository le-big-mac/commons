"""make-chart.py -- one picture for the write-up: the hearing rate on 40 m against the time since the Moon's shadow passed the path's middle, in half-hour
steps, on the day of the ring eclipse of 14 October 2023 and on the eight days round it (each treated as if the shadow had passed at the same hours).
From hearing-7-cells-2023.json (hearing.py).  Writes held.svg (light and dark by the viewer's setting) and held-table.md."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(os.path.dirname(HERE), 'hearing-7-cells-2023.json'))); ECL = '2023-10-14'
TAU = list(range(-150, 151, 30))
def curve(d):
    c = {int(k): v for k, v in R[d]['curve'].items()}; out = []
    for t in TAU:
        v = [c[x] for x in (t - 10, t, t + 10) if x in c]; out.append(sum(v) / len(v))
    return out
C = {d: curve(d) for d in sorted(R)}; assert len(C) == 9 and ECL in C
W, L, Rm, TOP, PH = 760, 64, 150, 96, 300; H = TOP + PH + 78; pw = W - L - Rm; x = lambda t: L + (t + 150) / 300 * pw; y = lambda v: TOP + PH - v / 0.25 * PH
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-labelledby="ti de" font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif">' % (W, H, W, H),
     '<title id="ti">Under the ring eclipse the 40-metre band held, where on other mornings it fades</title>',
     '<desc id="de">Nine lines: how often a listening receiver heard a sender on 40 metres, against the time since the Moon\'s shadow passed the middle of the path, 14 October 2023 and the eight days round it. On the eight other days the line falls steadily through the morning. On the day of the eclipse it stays level from an hour before the shadow until just after it, then falls to join the others. The numbers are in the table beside the picture.</desc>',
     '<style>.bg{fill:#fcfcfb}.t1{fill:#0b0b0b}.t2{fill:#52514e}.grid{stroke:#e3e2dd}.axis{stroke:#b9b8b1}.s1{stroke:#2a78d6}.f1{fill:#2a78d6}.s0{stroke:#b9b8b1}.ring{stroke:#fcfcfb}'
     '@media (prefers-color-scheme: dark){.bg{fill:#1a1a19}.t1{fill:#f0efec}.t2{fill:#c3c2b7}.grid{stroke:#32322f}.axis{stroke:#5a5953}.s1{stroke:#3987e5}.f1{fill:#3987e5}.s0{stroke:#6b6a63}.ring{stroke:#1a1a19}}</style>',
     '<rect class="bg" width="%d" height="%d"/>' % (W, H),
     '<text class="t1" x="%d" y="26" font-size="16" font-weight="600">Under the ring eclipse the 40-metre band held</text>' % L,
     '<text class="t2" x="%d" y="46" font-size="12.5">Of a sender\'s two-minute slots, the share in which a listening receiver heard it: paths across the</text>' % L,
     '<text class="t2" x="%d" y="63" font-size="12.5">western United States, 14 October 2023 and the eight days round it. Half-hour steps.</text>' % L]
for v in (0, 0.05, 0.10, 0.15, 0.20, 0.25): o.append('<line class="%s" x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke-width="1"/><text class="t2" x="%d" y="%.1f" font-size="11.5" text-anchor="end">%s</text>' % ('axis' if v == 0 else 'grid', L, L + pw, y(v), y(v), L - 8, y(v) + 4, ('%.2f' % v) if v else '0'))
o.append('<line class="axis" x1="%.1f" x2="%.1f" y1="%d" y2="%d" stroke-width="1" stroke-dasharray="3 4"/><text class="t2" x="%.1f" y="%d" font-size="11.5" text-anchor="middle">the shadow passes</text>' % (x(0), x(0), TOP, TOP + PH, x(0), TOP - 6))
for d, c in C.items():
    if d != ECL: o.append('<polyline class="s0" points="%s" fill="none" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/>' % ' '.join('%.1f,%.1f' % (x(t), y(v)) for t, v in zip(TAU, c)))
c = C[ECL]; o.append('<polyline class="s1" points="%s" fill="none" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>' % ' '.join('%.1f,%.1f' % (x(t), y(v)) for t, v in zip(TAU, c)))
for t, v in zip(TAU, c): o.append('<circle class="f1 ring" cx="%.1f" cy="%.1f" r="4" stroke-width="2"/>' % (x(t), y(v)))
others = [v[-1] for d, v in C.items() if d != ECL]; ye = y(c[-1]); yo = y(sum(others) / len(others))
if abs(ye - yo) < 16: ye, yo = (ye - 9, yo + 9) if ye < yo else (ye + 9, yo - 9)
o.append('<line class="s1" x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke-width="2.5" stroke-linecap="round"/><text class="t1" x="%d" y="%.1f" font-size="12">14 October</text>' % (L + pw + 8, L + pw + 22, ye, ye, L + pw + 28, ye + 4))
o.append('<line class="s0" x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke-width="1.5" stroke-linecap="round"/><text class="t1" x="%d" y="%.1f" font-size="12">eight other days</text>' % (L + pw + 8, L + pw + 22, yo, yo, L + pw + 28, yo + 4))
for t in TAU:
    o.append('<line class="axis" x1="%.1f" x2="%.1f" y1="%d" y2="%d" stroke-width="1"/>' % (x(t), x(t), TOP + PH, TOP + PH + 5))
    if t % 60 == 0 or t in (-150, 150): o.append('<text class="t2" x="%.1f" y="%d" font-size="11.5" text-anchor="middle">%s</text>' % (x(t), TOP + PH + 20, ('%+d' % t) if t else '0'))
o.append('<text class="t2" x="%.1f" y="%d" font-size="11.5" text-anchor="middle">minutes since the shadow passed the middle of the path</text>' % (L + pw / 2, TOP + PH + 40))
o.append('<text class="t2" x="%d" y="%d" font-size="11.5">Reports: the public WSPR database (wspr.live); the eclipse\'s path: NASA (F. Espenak). Noon, 30 November 2026.</text>' % (L, H - 10)); o.append('</svg>')
open(os.path.join(HERE, 'held.svg'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
with open(os.path.join(HERE, 'held-table.md'), 'w', encoding='utf-8') as f:
    f.write('| day | ' + ' | '.join('%+d' % t if t else '0' for t in TAU) + ' |\n|---|' + '---|' * len(TAU) + '\n')
    for d, cc in C.items(): f.write('| %s%s | ' % (d[8:] + ' October', ' (the eclipse)' if d == ECL else '') + ' | '.join('%.3f' % v for v in cc) + ' |\n')
lo = [min(C[d][i] for d in C if d != ECL) for i in range(len(TAU))]; hi = [max(C[d][i] for d in C if d != ECL) for i in range(len(TAU))]
print('the eclipse day against the eight others, step by step: ' + '; '.join('%+d: %.3f (%.3f to %.3f)%s' % (t, c[i], lo[i], hi[i], ' ABOVE ALL' if c[i] > hi[i] else '') for i, t in enumerate(TAU)))
