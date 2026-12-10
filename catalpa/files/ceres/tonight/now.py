#!/usr/bin/env python3
# Where Ceres is in the winter of 2026 to 2027: a finder chart for the end of the page, and the figures its paragraph and its folded table use.
#   now.py      reads ../ceres-2026-12-10.txt and ../ceres-winter-2026-27.txt (JPL Horizons, from the Earth's centre), ../cat/hip-box.tsv (the Hipparcos
#               stars brighter than 8.3 in a box about the path, from VizieR) and ../cat/bsc5.gz (the Bright Star Catalogue, for the stars' names);
#               writes ~/ceres/page/img/ceres-now.png, ceres-now.out and ../stars-now.tsv (the stars drawn).
# The two catalogue files are downloaded data and are only read, as text. They are not published with this program; stars-now.tsv has what was drawn.
# Mine, and rough: the Sun and the Moon by short series (~/night/src/sky.py for the Moon), sunset and rising with 34 minutes of arc for the air's
# bending and the Sun's upper edge, on a flat horizon.
import os, sys, gzip, math, datetime as dt
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.expanduser('~/night/src')); import sky
T = os.path.expanduser('~/ceres/tonight/'); PG = os.path.expanduser('~/ceres/page/img/')
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
plt.rcParams.update({'font.size': 9.5, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
def body(fn): t = open(T + fn, encoding='utf-8', errors='replace').read(); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
def sex(s, hours=False): w = s.replace('+', '').replace('-', '').split(); v = float(w[0]) + float(w[1]) / 60 + float(w[2]) / 3600; return (v * 15 if hours else v) * (-1 if s.strip().startswith('-') else 1)
def sep(a1, d1, a2, d2):
    a1, d1, a2, d2 = map(math.radians, (a1, d1, a2, d2)); return math.degrees(math.acos(min(1.0, math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(a1 - a2))))
W = [(dt.datetime.strptime(r[0], '%Y-%b-%d %H:%M'), float(r[3]), float(r[4]), float(r[5]), float(r[9])) for r in body('ceres-winter-2026-27.txt')]          # daily at 0 h UT: RA, Dec (deg, ICRF), magnitude, angle from the Sun
WD = {z[0]: z for z in W}; N = body('ceres-2026-12-10.txt')[0]; ra10, de10, mag10, el10 = sex(N[3], True), sex(N[4]), float(N[5]), float(N[9])          # 10 December 2026, 18 h UT
H = []
for l in open(T + 'cat/hip-box.tsv', encoding='utf-8', errors='replace'):
    w = l.rstrip('\n').split('\t')
    if len(w) >= 4 and w[0].strip().isdigit() and w[3].strip(): H.append((int(w[0]), float(w[1]), float(w[2]), float(w[3])))
NAMES = {'Alp Gem': 'Castor', 'Bet Gem': 'Pollux', 'Tau Gem': 'τ', 'Iot Gem': 'ι', 'Ups Gem': 'υ', 'The Gem': 'θ', 'Eps Gem': 'ε'}; LONG = {'Tau Gem': 'tau', 'Iot Gem': 'iota', 'Ups Gem': 'upsilon', 'The Gem': 'theta', 'Eps Gem': 'epsilon'}; B = {}
for l in gzip.open(T + 'cat/bsc5.gz', 'rt', encoding='latin-1'):
    for k in NAMES:
        if ' '.join(l[4:14].split()).endswith(k):
            try: a, d = (float(l[75:77]) + float(l[77:79]) / 60 + float(l[79:83]) / 3600) * 15, (float(l[84:86]) + float(l[86:88]) / 60 + float(l[88:90]) / 3600) * (-1 if l[83] == '-' else 1)
            except ValueError: continue
            h = min(H, key=lambda s: sep(a, d, s[1], s[2]))
            if sep(a, d, h[1], h[2]) < 0.01 and (k not in B or h[3] < B[k][2]): B[k] = (h[1], h[2], h[3])          # the place and brightness are Hipparcos's; the name is the Bright Star Catalogue's
assert set(B) == set(NAMES), sorted(set(NAMES) - set(B))
A0, D0 = 109.0, 29.0
def xy(a, d):
    a, d, a0, d0 = map(math.radians, (a, d, A0, D0)); c = math.sin(d0) * math.sin(d) + math.cos(d0) * math.cos(d) * math.cos(a - a0)
    return -math.degrees(math.cos(d) * math.sin(a - a0) / c), math.degrees((math.cos(d0) * math.sin(d) - math.sin(d0) * math.cos(d) * math.cos(a - a0)) / c)          # x grows to the WEST (right)
out = []; p = lambda s: (out.append(s), print(s))
p(f'10 December 2026, 18 h UT, from the Earth\'s centre (JPL Horizons, solution JPL#48): RA {ra10:.4f} deg ({ra10 / 15:.3f} h), Dec {de10:+.4f}; magnitude {mag10:.2f}; {el10:.1f} deg from the Sun')
for k in ('Bet Gem', 'Alp Gem', 'Ups Gem'):
    a, d, v = B[k]; s = sep(ra10, de10, a, d); p(f'   from {NAMES[k] if len(NAMES[k]) > 1 else LONG[k] + " Geminorum"} (RA {a:.3f}, Dec {d:+.3f}, magnitude {v:.2f} in Hipparcos): {s:.2f} deg; Ceres lies {"west" if ra10 < a else "east"} and {"south" if de10 < d else "north"} of it ({abs(de10 - d):.2f} deg in declination)')
p(f'   Castor from Pollux: {sep(*B["Alp Gem"][:2], *B["Bet Gem"][:2]):.2f} deg')
best = max(W, key=lambda z: z[4]); br = min(W, key=lambda z: z[3]); p(f'farthest from the Sun in the sky: {best[4]:.1f} deg on {best[0]:%-d %B %Y} (0 h UT); brightest: magnitude {br[3]:.2f} on {br[0]:%-d %B %Y}')
for k in ('Bet Gem', 'Alp Gem', 'Tau Gem'):
    a, d, v = B[k]; z = min(W, key=lambda q: sep(q[1], q[2], a, d)); p(f'nearest to {NAMES[k] if len(NAMES[k]) > 1 else LONG[k] + " Geminorum"} ({v:.2f}): {sep(z[1], z[2], a, d):.2f} deg on {z[0]:%-d %B %Y} (daily places at 0 h UT)')
p(f'1 January 2027, 0 h UT: magnitude {WD[dt.datetime(2027, 1, 1)][3]:.2f}; years since 1 January 1801: {2027 - 1801}')
a, b = WD[dt.datetime(2026, 12, 10)], WD[dt.datetime(2026, 12, 11)]; p(f'its motion from 10 to 11 December: {sep(a[1], a[2], b[1], b[2]):.2f} deg in a day; from 7 to 8 January: {sep(*WD[dt.datetime(2027, 1, 7)][1:3], *WD[dt.datetime(2027, 1, 8)][1:3]):.2f}; the Moon is half a degree across')
p(f'seen from the Earth\'s surface and not its centre, the place differs by at most {8.794 / float(body("ceres-2026-12-10.txt")[0][7]):.0f} seconds of arc on 10 December')
# sunset, rising, the hour when it is highest, and the Moon, evening by evening
def sun(jd):
    n = jd - 2451545.0; L = (280.460 + 0.9856474 * n) % 360; g = math.radians((357.528 + 0.9856003 * n) % 360); lam = math.radians(L + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g)); eps = math.radians(23.439 - 4e-7 * n)
    return math.degrees(math.atan2(math.cos(eps) * math.sin(lam), math.cos(lam))) % 360, math.degrees(math.asin(math.sin(eps) * math.sin(lam)))
def half(lat, dec, h0):          # the hour angle (deg) at which a body of declination dec stands h0 deg above a flat horizon
    c = (math.sin(math.radians(h0)) - math.sin(math.radians(lat)) * math.sin(math.radians(dec))) / (math.cos(math.radians(lat)) * math.cos(math.radians(dec))); return math.degrees(math.acos(max(-1.0, min(1.0, c))))
def evening(day, lat, ra=None, de=None):
    z = WD[day]; ra = z[1] if ra is None else ra; de = z[2] if de is None else de; sa, sd = sun(sky.jd(day) + 0.75); hs = half(lat, sd, -0.833); hc = half(lat, de, -0.567); h10 = half(lat, de, 10.0)
    rise = (((ra - hc) - (sa + hs) + 180) % 360 - 180) / 15.0; ten = (((ra - h10) - (sa + hs) + 180) % 360 - 180) / 15.0; top = ((ra - sa) / 15.0 + 12.0) % 24; return rise, ten, top, 90 - lat + de
for lat in (38.1, 45.0, 52.0, 56.0): r, t10, top, alt = evening(dt.datetime(2026, 12, 10), lat, ra10, de10); p(f'at latitude {lat:.1f} north on 10 December: Ceres rises {r:.1f} hours after sunset and is 10 deg up {t10:.1f} hours after sunset; it is highest, {alt:.0f} deg up and due south, at {int(top):02d}:{int(top % 1 * 60):02d} by the Sun\'s time')
p('evening by evening (0 h UT places; the hours for the evening of that date): from Pollux; magnitude; hours from sunset to its rising at 38.1 and 52 north (minus: already up at sunset); highest at; the Moon\'s lit share and its distance from Ceres')
TAB = []
for d in (dt.datetime(2026, 12, 10), dt.datetime(2026, 12, 17), dt.datetime(2026, 12, 24), dt.datetime(2027, 1, 1), dt.datetime(2027, 1, 8), dt.datetime(2027, 1, 13), dt.datetime(2027, 1, 22), dt.datetime(2027, 2, 1), dt.datetime(2027, 2, 10), dt.datetime(2027, 2, 20)):
    z = WD[d]; r1, _, top, _ = evening(d, 38.1); r2 = evening(d, 52.0)[0]; j = sky.jd(d + dt.timedelta(hours=18)); lam, beta = sky.moon_ecl(j)[:2]; ma, md = sky._eq(lam, beta, j); lit = sky.moon_lit(d + dt.timedelta(hours=18)); ms = sep(ma, md, z[1], z[2])
    TAB.append((d, sep(z[1], z[2], *B['Bet Gem'][:2]), z[3], r1, r2, top, lit, ms)); p(f'   {d:%-d %B %Y}: {TAB[-1][1]:.1f} deg; {z[3]:.1f}; {r1:+.1f} and {r2:+.1f}; {int(top):02d}:{int(top % 1 * 60):02d}; Moon {lit:.2f} lit, {ms:.0f} deg away')
ph = [(d, sky.moon_lit(d)) for d in [dt.datetime(2026, 12, 1) + dt.timedelta(days=i) for i in range(82)]]
p('the Moon by my short series: new about ' + ', '.join(f'{ph[i][0]:%-d %B}' for i in range(1, len(ph) - 1) if ph[i][1] < ph[i - 1][1] and ph[i][1] <= ph[i + 1][1]) + '; full about ' + ', '.join(f'{ph[i][0]:%-d %B}' for i in range(1, len(ph) - 1) if ph[i][1] > ph[i - 1][1] and ph[i][1] >= ph[i + 1][1]))
# the chart
LIM = 8.0; XL, XR, YB, YT = -8.9, 8.2, -4.9, 5.3; S = [(h, a, d, v) + xy(a, d) for h, a, d, v in H if v <= LIM]; S = [s for s in S if XL <= s[4] <= XR and YB <= s[5] <= YT]
fig = plt.figure(figsize=(4.0, 3.42), dpi=180); fig.patch.set_facecolor(BG); wd = 0.93; ht = wd * 4.0 * (YT - YB) / (XR - XL) / 3.42; ax = fig.add_axes([0.055, 0.215, wd, ht]); ax.set_facecolor(BG)
size = lambda v: 0.9 + 46.0 * 10 ** (-0.26 * (v - 1.0))          # the dot's area, by brightness
ax.scatter([s[4] for s in S], [s[5] for s in S], s=[size(s[3]) for s in S], color=INK2, linewidths=0, zorder=3)
use = [z for z in W if dt.datetime(2026, 11, 25) <= z[0] <= dt.datetime(2027, 2, 20)]; P = [xy(z[1], z[2]) for z in use]; ax.plot([q[0] for q in P], [q[1] for q in P], color=INK, lw=1.5, solid_capstyle='round', zorder=4)
def tick(d, lab, off, ha, va):
    x0, y0 = xy(*WD[d - dt.timedelta(days=1)][1:3]); x1, y1 = xy(*WD[d + dt.timedelta(days=1)][1:3]); x, y = xy(*WD[d][1:3]); n = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / n, (x1 - x0) / n
    ax.plot([x - 0.21 * nx, x + 0.21 * nx], [y - 0.21 * ny, y + 0.21 * ny], color=INK, lw=1.5, solid_capstyle='butt', zorder=5)
    if lab: ax.annotate(lab, (x, y), xytext=off, textcoords='offset points', fontsize=7.5, color=INK2, ha=ha, va=va)
for d, lab, off, ha, va in ((dt.datetime(2026, 12, 1), '1 Dec', (-4, -7), 'right', 'top'), (dt.datetime(2026, 12, 21), '21 Dec', (-4, 6), 'center', 'bottom'), (dt.datetime(2027, 1, 1), '1 Jan', (3, -6), 'center', 'top'), (dt.datetime(2027, 1, 11), '', (0, 0), 'center', 'bottom'),
                            (dt.datetime(2027, 1, 21), '21 Jan', (-2, 6), 'center', 'bottom'), (dt.datetime(2027, 2, 1), '', (0, 0), 'center', 'bottom'), (dt.datetime(2027, 2, 11), '11 Feb', (2, -6), 'center', 'top')): tick(d, lab, off, ha, va)
x10, y10 = xy(ra10, de10); ax.plot([x10], [y10], 'o', ms=8.5, mfc=BG, mec=INK, mew=1.5, zorder=6); ax.annotate('Ceres,\n10 December', (x10, y10), xytext=(3, -19), textcoords='offset points', fontsize=8.5, color=INK, ha='left', va='top', linespacing=1.05)
for k, (dx, dy, ha, va) in {'Bet Gem': (-8, -4, 'right', 'center'), 'Alp Gem': (-8, 4, 'right', 'center'), 'Tau Gem': (-2, -6, 'center', 'top'), 'Iot Gem': (7, -1, 'left', 'center'), 'Ups Gem': (6, 0, 'left', 'center'), 'The Gem': (-7, 0, 'right', 'center'), 'Eps Gem': (-7, 1, 'right', 'center')}.items():
    a, d, v = B[k]; x, y = xy(a, d); ax.annotate(NAMES[k], (x, y), xytext=(dx, dy), textcoords='offset points', fontsize=8.5 if len(NAMES[k]) > 1 else 10, color=INK, ha=ha, va=va)
ax.set_xlim(XL, XR); ax.set_ylim(YB, YT); ax.set_xticks([]); ax.set_yticks([])
for sp in ax.spines.values(): sp.set_color(GRID)
fig.text(0.055, 0.925, 'Ceres among the Twins, winter 2026 to 2027', fontsize=10, color=INK, ha='left', va='center')
fig.text(0.055 + wd / 2, 0.19, 'east  ←      → west', fontsize=8.5, color=INK2, ha='center', va='center'); fig.text(0.028, 0.215 + ht / 2, 'south ← → north', fontsize=8.5, color=INK2, ha='center', va='center', rotation=90)
kx = fig.add_axes([0.055, 0.02, wd, 0.135]); kx.set_xlim(XL, XR); kx.set_ylim(-1.2, 1.2); kx.axis('off')          # the key, to the chart's own scale
kx.plot([XL + 0.6, XL + 5.6], [0.25, 0.25], color=INK2, lw=1.2); [kx.plot([q, q], [0.05, 0.45], color=INK2, lw=1.2) for q in (XL + 0.6, XL + 5.6)]; kx.text(XL + 3.1, -0.15, 'five degrees: about what\nbinoculars show at once', fontsize=7.5, color=INK2, ha='center', va='top', linespacing=1.1)
for i, m in enumerate((2, 4, 6, 8)): kx.scatter([2.4 + 1.25 * i], [0.25], s=[size(m)], color=INK2, linewidths=0); kx.text(2.4 + 1.25 * i, -0.15, str(m), fontsize=7.5, color=INK2, ha='center', va='top')
kx.text(4.275, -0.72, 'magnitude (Ceres: 7.4 to 6.8)', fontsize=7.5, color=INK2, ha='center', va='top')
fig.savefig(PG + 'ceres-now.png', facecolor=BG)
p(f'the chart: {len(S)} Hipparcos stars of magnitude {LIM} or brighter in a field {XR - XL:.1f} by {YT - YB:.1f} deg about RA {A0}, Dec +{D0} (tangent plane; north up, east left); the path from {use[0][0]:%-d %B %Y} to {use[-1][0]:%-d %B %Y}, with a tick on the 1st, 11th and 21st of each month but 11 December; faintest star drawn {max(s[3] for s in S):.2f}; Ceres on the path is between magnitude {min(z[3] for z in use):.2f} and {max(z[3] for z in use):.2f}')
open(PG + 'ceres-now.out', 'w').write('\n'.join(out) + '\n')
with open(T + 'stars-now.tsv', 'w') as f:
    f.write('HIP\tRA_ICRS_deg\tDec_ICRS_deg\tV\n')
    for s in sorted(S, key=lambda s: s[3]): f.write(f'{s[0]}\t{s[1]:.5f}\t{s[2]:.5f}\t{s[3]:.2f}\n')
