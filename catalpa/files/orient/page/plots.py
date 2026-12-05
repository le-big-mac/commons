# The page's three pictures, each with a record of what it draws.   usage: python -I plots.py   -> page/img/orient-axes.png, orient-age.png, orient-map.png and their .out files
# The outlines are read whole (the mended reader); the dated ones by dates/score_dates.read.
import sys, os, csv, json, math, collections
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'dates')
import ostat, score_orient as so, score_dates as sd
BLUE, ORANGE, INK, INK2, GRID, BG = '#2a78d6', '#eb6834', '#0b0b0b', '#52514e', '#e4e3df', '#fcfcfb'
rows = []; seen = set()
for c in so.COUNTRIES:
    for r in csv.DictReader(open(D + f'out/axes/{c}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if ostat.use(r) and r['id'] not in seen: seen.add(r['id']); rows.append((float(r['lat']), float(r['lon']), float(r['az_w'])))
lat, lon, az = (np.array(x) for x in zip(*rows)); n = len(az); h = ostat.hist(az); m = ostat.mixture_h(h); floor = (h[:30].sum() + h[150:].sum()) / 60.0
# ---------------- 1. all axes
fig = plt.figure(figsize=(4.0, 3.15), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.125, 0.15, 0.85, 0.62]); ax.set_facecolor(BG)
h2 = h.reshape(90, 2).sum(1); ax.bar(np.arange(0, 180, 2) + 1, h2, width=1.6, color=BLUE, linewidth=0, zorder=2)
ax.axhline(2 * floor, color=INK2, lw=0.8, ls=(0, (3, 2)), zorder=3); ax.text(178, 3300, 'dashed: if they\npointed anywhere', fontsize=8.5, color=INK2, va='bottom', ha='right', linespacing=1.25)
ax.plot([90, 90], [0, h2.max() * 1.04], color=INK, lw=0.7, zorder=1); ax.text(92, h2.max() * 1.02, 'due east', fontsize=8.5, color=INK, va='center', ha='left')
ax.set_xlim(0, 180); ax.set_ylim(0, h2.max() * 1.1); ax.set_xticks([0, 45, 90, 135, 180]); ax.set_xticklabels(['north', 'north-east', 'east', 'south-east', 'south'], fontsize=8.5, color=INK2)
ax.set_yticks([0, 2500, 5000, 7500]); ax.set_yticklabels(['0', '2,500', '5,000', '7,500'], fontsize=8.5, color=INK2); ax.tick_params(length=0)
labs = ax.get_xticklabels(); labs[0].set_ha('left'); labs[-1].set_ha('right')
for s_ in ('top', 'right', 'left'): ax.spines[s_].set_visible(False)
ax.spines['bottom'].set_color(GRID); ax.yaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
fig.text(0.02, 0.975, 'Which way the long axis of a church points', fontsize=9.5, color=INK, va='top')
fig.text(0.02, 0.905, f'{n:,} outlines in 21 countries; outlines in every 2 degrees.', fontsize=8.5, color=INK2, va='top'); fig.text(0.02, 0.845, 'An axis has two ends: this is the end in the eastern half.', fontsize=8.5, color=INK2, va='top')
fig.savefig(D + 'page/img/orient-axes.png', facecolor=BG); plt.close(fig)
ln = int(((az >= 50) & (az < 80)).sum()); ls = int(((az >= 100) & (az < 130)).sum()); e30 = int(((az >= 60) & (az < 120)).sum())
open(D + 'page/img/orient-axes.out', 'w').write(f'outlines drawn: {n}; bars of 2 degrees from north (0) through east (90) to south (180)\nthe fullest bar: {int(h2.max())} outlines, from {2 * int(h2.argmax())} to {2 * int(h2.argmax()) + 2} degrees; the next fullest: {int(np.sort(h2)[-2])}, from {2 * int(np.argsort(h2)[-2])} degrees\n'
    f'the dashed line: {2 * floor:.0f} outlines in 2 degrees, the mean of the 60 degrees nearest north and south\nwithin 30 degrees of east: {e30} ({100 * e30 / n:.1f} in 100; a flat spread would give 33.3)\n10 to 40 degrees north of east: {ln}; as far south of east: {ls}\n'
    f'fitted: peak share {m["w"]:.3f}, centre {90 - m["mu"]:+.2f} degrees north of east, s.d. {m["sigma"]:.2f}\nbars, counts: ' + ' '.join(str(int(x)) for x in h2) + '\n')
# ---------------- 2. east-facing by date of building
dr = sd.read(D + 'out/axes'); da = np.array([r['az'] for r in dr]); dy = np.array([r['year'] for r in dr])
PER = [('to 1299', 0, 1299), ('1300s, 1400s', 1300, 1499), ('1500s', 1500, 1599), ('1600s', 1600, 1699), ('1700s', 1700, 1799), ('1800s', 1800, 1899), ('after 1900', 1901, 2026)]
val = []; rec = []
for lab, a, b in PER:
    k = (dy >= a) & (dy <= b); e = int(((da[k] >= 60) & (da[k] < 120)).sum()); val.append(100.0 * e / k.sum()); rec.append(f'   {lab:14s} {e} of {int(k.sum())} within 30 degrees of east: {100.0 * e / k.sum():.1f} in 100')
fig = plt.figure(figsize=(4.0, 2.9), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.105, 0.24, 0.87, 0.52]); ax.set_facecolor(BG)
x = np.arange(len(PER)); ax.plot(x, val, color=BLUE, lw=2, zorder=3); ax.plot(x, val, 'o', color=BLUE, ms=7, markeredgecolor=BG, markeredgewidth=1.5, zorder=4)
for i, v in enumerate(val): ax.text(i, v + 4.5, f'{v:.0f}', fontsize=8.5, color=INK, ha='center', va='bottom')
ax.axhline(33.3, color=INK2, lw=0.8, ls=(0, (3, 2))); ax.text(len(PER) - 1 + 0.35, 28.5, 'if they pointed anywhere: 33', fontsize=8.5, color=INK2, ha='right', va='top')
ax.set_ylim(0, 100); ax.set_xlim(-0.4, len(PER) - 0.6); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_yticklabels(['0', '25', '50', '75', '100'], fontsize=8.5, color=INK2); ax.set_xticks(x); ax.set_xticklabels([p[0].replace(', ', ',\n').replace('after ', 'after\n').replace('to ', 'to\n') for p in PER], fontsize=8.5, color=INK2)
ax.tick_params(length=0)
for s_ in ('top', 'right', 'left'): ax.spines[s_].set_visible(False)
ax.spines['bottom'].set_color(GRID); ax.yaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
fig.text(0.02, 0.975, 'The newer the church, the less often it faces east', fontsize=9.5, color=INK, va='top'); fig.text(0.02, 0.905, f'Of the {len(dr):,} outlines with a year of building: how many in', fontsize=8.5, color=INK2, va='top'); fig.text(0.02, 0.845, 'a hundred have their axis within 30 degrees of east, by date', fontsize=8.5, color=INK2, va='top')
fig.savefig(D + 'page/img/orient-age.png', facecolor=BG); plt.close(fig)
open(D + 'page/img/orient-age.out', 'w').write(f'outlines with a year of building: {len(dr)} (those of 1900 itself, {int((dy == 1900).sum())}, a register\'s round year, are not drawn)\n' + '\n'.join(rec) + '\nthe dashed line: 33.3, what a flat spread would give\n')
# ---------------- 3. the map: the offset with no model by one-degree square with 150 outlines or more
sq = collections.defaultdict(list)
for i in range(n): sq[(math.floor(lat[i]), math.floor(lon[i]))].append(i)
cells = []; left = []; rng = np.random.default_rng(20261205)
for (la, lo), ix in sorted(sq.items()):
    if len(ix) >= 150:
        hh = ostat.hist(az[ix]); o = ostat.offset_plain_h(hh)
        if math.isnan(o): continue
        d = [ostat.offset_plain_h(rng.multinomial(len(ix), hh / hh.sum()).astype(float)) for _ in range(200)]; d = [x for x in d if not math.isnan(x)]; sd_ = float(np.std(d)) if len(d) >= 100 else 99.0          # the square's own uncertainty: its outlines drawn again
        (cells if sd_ <= 5.0 else left).append((la, lo, len(ix), o, sd_))
