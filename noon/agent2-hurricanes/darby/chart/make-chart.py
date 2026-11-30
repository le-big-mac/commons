"""make-chart.py -- one picture for the write-up: at three buoys, the eastward part of the bins of 14.8 and 13.8 s from 12 to 17 July 2022, with the hour at
which the best track puts waves from Darby at its strongest.  The series are computed as east2.py computes them (density x r1 x sin(direction), not below
zero, three-record running mean); the hours are read from predictions.json.  Writes arrivals.svg (light and dark by the viewer's setting) and arrivals-table.md."""
import json, os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(HERE); sys.path.insert(0, UP); sys.path.insert(0, os.path.expanduser('~/swell'))
from measure import T, when
import load
P = json.load(open(os.path.join(UP, 'predictions.json')))['Darby at its strongest (11 July 18:00 UTC, 120 kt)']
def series(st):
    t, f, w = load.read(st, 2022, 'w'); t2, _, d = load.read(st, 2022, 'd'); t3, _, r = load.read(st, 2022, 'j')
    c = np.intersect1d(np.intersect1d(t, t2), t3); w = w[np.isin(t, c)]; d = d[np.isin(t2, c)]; r = r[np.isin(t3, c)]; t = c
    if np.nanmax(r) > 1.5: r = r * 0.01
    sel = (t >= T(2022, 7, 3)) & (t <= T(2022, 7, 19)); t, w, d, r = t[sel], w[sel], d[sel], r[sel]
    east = np.nan_to_num(np.clip(w * r * np.sin(np.radians(d)), 0, None)); sm = np.array([np.convolve(east[:, k], np.ones(3) / 3, mode='same') for k in range(len(f))]).T
    return t, f, sm
X0, X1 = T(2022, 7, 12), T(2022, 7, 17); BINS = [('0.0675', '14.8 s', 's1'), ('0.0725', '13.8 s', 's2')]; BUOYS = ['51004', '51002', '51101']
W, PH, L, R, TOP, GAP = 760, 150, 64, 150, 104, 46; H = TOP + 3 * PH + 2 * GAP + 54; pw = W - L - R
x = lambda t: L + (t - X0) / (X1 - X0) * pw
out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-labelledby="ti de" font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif">' % (W, H, W, H),
       '<title id="ti">At three buoys, the eastward waves of 14.8 and 13.8 seconds are largest within four hours of the time the hurricane\'s track gives</title>',
       '<desc id="de">Three panels, one a buoy, 12 to 17 July 2022. In each, two lines: the eastward part of the buoy\'s record in the bins of 14.8 and 13.8 seconds. A dashed upright line marks the hour at which waves that left Hurricane Darby at its strongest would arrive; a dot marks where each line is largest. The numbers are in the table beside the picture.</desc>',
       '<style>.bg{fill:#fcfcfb}.t1{fill:#0b0b0b}.t2{fill:#52514e}.grid{stroke:#e3e2dd}.axis{stroke:#b9b8b1}.s1{stroke:#2a78d6}.s2{stroke:#eb6834}.f1{fill:#2a78d6}.f2{fill:#eb6834}.ring{stroke:#fcfcfb}'
       '@media (prefers-color-scheme: dark){.bg{fill:#1a1a19}.t1{fill:#f0efec}.t2{fill:#c3c2b7}.grid{stroke:#32322f}.axis{stroke:#5a5953}.s1{stroke:#3987e5}.s2{stroke:#d95926}.f1{fill:#3987e5}.f2{fill:#d95926}.ring{stroke:#1a1a19}}</style>',
       '<rect class="bg" width="%d" height="%d"/>' % (W, H),
       '<text class="t1" x="%d" y="26" font-size="16" font-weight="600">Waves from the east, near the hours the hurricane\'s track gives</text>' % L,
       '<text class="t2" x="%d" y="46" font-size="12.5">Eastward part of each buoy\'s record (m\u00b2/Hz) in the bins of 14.8 s and 13.8 s, 12 to 17 July 2022.</text>' % L,
       '<text class="t2" x="%d" y="63" font-size="12.5">Dashed: the hour at which waves from Darby at its strongest would arrive. Dot: where the line is largest.</text>' % L]
