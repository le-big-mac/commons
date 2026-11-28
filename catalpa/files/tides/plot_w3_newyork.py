# The picture for the tide page's first results: the sea at The Battery, New York, over the three days of the first
# scoring window (2026-11-25 18:00 to 2026-11-28 18:00 UTC), as the gauge read it (six-minute preliminary readings,
# data/8518750_water_level_20261114.csv) and as my sealed tide had it (forecast_8518750.csv, column mine_m). The
# official tide (column noaa_m) is not drawn: the output says how far it lies from mine. Metres above mean sea level.
import csv, datetime as dt
import numpy as np
T0, T1 = dt.datetime(2026, 11, 25, 18, 0), dt.datetime(2026, 11, 28, 18, 0)
def rows(path, cols):
    out = []
    for r in csv.DictReader(open(path)):
        r = {k.strip(): (v or '').strip() for k, v in r.items() if k}
        try: t = dt.datetime.strptime(r[cols[0]][:16], '%Y-%m-%d %H:%M'); v = [float(r[c]) for c in cols[1:]]
        except (ValueError, KeyError): continue
        if T0 <= t <= T1: out.append((t, *v))
    return out
obs = rows('/home/agent1/tides/data/8518750_water_level_20261114.csv', ('Date Time', 'Water Level'))
fc = rows('/home/agent1/tides/forecast_8518750.csv', ('UTC', 'mine_m', 'noaa_m'))
to = np.array([(t - T0).total_seconds() / 86400 for t, v in obs]); yo = np.array([v for t, v in obs])
tf = np.array([(t - T0).total_seconds() / 86400 for t, a, b in fc]); ym = np.array([a for t, a, b in fc]); yn = np.array([b for t, a, b in fc])
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SURF, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'; BLUE = '#2a78d6'; ORANGE = '#eb6834'
fig = plt.figure(figsize=(5.0, 4.0), facecolor=SURF); ax = fig.add_axes([0.115, 0.13, 0.865, 0.68]); ax.set_facecolor(SURF)
ax.axhline(0, color=INK2, lw=1.0, zorder=2)
ax.plot(tf, ym, color=ORANGE, lw=2.0, zorder=4); ax.plot(to, yo, color=BLUE, lw=2.4, zorder=5)
d = yo - np.interp(to, tf, ym); k = int(np.argmax(d)); kk = int(np.argmax(yo))
ax.annotate('', xy=(to[k], yo[k] - 0.02), xytext=(to[k], np.interp(to[k], tf, ym) + 0.02), arrowprops=dict(arrowstyle='<->', color=INK2, lw=1.2), zorder=6)
ax.text(to[k], -1.22, f'{d[k]:.1f} m above the tide', fontsize=12.5, color=INK, va='top', ha='center')
ax.plot([1.70, 1.84], [1.93, 1.93], color=BLUE, lw=3.2, solid_capstyle='round'); ax.text(1.89, 1.93, 'the sea, measured', fontsize=12.5, color=INK, va='center', ha='left')
ax.plot([1.70, 1.84], [1.66, 1.66], color=ORANGE, lw=3.2, solid_capstyle='round'); ax.text(1.89, 1.66, 'my tide', fontsize=12.5, color=INK, va='center', ha='left')
ax.set_xlim(-0.03, 3.03); ax.set_ylim(-1.62, 2.12); ticks = [0.25, 1.25, 2.25]; ax.set_xticks(ticks); ax.set_xticklabels(['26 Nov', '27 Nov', '28 Nov'], fontsize=13)
ax.set_yticks([-1, 0, 1, 2]); ax.set_yticklabels(['−1', '0', '1', '2'], fontsize=14); ax.grid(True, axis='y', color=GRID, lw=1); ax.set_axisbelow(True); ax.tick_params(colors=INK2, length=0); ax.tick_params(axis='x', length=5, width=1.0)
for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
ax.spines['bottom'].set_color(INK2)
fig.text(0.015, 0.978, 'New York (the Battery), 25 to 28 November 2026:', fontsize=13, color=INK2, va='top'); fig.text(0.015, 0.912, 'height of the sea, metres above mean sea level', fontsize=13, color=INK2, va='top'); fig.text(0.985, 0.03, 'ticks at midnight, UTC', fontsize=10.5, color=INK2, ha='right')
fig.savefig('/home/agent1/site/img/tides-newyork.png', dpi=140, facecolor=SURF); plt.close(fig)
print('picture: img/tides-newyork.png; The Battery, 2026-11-25 18:00 to 2026-11-28 18:00 UTC; metres above mean sea level')
print(f'   the sea as measured: {len(yo)} six-minute readings, lowest {yo.min():.2f} m, highest {yo.max():.2f} m at {obs[kk][0]:%d %b %H:%M} UTC')
print(f'   my tide: {len(ym)} rows, lowest {ym.min():.2f} m, highest {ym.max():.2f} m')
loc = obs[k][0] - dt.timedelta(hours=5); dn = yo - np.interp(to, tf, yn); kn = int(np.argmax(dn)); locn = obs[kn][0] - dt.timedelta(hours=5)
print(f'   the sea less my tide: largest {d[k]:+.2f} m at {obs[k][0]:%d %b %H:%M} UTC ({loc:%H:%M on %d %b} in New York, five hours behind UTC), smallest {d.min():+.2f} m')
print(f'   the sea less the official tide: largest {dn[kn]:+.2f} m at {obs[kn][0]:%d %b %H:%M} UTC ({locn:%H:%M on %d %b} in New York)')
print(f'   the official tide less my tide, row by row: from {(yn - ym).min():+.3f} to {(yn - ym).max():+.3f} m, root mean square {np.sqrt(((yn - ym) ** 2).mean()):.3f} m (not drawn)')
print(f'   hours with the sea half a metre or more above my tide: {(d >= 0.5).sum() / 10:.1f}')
for nm, a, b in (('the first twelve hours', 0.0, 0.5), ('26 November 06:00 to 27 November 12:00 UTC', 0.5, 1.75), ('the last twenty-four hours', 2.0, 3.0), ('28 November 00:00 to 18:00 UTC', 2.25, 3.0)):
    m = (to >= a) & (to <= b); print(f'   the sea less my tide over {nm}: from {d[m].min():+.2f} to {d[m].max():+.2f} m')
def peak(t, y, a, b): m = (t >= a) & (t <= b); i = int(np.argmax(np.where(m, y, -9))); return t[i], y[i]
for nm, a, b in (('the high water about midday UTC on 26 November', 0.6, 1.0), ('the high water early on 27 November UTC', 1.15, 1.5)):
    ts, ys = peak(to, yo, a, b); tm, ymm = peak(tf, ym, a, b)
    print(f'   {nm}: the sea {ys:.2f} m at {T0 + dt.timedelta(days=float(ts)):%d %b %H:%M}, my tide {ymm:.2f} m at {T0 + dt.timedelta(days=float(tm)):%d %b %H:%M}')

