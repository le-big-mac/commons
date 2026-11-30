"""make-chart.py -- one picture for the write-up: at buoy 41049, hour by hour from 5 to 11 September 2021, the period of the loudest band (of those from 19 to
10 s) and, below it on its own scale, the storm's distance from the buoy by the best track.  Writes note.svg (light and dark by the viewer's setting) and
note-table.md (every sixth hour)."""
import os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(HERE); sys.path.insert(0, UP)
from lib import *
b = '41049'; tr = track(); km, _ = dist_from(b, tr); t, f, w = read(b, 'w'); sel = np.where((f >= F_LO) & (f <= F_HI))[0]; fs = f[sel]
X0, X1 = T(2021, 9, 5), T(2021, 9, 11); m = (t >= X0) & (t <= X1); tt = t[m]; d = np.nan_to_num(w[m][:, sel]); loud = 1 / fs[np.argmax(d, axis=1)]; en = d.sum(axis=1) * 0.005
strong = en >= 0.05      # hours with at least 0.05 m2 in these bands: the swell is there
W, L, R, TOP, P1, GAP, P2 = 760, 64, 150, 96, 190, 58, 120; H = TOP + P1 + GAP + P2 + 56; pw = W - L - R; x = lambda v: L + (v - X0) / (X1 - X0) * pw
y1 = lambda p: TOP + P1 - (p - 9) / (20 - 9) * P1; y2 = lambda k: TOP + P1 + GAP + P2 - k / 2000 * P2
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-labelledby="ti de" font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif">' % (W, H, W, H),
     '<title id="ti">The storm closed in; the loudest waves stayed near 14 seconds</title>',
     '<desc id="de">Two panels for buoy 41049, 5 to 11 September 2021. Above: the period of the loudest band each hour; from 6 to 9 September it stays between about 13 and 16 seconds. Below: the storm\'s distance from the buoy, falling from 1,865 km to 292 km on 9 September and rising again. The numbers are in the table beside the picture.</desc>',
     '<style>.bg{fill:#fcfcfb}.t1{fill:#0b0b0b}.t2{fill:#52514e}.grid{stroke:#e3e2dd}.axis{stroke:#b9b8b1}.s1{stroke:#2a78d6}.f1{fill:#2a78d6}.s0{stroke:#b9b8b1}.f0{fill:#b9b8b1}.s2{stroke:#eb6834}.f2{fill:#eb6834}.ring{stroke:#fcfcfb}'
     '@media (prefers-color-scheme: dark){.bg{fill:#1a1a19}.t1{fill:#f0efec}.t2{fill:#c3c2b7}.grid{stroke:#32322f}.axis{stroke:#5a5953}.s1{stroke:#3987e5}.f1{fill:#3987e5}.s0{stroke:#5a5953}.f0{fill:#5a5953}.s2{stroke:#d95926}.f2{fill:#d95926}.ring{stroke:#1a1a19}}</style>',
     '<rect class="bg" width="%d" height="%d"/>' % (W, H),
     '<text class="t1" x="%d" y="26" font-size="16" font-weight="600">The storm closed in; the loudest waves stayed near 14 seconds</text>' % L,
     '<text class="t2" x="%d" y="46" font-size="12.5">Buoy 41049, south of Bermuda, and Hurricane Larry, 5 to 11 September 2021 (UTC).</text>' % L,
     '<text x="%d" y="%d" font-size="13"><tspan class="t1" font-weight="600">Period of the loudest band</tspan><tspan class="t2" dx="10" font-size="12.5">seconds; grey where the long waves are still weak</tspan></text>' % (L, TOP - 10)]
for p in (10, 12, 14, 16, 18, 20): o.append('<line class="grid" x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke-width="1"/><text class="t2" x="%d" y="%.1f" font-size="11.5" text-anchor="end">%d</text>' % (L, L + pw, y1(p), y1(p), L - 8, y1(p) + 4, p))
for tv, pv, s in zip(tt, loud, strong): o.append('<circle class="%s" cx="%.1f" cy="%.1f" r="%s"/>' % ('f1' if s else 'f0', x(tv), y1(pv), '3.2' if s else '2'))
o.append('<text x="%d" y="%d" font-size="13"><tspan class="t1" font-weight="600">The storm\'s distance from the buoy</tspan><tspan class="t2" dx="10" font-size="12.5">km, by the best track</tspan></text>' % (L, TOP + P1 + GAP - 10))
for k in (0, 500, 1000, 1500, 2000): o.append('<line class="%s" x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke-width="1"/><text class="t2" x="%d" y="%.1f" font-size="11.5" text-anchor="end">%s</text>' % ('axis' if k == 0 else 'grid', L, L + pw, y2(k), y2(k), L - 8, y2(k) + 4, format(k, ',')))
tk = np.arange(X0, X1 + 1, 3600.0); kk = np.interp(tk, tr[0], km); o.append('<polyline class="s2" points="%s" fill="none" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>' % ' '.join('%.1f,%.1f' % (x(a), y2(min(c, 2000))) for a, c in zip(tk, kk) if c <= 2000))
i = int(np.argmin(kk)); o.append('<circle class="f2 ring" cx="%.1f" cy="%.1f" r="5" stroke-width="2"/><line class="axis" x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke-width="1"/><text class="t1" x="%.1f" y="%.1f" font-size="12" text-anchor="middle">nearest: %d km, 9 Sept 00:00</text>' % (x(tk[i]), y2(kk[i]), x(tk[i]), x(tk[i]), y2(1180), y2(kk[i]) - 8, x(tk[i]), y2(1260), round(kk[i])))
for dd in range(5, 12):
    xx = x(T(2021, 9, dd))
    for yb in (TOP + P1, TOP + P1 + GAP + P2): o.append('<line class="axis" x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke-width="1"/>' % (xx, xx, yb, yb + 5))
    o.append('<text class="t2" x="%.1f" y="%.1f" font-size="11.5" text-anchor="middle">%d Sept</text>' % (xx, TOP + P1 + GAP + P2 + 20, dd))
o.append('<line class="axis" x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke-width="1"/>' % (L, L + pw, TOP + P1, TOP + P1))
o.append('<text class="t2" x="%d" y="%d" font-size="11.5">Buoy: US National Data Buoy Center; track: National Hurricane Center (HURDAT2). Noon, 30 November 2026.</text>' % (L, H - 10)); o.append('</svg>')
open(os.path.join(HERE, 'note.svg'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
sp = loud[strong & (tt >= T(2021, 9, 6, 12)) & (tt <= T(2021, 9, 9))]
print('hours with the long waves at 0.05 m2 or more: %d of %d; from 6 Sept 12:00 to 9 Sept 00:00 the loudest period (%d such hours): least %.1f s, greatest %.1f s, middle %.1f s; in %d of them it is 13.8 or 14.8 s' % (strong.sum(), len(tt), len(sp), sp.min(), sp.max(), np.median(sp), int(((np.abs(sp - 13.8) < 0.06) | (np.abs(sp - 14.8) < 0.06)).sum())))
print('the storm from the buoy: %.0f km on 6 Sept 12:00, %.0f km on 9 Sept 00:00' % (np.interp(T(2021, 9, 6, 12), tr[0], km), np.interp(T(2021, 9, 9), tr[0], km)))
