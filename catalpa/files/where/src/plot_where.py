# Two pictures for the page, from the sealed audit's own tables, and the numbers the page's prose uses (plot_where.out).
#   plot_where.py OUTDIR
# 1. where-offsets.png: how far east or west of its header's place each meter stands, counted in steps of distance.
#    One count per unit that has a longitude and a header position: the mean of its months' east-west offsets,
#    without its sign. Units not where their files say (the audit's own flag) are drawn in the second colour and
#    named, at their offsets to the nearest 10 km.
# 2. where-scatter.png: for the placed units, the found place less the header's place, east and north, with no
#    names. The public table gives each placed unit's offset east and north to 10 km, so a dot that stands alone in
#    its 10 km cell could be matched to its unit and read finely (the checker found this in the first drawing:
#    sixteen units). So a dot is drawn at its fine place ONLY where its cell holds eleven units or more; every other
#    unit is an open mark at the centre of its cell, which is what the table already says. The cell is taken from
#    the public table's own two columns (placed_east_km_to_10, placed_north_km_to_10), not rounded afresh from the
#    full table: the two differed for three units in the second drawing, and four to a cell was too few where the
#    dots lay close (the checker's seventh report). Eleven and not ten at the checker's last word: with ten, one
#    unit could still be guessed at.
#    Units not where their files say are left out, and those beyond the frame are counted in the output.
# The fine figures come from units_full.csv, which is not published; nothing here writes a unit's fine figure.
import sys, csv, math
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
B = '/home/agent1/where/'; OUT = sys.argv[1]
BLUE, ORANGE = '#2a78d6', '#eb6834'; SURF = '#fcfcfb'; INK = '#0b0b0b'; INK2 = '#52514e'; GRID = '#e4e3df'
full = {r['unit']: r for r in csv.DictReader(open(B + 'units_full.csv'))}; pub = {r['unit']: r for r in csv.DictReader(open(B + 'units.csv'))}
def dlon(a, b): return ((a - b + 180) % 360) - 180
def ew(lat, dl): return 111.195 * math.cos(math.radians(lat)) * dl
U = []
for u, r in full.items():
    e = []
    for mo in ('dec', 'aug'):
        if r['lon_' + mo] and r['hdr_lat_' + mo]: e.append(ew(float(r['hdr_lat_' + mo]), dlon(float(r['lon_' + mo]), float(r['hdr_lon_' + mo]))))
    if e: U.append(dict(unit=u, cell=(int(pub[u]['placed_east_km_to_10']), int(pub[u]['placed_north_km_to_10'])) if pub[u]['placed_east_km_to_10'] != '' else None, seen=r['seen'] == '1', east=float(np.mean(e)), stray=pub[u]['not_where_its_file_says_by_longitude'] == '1', placed=r['group'] == 'placed',
                        pe=float(r['east_km']) if r['east_km'] else None, pn=float(r['north_km']) if r['north_km'] else None, off=float(r['off_km']) if r['off_km'] else None))
n_all = len(U); n_un = sum(1 for x in U if not x['seen']); S = [x for x in U if x['stray']]; O = [x for x in U if not x['stray']]
a = np.array([abs(x['east']) for x in O])
print(f"units with a longitude and a header position: {n_all} ({n_un} not seen before, {n_all - n_un} seen before); not where their files say: {len(S)} ({sum(1 for x in S if not x['seen'])} not seen before, {sum(1 for x in S if x['seen'])} seen before): {100 * len(S) / n_all:.1f} per cent of all")
print(f"the other {len(O)}: east-west offset without its sign: the middle {np.median(a):.1f} km; within 10 km {int((a <= 10).sum())}, within 20 km {int((a <= 20).sum())}, within 50 km {int((a <= 50).sum())}; the largest {10 * round(a.max() / 10):.0f} km (to 10 km); the smallest among those not where their files say {min(10 * round(abs(x['east']) / 10) for x in S):.0f} km")
# ---- picture 1
edges = [0, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 1e9]; names = ['under 1 km', '1 to 2', '2 to 5', '5 to 10', '10 to 20', '20 to 50', '50 to 100', '100 to 200', '200 to 500', '500 to 1,000', 'over 1,000 km']
cnt = [sum(1 for x in O if lo <= abs(x['east']) < hi) for lo, hi in zip(edges[:-1], edges[1:])]; cs = [[x for x in S if lo <= abs(x['east']) < hi] for lo, hi in zip(edges[:-1], edges[1:])]
print('picture 1, units by distance east or west (not strays / strays): ' + '; '.join(f"{nm}: {c}/{len(s)}" for nm, c, s in zip(names, cnt, cs)))
fig = plt.figure(figsize=(5.0, 4.9), facecolor=SURF); ax = fig.add_axes([0.295, 0.035, 0.60, 0.815]); ax.set_facecolor(SURF)
y = np.arange(len(names))[::-1]; top = max(max(cnt), 1)
for yi, c, s, nm in zip(y, cnt, cs, names):
    if c: ax.barh(yi, c, height=0.62, color=BLUE, zorder=3); ax.text(c + top * 0.02, yi, str(c), va='center', ha='left', fontsize=12, color=INK)
    if s:
        ax.barh(yi, len(s), left=c, height=0.62, color=ORANGE, zorder=3)
        lab = sorted(s, key=lambda x: int(x['unit'][5:])); txt = ', '.join(x['unit'].replace('stars', '') for x in lab)
        ax.text(c + len(s) + top * 0.02, yi, f"{len(s)}: meter{'s' if len(s) > 1 else ''} {txt}", va='center', ha='left', fontsize=12, color=INK)
    if not c and not s: ax.text(top * 0.02, yi, 'none', va='center', ha='left', fontsize=12, color=INK2)
