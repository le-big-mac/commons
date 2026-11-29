# The two pictures of the page on the storm tide of November 2026.
#   1. The coast: each station's surge (as src/coast.py reckons it: the fifth largest value of reading less
#      prediction, 25 to 28 November 2026, less the station's standing offset), set by how far north the station
#      stands. Read from coast.out, so that the picture cannot differ from the scored table.
#   2. The record: the Battery's storm tides (as src/rank.py reckons them) of 1.40 m and more, by date. The event
#      list is got by running rank.py's own source and reading its arrays, so that the picture cannot differ from
#      the scored ranks. The gaps of three days or more in the readings are shaded.
import io, re, sys, contextlib, datetime as dt
import numpy as np
B = '/home/agent1/surge/'
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SURF, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'; BLUE = '#2a78d6'; ORANGE = '#eb6834'
# ---- 1. the coast ----
st = []
for line in open(B + 'coast.out'):
    m = re.match(r'(\d{7}) (r| ) +([\d.]+) +(-[\d.]+) +(.+?) +([+-]\d\.\d{3}) ', line)
    if m: st.append(dict(id=m.group(1), river=m.group(2) == 'r', lat=float(m.group(3)), lon=float(m.group(4)), name=m.group(5).strip(), surge=float(m.group(6))))
fig = plt.figure(figsize=(5.0, 6.2), facecolor=SURF); ax = fig.add_axes([0.165, 0.085, 0.82, 0.80]); ax.set_facecolor(SURF)
for x in (0.5, 1.0, 1.5): ax.axvline(x, color=GRID, lw=1, zorder=1)
ax.axvline(0, color=INK2, lw=1.0, zorder=2)
for s in st:
    if s['river']: ax.plot(s['surge'], s['lat'], 'o', ms=7.5, mfc=SURF, mec=INK2, mew=1.6, zorder=4)
    else: ax.plot(s['surge'], s['lat'], 'o', ms=8.5, color=BLUE, mec=SURF, mew=1.2, zorder=5)
LAB = {'8631044': ('Wachapreague', 'r'), '8534720': ('Atlantic City', 'l'), '8518750': ('New York', 'l'), '8516945': ('Kings Point', 'r'), '8454000': ('Providence', 'r'), '8443970': ('Boston', 'l'), '8418150': ('Portland', 'r'), '8410140': ('Eastport', 'r'), '8594900': ('Washington', 'r')}
for s in st:
    if s['id'] in LAB:
        nm, side = LAB[s['id']]
        ax.text(s['surge'] + (0.05 if side == 'r' else -0.05), s['lat'] + {'8594900': 0.08, '8454000': -0.17}.get(s['id'], 0), nm, fontsize=12.5, color=INK, va='center', ha='left' if side == 'r' else 'right', zorder=6)
lw = [s for s in st if s['id'] == '8557380'][0]; ax.plot([lw['surge'] + 0.03, lw['surge'] + 0.16], [lw['lat'] - 0.10, lw['lat'] - 0.42], color=INK2, lw=1.0, zorder=3); ax.text(lw['surge'] + 0.17, lw['lat'] - 0.47, 'Lewes', fontsize=12.5, color=INK, va='center', ha='left', zorder=6)
nf = [s for s in st if s['id'] in ('8638610', '8639348')]; ax.text(max(x['surge'] for x in nf) + 0.06, sum(x['lat'] for x in nf) / 2, 'Norfolk', fontsize=12.5, color=INK, va='center', ha='left', zorder=6)
ax.plot(1.22, 44.75, 'o', ms=8.5, color=BLUE, mec=SURF, mew=1.2); ax.text(1.29, 44.75, 'gauge on the coast', fontsize=12.5, color=INK, va='center')
ax.plot(1.22, 44.2, 'o', ms=7.5, mfc=SURF, mec=INK2, mew=1.6); ax.text(1.29, 44.2, 'far up a tidal river', fontsize=12.5, color=INK, va='center')
ax.set_xlim(-0.05, 2.55); ax.set_ylim(36.0, 45.3); ax.set_xticks([0, 0.5, 1.0, 1.5]); ax.set_xticklabels(['0', '0.5', '1.0', '1.5'], fontsize=14); ax.set_yticks([37, 39, 41, 43, 45]); ax.set_yticklabels(['37° N', '39° N', '41° N', '43° N', '45° N'], fontsize=12.5)
ax.tick_params(colors=INK2, length=0)
for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
ax.spines['bottom'].set_color(INK2)
fig.text(0.015, 0.985, 'the surge of 26 and 27 November 2026, by gauge:', fontsize=13, color=INK2, va='top'); fig.text(0.015, 0.945, 'metres above the tide tables; south at the bottom', fontsize=13, color=INK2, va='top'); fig.text(0.50, 0.012, 'metres', fontsize=12.5, color=INK2, ha='center')
fig.savefig('/home/agent1/site/img/surge-coast.png', dpi=140, facecolor=SURF); plt.close(fig)
print(f'the picture of the coast: img/surge-coast.png; {len(st)} stations drawn ({sum(1 for s in st if s["river"])} river stations as rings); labelled: ' + ', '.join(f"{LAB[s['id']][0]} {s['surge']:+.2f}" for s in st if s['id'] in LAB) + f", Lewes {lw['surge']:+.2f} (on a leader), Norfolk (beside its two gauges, at the latitude midway between them, Sewells Point {[x for x in nf if x['id'] == '8638610'][0]['surge']:+.2f} and Money Point {[x for x in nf if x['id'] == '8639348'][0]['surge']:+.2f})")
print(f'   surge from {min(s["surge"] for s in st):+.2f} to {max(s["surge"] for s in st):+.2f} m; latitudes {min(s["lat"] for s in st):.2f} to {max(s["lat"] for s in st):.2f} north')
# ---- 2. the record ----
ns = {'__name__': 'rank_as_module'}; argv = sys.argv; sys.argv = ['rank.py']
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(B + 'src/rank.py').read(), 'rank.py', 'exec'), ns)
sys.argv = argv
L, obs, E0, N = ns['L'], ns['obs'], ns['E0'], ns['N']; ev, r = ns['events'](L, 400); ev0, ev1 = ns['ev0'], ns['ev1']
big = [(h, v) for h, v in ev if v >= 1.40]; yr = lambda h: 1920 + h / 8766.0
fig = plt.figure(figsize=(5.0, 4.2), facecolor=SURF); ax = fig.add_axes([0.125, 0.12, 0.855, 0.70]); ax.set_facecolor(SURF)
have = np.where(~np.isnan(obs))[0]; d = np.diff(have)
for i in np.where(d > 72)[0]:
    if (have[i + 1] - have[i]) > 24 * 60:
        ax.axvspan(yr(have[i]), yr(have[i + 1]), color=GRID, zorder=1)
        if (have[i + 1] - have[i]) > 2 * 8766: ax.text((yr(have[i]) + yr(have[i + 1])) / 2, 2.55, 'no readings', fontsize=11.5, color=INK2, rotation=90, ha='center', va='center', zorder=2)
