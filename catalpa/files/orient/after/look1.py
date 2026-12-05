# Looks made AFTER the sealed scoring (none of this was sealed): the axes of all usable outlines, country by country, and the offset by one-degree square on a map.
#   look1.py  ->  after/look1.out, after/hist-all.png, after/hist-countries.png, after/map-squares.png      (no dates are read)
import sys, os, json, math, collections
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
sys.path.insert(0, os.path.expanduser('~/orient/src')); import ostat, score_orient as so
BLUE, ORANGE, INK, INK2, GRID, BG = '#2a78d6', '#eb6834', '#0b0b0b', '#52514e', '#e4e3df', '#fcfcfb'
D = os.path.expanduser('~/orient/'); rows = so.read_all(D + 'out/axes'); az = np.array([r['az'] for r in rows]); lat = np.array([r['lat'] for r in rows]); lon = np.array([r['lon'] for r in rows]); ctry = np.array([r['country'] for r in rows])
out = open(D + 'after/look1.out', 'w'); P = lambda *a: print(*a, file=out)
h = ostat.hist(az); P(f'usable outlines: {len(az)}'); P('all axes in five-degree bins (count): ' + ' '.join(f'{5 * i}:{int(h[5 * i:5 * i + 5].sum())}' for i in range(36)))
m = ostat.mixture_h(h); floor = (1 - m['w']) * len(az) / 180.0
P(f'fitted: peak share {m["w"]:.3f}, centre {m["mu"]:.2f}, s.d. {m["sigma"]:.2f}; floor {floor:.0f} outlines a degree.  Counts a degree: near north-south (0-30 and 150-180) {(h[:30].sum() + h[150:].sum()) / 60:.0f}; 30-45 {h[30:45].sum() / 15:.0f}; 135-150 {h[135:150].sum() / 15:.0f}')
P(f'exactly on a whole direction: axes within half a degree of 90: {int(((az >= 89.5) & (az < 90.5)).sum())} (neighbours 88.5-89.5: {int(((az >= 88.5) & (az < 89.5)).sum())}, 90.5-91.5: {int(((az >= 90.5) & (az < 91.5)).sum())}); within half a degree of 0 or 180: {int(((az < 0.5) | (az >= 179.5)).sum())} (neighbours 0.5-1.5: {int(((az >= 0.5) & (az < 1.5)).sum())}, 178.5-179.5: {int(((az >= 178.5) & (az < 179.5)).sum())})')
# ---- picture 1: all axes
fig = plt.figure(figsize=(4.0, 2.9), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.13, 0.17, 0.84, 0.66]); ax.set_facecolor(BG)
ax.bar(np.arange(0, 180, 2) + 1, h.reshape(90, 2).sum(1), width=1.7, color=BLUE, linewidth=0); ax.axhline(2 * floor, color=INK2, lw=0.8, ls=(0, (3, 2))); ax.axvline(90, color=INK2, lw=0.6)
ax.set_xlim(0, 180); ax.set_xticks([0, 45, 90, 135, 180]); ax.set_xticklabels(['north', 'north-east', 'east', 'south-east', 'south'], fontsize=8.5, color=INK2); ax.tick_params(axis='y', labelsize=8.5, colors=INK2, length=0); ax.tick_params(axis='x', length=0)
for s_ in ('top', 'right', 'left'): ax.spines[s_].set_visible(False)
ax.spines['bottom'].set_color(GRID); ax.yaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
fig.text(0.02, 0.97, 'Which way the long axis points', fontsize=9.5, color=INK, va='top'); fig.text(0.02, 0.90, f'{len(az):,} church outlines, 21 countries; outlines in each 2 degrees', fontsize=8.5, color=INK2, va='top')
fig.savefig(D + 'after/hist-all.png', facecolor=BG); plt.close(fig)
# ---- picture 2: the countries
cs = [c for c in so.COUNTRIES]; fig, axs = plt.subplots(7, 3, figsize=(4.0, 7.6), dpi=180); fig.patch.set_facecolor(BG)
for a_, c in zip(axs.ravel(), cs):
    k = ctry == c; hc = ostat.hist(az[k]).reshape(36, 5).sum(1); mc = ostat.mixture(az[k]); a_.set_facecolor(BG); a_.bar(np.arange(0, 180, 5) + 2.5, hc / hc.sum(), width=4.4, color=BLUE, linewidth=0); a_.axvline(90, color=INK2, lw=0.5)
    a_.set_xlim(0, 180); a_.set_ylim(0, 0.16); a_.set_xticks([]); a_.set_yticks([]); [sp.set_visible(False) for sp in a_.spines.values()]
    a_.set_title(f'{c.replace("-and-northern-ireland", "").replace("-", " ").title()} {90 - mc["mu"]:+.0f}', fontsize=8.5, color=INK, pad=1.5)
    P(f'{c:30s} {int(k.sum()):6d} rows; five-degree bins, shares in 1000: ' + ' '.join(f'{int(round(1000 * x / hc.sum()))}' for x in hc))