ax.set_yticks(y); ax.set_yticklabels(names, fontsize=12, color=INK); ax.set_xlim(0, top * 1.16); ax.set_ylim(-0.6, len(names) - 0.4)
ax.set_xticks([]); ax.tick_params(length=0)
for sp in ('top', 'right', 'bottom'): ax.spines[sp].set_visible(False)
ax.spines['left'].set_color(INK2)
ax.axhline(y[6] - 0.5, color=INK2, lw=0.9, ls=(0, (4, 3)), zorder=2)
ax.text(top * 1.16, y[6] - 0.5 - 0.12, 'beyond 100 km:\nnot where the file says', fontsize=11, color=INK2, ha='right', va='top', linespacing=1.15)
fig.text(0.015, 0.985, f'{n_all} sky meters: how far east or west of the place', fontsize=13, color=INK2, va='top'); fig.text(0.015, 0.937, 'in its file each one stands, by its own twilight', fontsize=13, color=INK2, va='top')
fig.savefig(OUT + '/where-offsets.png', dpi=140, facecolor=SURF); plt.close(fig)
# ---- picture 2
P = [x for x in U if x['placed'] and not x['stray']]; pe = np.array([x['pe'] for x in P]); pn = np.array([x['pn'] for x in P]); off = np.array([x['off'] for x in P]); R = 65.0
inside = (np.abs(pe) <= R) & (np.abs(pn) <= R)
print(f"picture 2: placed units that are where their files say by longitude: {len(P)} ({sum(1 for x in P if not x['seen'])} not seen before, {sum(1 for x in P if x['seen'])} seen before); the middle distance {np.median(off):.1f} km; "
      f"east-west without its sign {np.median(np.abs(pe)):.1f} km, north-south {np.median(np.abs(pn)):.1f} km; with its sign east {np.median(pe):+.1f}, north {np.median(pn):+.1f}; found north of the header's place: {int((pn > 0).sum())} of {len(P)}; "
      f"inside the frame of {R:.0f} km: {int(inside.sum())}; outside: {int((~inside).sum())}; within 50 km of the header's place: {int((off <= 50).sum())}")
fig = plt.figure(figsize=(5.0, 5.0), facecolor=SURF); ax = fig.add_axes([0.17, 0.115, 0.79, 0.76]); ax.set_facecolor(SURF)
ax.axhline(0, color=INK2, lw=0.9, zorder=2); ax.axvline(0, color=INK2, lw=0.9, zorder=2)
import collections
CL = [x['cell'] for x in P]; assert all(c is not None for c in CL)                    # each unit's cell as the public table has it
cells = collections.Counter(CL); LEAST = 11
fine = np.array([cells[c] >= LEAST for c in CL])
ax.plot(pe[inside & fine], pn[inside & fine], 'o', ms=5.5, color=BLUE, mec=SURF, mew=0.7, alpha=0.8, zorder=4)
lone = sorted(set(c for c, f, i in zip(CL, fine, inside) if i and not f))
for ce, cn in lone: ax.plot([ce], [cn], 'o', ms=7.5, mfc='none', mec=BLUE, mew=1.3, zorder=5)
n_open = int((inside & ~fine).sum())
fc = collections.Counter(c for c, f, i in zip(CL, fine, inside) if i and f); assert all(v >= LEAST for v in fc.values())
ring_sizes = collections.Counter(collections.Counter(c for c, f, i in zip(CL, fine, inside) if i and not f).values())
print(f"picture 2, drawing: dots at their fine places only in 10 km cells (the public table's own) that hold {LEAST} units or more: {int((inside & fine).sum())} dots in {len(fc)} cells; "
      f"the other {n_open} units inside the frame as open marks at the centres of {len(lone)} cells (units to a ring: " + ', '.join(f'{k} in {v} rings' for k, v in sorted(ring_sizes.items())) + f"; the most {max(ring_sizes)}); the fewest fine dots in any cell: {min(fc.values())}; "
      f"of the fine dots, north of the centre line {int((pn[inside & fine] > 0).sum())}; their middle north {np.median(pn[inside & fine]):+.1f} km, east-west without sign {np.median(np.abs(pe[inside & fine])):.1f} km")
ax.set_xlim(-R, R); ax.set_ylim(-R, R); ax.set_aspect('equal'); tk = [-50, -25, 0, 25, 50]
ax.set_xticks(tk); ax.set_xticklabels(['50 km\nwest', '25', '0', '25', '50 km\neast'], fontsize=12); ax.set_yticks(tk); ax.set_yticklabels(['50 km\nsouth', '25', '0', '25', '50 km\nnorth'], fontsize=12)
ax.grid(True, color=GRID, lw=1); ax.set_axisbelow(True); ax.tick_params(colors=INK2, length=0)
for sp in ('top', 'right', 'left', 'bottom'): ax.spines[sp].set_visible(False)
fig.text(0.015, 0.985, 'where the twilight puts each meter, measured from', fontsize=13, color=INK2, va='top'); fig.text(0.015, 0.94, 'the place in its file (the centre)', fontsize=13, color=INK2, va='top')
fig.savefig(OUT + '/where-scatter.png', dpi=140, facecolor=SURF); plt.close(fig)