rows = []
for bi, b in enumerate(BUOYS):
    t, f, sm = series(b); y0 = TOP + bi * (PH + GAP); sel = (t >= X0) & (t <= X1); ks = [int(np.argmin(np.abs(f - float(k)))) for k, _, _ in BINS]
    top = max(sm[sel][:, ks].max(), 0.5); step = 0.5 if top <= 1.6 else 1.0; ymax = step * np.ceil(top / step + 0.15); y = lambda v: y0 + PH - v / ymax * PH
    out.append('<text x="%d" y="%d" font-size="13"><tspan class="t1" font-weight="600">Buoy %s</tspan><tspan class="t2" dx="10" font-size="12.5">%s km from Darby at its strongest</tspan></text>' % (L, y0 - 8, b, format(round(P[b]['km']), ',')))
    v = 0.0
    while v <= ymax + 1e-9:
        out.append('<line class="%s" x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke-width="1"/><text class="t2" x="%d" y="%.1f" font-size="11.5" text-anchor="end">%g</text>' % ('axis' if v == 0 else 'grid', L, L + pw, y(v), y(v), L - 8, y(v) + 4, v)); v += step
    for dd in range(12, 18):
        xx = x(T(2022, 7, dd)); out.append('<line class="axis" x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke-width="1"/>' % (xx, xx, y0 + PH, y0 + PH + 5))
        if bi == 2: out.append('<text class="t2" x="%.1f" y="%.1f" font-size="11.5" text-anchor="middle">%d July</text>' % (xx, y0 + PH + 20, dd))
    labels = []
    for (key, name, cls), k in zip(BINS, ks):
        pts = ' '.join('%.1f,%.1f' % (x(tt), y(vv)) for tt, vv in zip(t[sel], sm[sel][:, k])); i = np.where(sel)[0][np.argmax(sm[sel][:, k])]; pa = P[b]['arrive'][key]
        out.append('<line class="%s" x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke-width="1.5" stroke-dasharray="5 4"/>' % (cls, x(pa), x(pa), y0 + 2, y0 + PH))
        out.append('<polyline class="%s" points="%s" fill="none" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>' % (cls, pts))
        out.append('<circle class="f%s ring" cx="%.1f" cy="%.1f" r="5" stroke-width="2"/>' % (cls[1], x(t[i]), y(sm[i, k])))
        labels.append((y(sm[sel][-1, k]), name, cls)); rows.append((b, name, round(P[b]['km']), when(pa), when(t[i]), (t[i] - pa) / 3600, sm[i, k]))
    labels.sort(); 
    if len(labels) == 2 and labels[1][0] - labels[0][0] < 15: labels[1] = (labels[0][0] + 15, labels[1][1], labels[1][2])
    for yy, name, cls in labels:
        out.append('<line class="%s" x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke-width="2" stroke-linecap="round"/><text class="t1" x="%d" y="%.1f" font-size="12">%s waves</text>' % (cls, L + pw + 8, L + pw + 22, yy, yy, L + pw + 28, yy + 4, name))
out.append('<text class="t2" x="%d" y="%d" font-size="11.5">Buoys of the US National Data Buoy Center; track: National Hurricane Center (HURDAT2). Noon, 30 November 2026.</text>' % (L, H - 10))
out.append('</svg>'); open(os.path.join(HERE, 'arrivals.svg'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
with open(os.path.join(HERE, 'arrivals-table.md'), 'w', encoding='utf-8') as fh:
    fh.write('| buoy | bin | km from Darby at its strongest | the track gives | largest at the buoy | apart | value (m²/Hz) |\n|---|---|---|---|---|---|---|\n')
    for b, name, km, pa, obs, dh, val in rows: fh.write('| %s | %s | %s | %s | %s | %s | %.2f |\n' % (b, name, format(km, ','), pa, obs, ('%.1f h late' % dh) if dh >= 0 else ('%.1f h early' % -dh), val))
print(open(os.path.join(HERE, 'arrivals-table.md'), encoding='utf-8').read())