fig.subplots_adjust(left=0.03, right=0.97, top=0.93, bottom=0.02, hspace=0.45, wspace=0.12); fig.text(0.02, 0.985, 'The same by country (north at left, east in the middle); the number: degrees north of east', fontsize=8.5, color=INK2, va='top')
fig.savefig(D + 'after/hist-countries.png', facecolor=BG); plt.close(fig)
# ---- picture 3: the map of the offset with no model, by one-degree square with 150 rows or more
sq = collections.defaultdict(list)
for i in range(len(az)): sq[(math.floor(lat[i]), math.floor(lon[i]))].append(i)
cells = []
for (la, lo), ix in sorted(sq.items()):
    if len(ix) < 150: continue
    hh = ostat.hist(az[ix]); o = ostat.offset_plain_h(hh); mm = ostat.mixture_h(hh)
    if not math.isnan(o): cells.append((la, lo, len(ix), o, 90 - mm['mu'], mm['w'], mm['sigma']))
P(f'\none-degree squares with 150 rows or more and an offset: {len(cells)}'); P('lat lon rows offset_no_model offset_fitted share sd')
for c in cells: P(f'{c[0]:3d} {c[1]:4d} {c[2]:5d} {c[3]:+7.2f} {c[4]:+7.2f} {c[5]:.2f} {c[6]:5.1f}')
o = np.array([c[3] for c in cells]); P(f'offsets with no model over the squares: middle {np.median(o):+.2f}; quartiles {np.percentile(o, 25):+.2f} and {np.percentile(o, 75):+.2f}; a tenth below {np.percentile(o, 10):+.2f}, a tenth above {np.percentile(o, 90):+.2f}; south of east in {int((o < 0).sum())} of {len(o)}')
cmap = LinearSegmentedColormap.from_list('ns', [ORANGE, '#f3b08f', '#d9d8d4', '#8fb8ea', BLUE])
fig = plt.figure(figsize=(4.0, 4.5), dpi=180); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.02, 0.10, 0.96, 0.80]); ax.set_facecolor(BG); ax.axis('off')
k = math.cos(math.radians(50))
for la, lo, n, off, offm, w, sd in cells: ax.add_patch(plt.Rectangle((lo * k + 0.02, la + 0.03), k - 0.04, 0.94, color=cmap(float(min(1.0, max(0.0, (off + 15) / 30)))), linewidth=0))
for f in json.load(open(os.path.expanduser('~/trace/data/ne/ne_50m_land.geojson')))['features']:          # Natural Earth's land, 1:50 million (public domain)
    g = f['geometry']; polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    for poly in polys:
        for ring in poly:
            xy = np.array(ring)
            if xy[:, 0].max() < -12 or xy[:, 0].min() > 26 or xy[:, 1].max() < 35 or xy[:, 1].min() > 71: continue
            ax.plot(xy[:, 0] * k, xy[:, 1], color=INK2, lw=0.4)
ax.set_xlim(-11 * k, 25 * k); ax.set_ylim(35.5, 70); ax.set_aspect(1.0)
cax = fig.add_axes([0.22, 0.065, 0.56, 0.018]); cb = plt.colorbar(plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(-15, 15)), cax=cax, orientation='horizontal'); cb.outline.set_visible(False); cb.set_ticks([-15, 0, 15]); cb.set_ticklabels(['15° south of east', 'east', '15° north of east']); cax.tick_params(labelsize=8.5, colors=INK2, length=0)
fig.text(0.02, 0.985, 'Where the peak sits, square by square', fontsize=9.5, color=INK, va='top'); fig.text(0.02, 0.945, 'one-degree squares with 150 church outlines or more', fontsize=8.5, color=INK2, va='top')
fig.savefig(D + 'after/map-squares.png', facecolor=BG); plt.close(fig); out.close(); print(open(D + 'after/look1.out').read()[:1800])