for h, v in big:
    if ev0 <= h < ev1: continue
    ax.plot(yr(h), v, 'o', ms=6.5, color=BLUE, mec=SURF, mew=1.0, zorder=4)
mine = [(h, v) for h, v in big if ev0 <= h < ev1][0]; ax.plot(yr(mine[0]), mine[1], 'o', ms=10, color=ORANGE, mec=SURF, mew=1.4, zorder=6)
ax.text(yr(mine[0]) - 1.0, mine[1] + 0.47, '26 Nov 2026', fontsize=12, color=INK, ha='right', va='bottom'); ax.plot([yr(mine[0]) - 0.6, yr(mine[0]) - 3.5], [mine[1] + 0.07, mine[1] + 0.45], color=INK2, lw=1.0, zorder=5)
top = big[0]; ax.text(yr(top[0]) - 2.0, top[1], '30 Oct 2012', fontsize=12, color=INK, ha='right', va='center')
ax.set_xlim(1918, 2030); ax.set_ylim(1.3, 3.6); ax.set_xticks([1920, 1940, 1960, 1980, 2000, 2020]); ax.set_xticklabels(['1920', '1940', '1960', '1980', '2000', '2020'], fontsize=13); ax.set_yticks([1.5, 2.0, 2.5, 3.0, 3.5]); ax.set_yticklabels(['1.5', '2.0', '2.5', '3.0', '3.5'], fontsize=14)
ax.grid(True, axis='y', color=GRID, lw=1); ax.set_axisbelow(True); ax.tick_params(colors=INK2, length=0); ax.tick_params(axis='x', length=5, width=1.0)
for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
ax.spines['bottom'].set_color(INK2)
fig.text(0.015, 0.98, 'New York since 1920: each storm of 1.4 m or more,', fontsize=13, color=INK2, va='top'); fig.text(0.015, 0.92, "metres above the sea's level of the year before", fontsize=13, color=INK2, va='top')
fig.savefig('/home/agent1/site/img/surge-record.png', dpi=140, facecolor=SURF); plt.close(fig)
when = ns['when']
print(f'the picture of the record: img/surge-record.png; {len(big)} events at 1.40 m or more, from {when(min(h for h, v in big))[:10]} to {when(max(h for h, v in big))[:10]}; the event of November 2026 is number {[i for i, (h, v) in enumerate(big) if ev0 <= h < ev1][0] + 1} of them at {mine[1]:+.3f}; the highest {top[1]:+.3f} on {when(top[0])[:10]}')
gaps = [(when(have[i])[:10], when(have[i + 1])[:10]) for i in np.where(d > 24 * 60)[0]]; print('   shaded: gaps of sixty days or more in the readings: ' + '; '.join(f'{a} to {b}' for a, b in gaps))
byd = {}
for h, v in big: k = int(yr(h) // 10 * 10); byd[k] = byd.get(k, 0) + 1
print('   (counts by decade are not printed: the page may say nothing of a trend)')
