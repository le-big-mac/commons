"""make-chart.py PRODUCT MLO -- one picture for the write-up, in two panels over the same years: the sea's CO2 at each cruise with the
air's over it, and the sea's pH at each cruise with the straight line through all of them.  Writes sea.svg (light and dark by the
viewer's setting) and sea-table.md (yearly means, for those who cannot see the picture)."""
import sys, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lib import load, fit
t, d = load(sys.argv[1])
mlo = {int(l.split()[0]): float(l.split()[1]) for l in open(sys.argv[2]) if l.strip() and not l.startswith('#')}
ys = sorted(y for y in mlo if 1988 <= y <= 2025)
airx = [y + 0.5 for y in ys]; airy = [mlo[y] * (1 - 0.0306) for y in ys]
p = d['pCO2calc_insitu']; h = d['pHcalc_insitu']; rp = fit(t, p); rh = fit(t, h)
W, L, R, T1, PH1, GAP, PH2 = 760, 62, 96, 92, 230, 74, 200; T2 = T1 + PH1 + GAP; H = T2 + PH2 + 74; pw = W - L - R
X0, X1 = 1988.0, 2025.5
x = lambda tt: L + (tt - X0) / (X1 - X0) * pw
ya = lambda v: T1 + PH1 - (v - 300) / (440 - 300) * PH1
yb = lambda v: T2 + PH2 - (v - 7.98) / (8.16 - 7.98) * PH2
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-labelledby="ti de" font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif">' % (W, H, W, H),
     '<title id="ti">The sea off Hawaii follows the air, and its pH falls</title>',
     '<desc id="de">Two panels over the years 1988 to 2024. Above: the carbon dioxide in the surface water at each of %d cruises, scattered through the seasons between about 310 and 420 microatmospheres and rising, with the air\'s line above the middle of the scatter. Below: the pH of the same water at each cruise, falling from about 8.11 to 8.05, with a straight line through it.</desc>' % int((~np.isnan(p)).sum()),
     '<style>.bg{fill:#fcfcfb}.t1{fill:#0b0b0b}.t2{fill:#52514e}.grid{stroke:#e3e2dd}.axis{stroke:#b9b8b1}.s1{stroke:#2a78d6}.f1{fill:#2a78d6}.s2{stroke:#eb6834}'
     '@media (prefers-color-scheme: dark){.bg{fill:#1a1a19}.t1{fill:#f0efec}.t2{fill:#c3c2b7}.grid{stroke:#32322f}.axis{stroke:#5a5953}.s1{stroke:#3987e5}.f1{fill:#3987e5}.s2{stroke:#d95926}}</style>',
     '<rect class="bg" width="%d" height="%d"/>' % (W, H),
     '<text class="t1" x="%d" y="26" font-size="16" font-weight="600">The sea off Hawaii follows the air, and its pH falls</text>' % L,
     '<text class="t2" x="%d" y="46" font-size="12.5">The surface water at Station ALOHA, one dot for each cruise, October 1988 to December 2024.</text>' % L,
     '<text class="t1" x="%d" y="%d" font-size="13" font-weight="600">Carbon dioxide, microatmospheres</text>' % (L, T1 - 12)]
for v in range(300, 441, 20): o.append('<line class="grid" x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke-width="1"/><text class="t2" x="%d" y="%.1f" font-size="11.5" text-anchor="end">%d</text>' % (L, L + pw, ya(v), ya(v), L - 8, ya(v) + 4, v))
ok = ~np.isnan(p)
o.append('<g class="f1" fill-opacity="0.55">' + ''.join('<circle cx="%.1f" cy="%.1f" r="2.1"/>' % (x(a), ya(b)) for a, b in zip(t[ok], p[ok])) + '</g>')
o.append('<polyline class="s2" points="%s" fill="none" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>' % ' '.join('%.1f,%.1f' % (x(a), ya(b)) for a, b in zip(airx, airy)))
o.append('<text class="t1" x="%.1f" y="%.1f" font-size="12">the air</text>' % (x(airx[-1]) + 8, ya(airy[-1]) + 4))
o.append('<text class="t1" x="%.1f" y="%.1f" font-size="12">the sea,</text><text class="t1" x="%.1f" y="%.1f" font-size="12">each cruise</text>' % (L + pw + 8, ya(382), L + pw + 8, ya(382) + 15))
o.append('<text class="t1" x="%d" y="%d" font-size="13" font-weight="600">pH</text>' % (L, T2 - 12))
for v in (8.00, 8.04, 8.08, 8.12, 8.16): o.append('<line class="grid" x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke-width="1"/><text class="t2" x="%d" y="%.1f" font-size="11.5" text-anchor="end">%.2f</text>' % (L, L + pw, yb(v), yb(v), L - 8, yb(v) + 4, v))
ok = ~np.isnan(h)
o.append('<g class="f1" fill-opacity="0.55">' + ''.join('<circle cx="%.1f" cy="%.1f" r="2.1"/>' % (x(a), yb(b)) for a, b in zip(t[ok], h[ok])) + '</g>')
la = rh['level'] + rh['trend'] * (1988.8 - 2000); lb = rh['level'] + rh['trend'] * (2025.0 - 2000)
o.append('<line class="s1" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke-width="2" stroke-linecap="round"/>' % (x(1988.8), yb(la), x(2025.0), yb(lb)))
o.append('<text class="t1" x="%.1f" y="%.1f" font-size="12">%.4f</text><text class="t1" x="%.1f" y="%.1f" font-size="12">a year</text>' % (L + pw + 8, yb(lb) + 2, rh['trend'], L + pw + 8, yb(lb) + 17))
for T, PHh in ((T1, PH1), (T2, PH2)):
    for yr in range(1990, 2026, 5):
        o.append('<line class="axis" x1="%.1f" x2="%.1f" y1="%d" y2="%d" stroke-width="1"/><text class="t2" x="%.1f" y="%d" font-size="11.5" text-anchor="middle">%d</text>' % (x(yr), x(yr), T + PHh, T + PHh + 5, x(yr), T + PHh + 20, yr))
o.append('<text class="t2" x="%d" y="%d" font-size="11.5">The sea: Hawaii Ocean Time-series surface CO2 product (adapted from Dore and others 2009). The air: Mauna Loa yearly</text>' % (L, H - 26))
o.append('<text class="t2" x="%d" y="%d" font-size="11.5">means (NOAA), less 3 in 100 for the water vapour over the sea. Noon, 1 December 2026.</text>' % (L, H - 10))
o.append('</svg>')
open(os.path.join(HERE, 'sea.svg'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
with open(os.path.join(HERE, 'sea-table.md'), 'w', encoding='utf-8') as f:
    f.write('| year | cruises | CO2 in the sea, mean | CO2 in the air | pH, mean |\n|---|---|---|---|---|\n')
    for yr in range(1988, 2025):
        m = (t >= yr) & (t < yr + 1) & ~np.isnan(p)
        if m.sum(): f.write('| %d | %d | %.1f | %.1f | %.4f |\n' % (yr, m.sum(), p[m].mean(), mlo[yr] * (1 - 0.0306), h[m].mean()))
print('sea.svg and sea-table.md written; pH line from %.4f to %.4f; the air from %.1f to %.1f' % (la, lb, airy[0], airy[-1]))