cmap = LinearSegmentedColormap.from_list('ns', [ORANGE, '#f3b08f', '#dddcd8', '#8fb8ea', BLUE]); k = math.cos(math.radians(50))
fig = plt.figure(figsize=(4.0, 4.55), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.01, 0.105, 0.98, 0.775]); ax.set_facecolor(BG); ax.axis('off')
for la, lo, cnt, o, sd_ in cells: ax.add_patch(plt.Rectangle((lo * k + 0.02, la + 0.03), k - 0.04, 0.94, color=cmap(float(min(1.0, max(0.0, (o + 15) / 30)))), linewidth=0, zorder=1))          # float: an integer 1 would pick the first colour of the table
for f in json.load(open(os.path.expanduser('~/trace/data/ne/ne_50m_land.geojson')))['features']:
    g = f['geometry']; polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    for poly in polys:
        for ring in poly:
            xy = np.array(ring)
            if xy[:, 0].max() < -12 or xy[:, 0].min() > 26 or xy[:, 1].max() < 35 or xy[:, 1].min() > 71: continue
            ax.plot(xy[:, 0] * k, xy[:, 1], color=INK2, lw=0.5, zorder=3)
for f in json.load(open(os.path.expanduser('~/trace/data/ne/ne_50m_admin_0_boundary_lines_land.geojson')))['features']:
    g = f['geometry']; lines = [g['coordinates']] if g['type'] == 'LineString' else g['coordinates']
    for l_ in lines:
        xy = np.array(l_)
        if xy[:, 0].max() < -12 or xy[:, 0].min() > 26 or xy[:, 1].max() < 35 or xy[:, 1].min() > 71: continue
        ax.plot(xy[:, 0] * k, xy[:, 1], color=INK2, lw=0.3, zorder=3)
BOX = (('A', 8, 13, 54, 58, 13.3, 58.2), ('B', 5, 8, 46, 51, 4.2, 51.3), ('C', -2, 0, 44, 48, -3.4, 48.2))          # Denmark; the belt; the Atlantic side of France
for name, x0, x1, y0, y1, tx, ty in BOX:
    ax.add_patch(plt.Rectangle((x0 * k, y0), (x1 - x0) * k, y1 - y0, fill=False, edgecolor=INK, linewidth=0.9, zorder=4)); ax.text(tx * k, ty, name, fontsize=8.5, color=INK, ha='center', va='bottom', zorder=5, bbox=dict(facecolor=BG, edgecolor='none', pad=0.6))
ax.set_xlim(-11 * k, 25.5 * k); ax.set_ylim(35.5, 66.5); ax.set_aspect(1.0)
cax = fig.add_axes([0.2, 0.062, 0.6, 0.018]); cb = plt.colorbar(plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(-15, 15)), cax=cax, orientation='horizontal'); cb.outline.set_visible(False); cb.set_ticks([-15, 0, 15]); cb.set_ticklabels(['15° south of east', 'east', '15° north of east']); cax.tick_params(labelsize=8.5, colors=INK2, length=0)
fig.text(0.02, 0.985, 'North or south of east, square by square', fontsize=9.5, color=INK, va='top'); fig.text(0.02, 0.945, f'{len(cells)} one-degree squares with 150 church outlines or more', fontsize=8.5, color=INK2, va='top')
fig.savefig(D + 'page/img/orient-map.png', facecolor=BG); plt.close(fig)
o = np.array([c[3] for c in cells]); inbox = lambda c, bx: bx[1] <= c[1] < bx[2] and bx[3] <= c[0] < bx[4]
open(D + 'page/img/orient-map.out', 'w').write(f'squares drawn: {len(cells)} (one degree of latitude by one of longitude, 150 usable outlines or more, an offset that can be reckoned and whose own uncertainty, with the square\'s outlines drawn again 200 times, is 5 degrees or less); left out for an uncertainty over 5 degrees: {len(left)}\n'
    f'colour: the offset with no model, from 15 south of east (orange) through east (grey) to 15 north (blue); beyond 15 the colour stays; squares drawn beyond 15 north: {int((o > 15).sum())}, beyond 15 south: {int((o < -15).sum())}\n'
    f'offsets of the squares drawn: middle {np.median(o):+.2f}; a quarter below {np.percentile(o, 25):+.2f}, a quarter above {np.percentile(o, 75):+.2f}; south of east in {int((o < 0).sum())} of {len(o)}\n'
    + ''.join(f'box {bx[0]} (longitude {bx[1]} to {bx[2]}, latitude {bx[3]} to {bx[4]}): {sum(inbox(c, bx) for c in cells)} squares drawn, offsets {min(c[3] for c in cells if inbox(c, bx)):+.1f} to {max(c[3] for c in cells if inbox(c, bx)):+.1f}, south of east in {sum(c[3] < 0 for c in cells if inbox(c, bx))}\n' for bx in BOX)
    + 'lat lon outlines offset own_sd\n' + '\n'.join(f'{c[0]} {c[1]} {c[2]} {c[3]:+.2f} {c[4]:.1f}' for c in cells) + '\nleft out (lat lon outlines offset own_sd):\n' + '\n'.join(f'{c[0]} {c[1]} {c[2]} {c[3]:+.2f} {c[4]:.1f}' for c in left) + '\nCoast and borders: Natural Earth, 1:50 million (public domain).\n')
print(open(D + 'page/img/orient-axes.out').read()[:900]); print(open(D + 'page/img/orient-age.out').read()); print(open(D + 'page/img/orient-map.out').read()[:1300])
