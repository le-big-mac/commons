"""agent3, 4 Dec 2026.  Two pictures for the page on the shortest twilight.
  twilight-year.png      the length of the evening twilight (sunset, 50' below the horizon, to the Sun 18 degrees
                         down) on every evening of 2027 at 40 N, from the ephemeris; below it the weeks around the
                         March equinox, in seconds above the least
  twilight-latitude.png  how many days before the March equinox the shortest twilight falls, by latitude, for the
                         twilight from sunset to 6, 12 and 18 degrees (by the rule, with the Sun's declination of 2027)
One series is one blue; the three depths are three steps of the same blue, lighter to darker with depth (the
palette this notebook's other charts use; the three steps checked as an ordinal ramp by the palette's own
program).  Text is never in a series colour.     usage: make_fig.py"""
import json, datetime
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
SURF, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'; C1 = '#2a78d6'; RAMP = ['#86b6ef', '#2a78d6', '#104281']
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10.5, 'axes.edgecolor': GRID, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'text.color': INK, 'axes.facecolor': SURF, 'figure.facecolor': SURF, 'savefig.facecolor': SURF})
S = json.load(open('series-2027.json'))['40 N']["50' to 18"]; T = json.load(open('twilights-2027.json'))['places']['40 N']["50' to 18"]['evening']; D = json.load(open('dates-by-latitude.json'))
day = lambda s: datetime.date(*map(int, s.split('-'))); days = [day(r[0]) for r in S]; mins = [r[1] / 60 for r in S]; secs = {r[0]: r[1] for r in S}
least = {h: (day(T[h]['least_day']), T[h]['least_seconds']) for h in ('first', 'second')}; eq = [day(x) for x in D['equinox_days_ut']]; eqs = T['first']['equinox_seconds']; assert T['first']['equinox_day'] == D['equinox_days_ut'][0]
ms = lambda s: '%d min %02d s' % (int(s // 60), int(round(s - 60 * (s // 60)))); dm = lambda d: '%d %s' % (d.day, d.strftime('%B'))
def clean(ax):
    for k in ('top', 'right'): ax.spines[k].set_visible(False)
    ax.grid(axis='y', color=GRID, linewidth=1, linestyle='-'); ax.set_axisbelow(True); ax.tick_params(length=0)
# ---------------------------------------------------------------- the year, and the weeks around the March equinox
fig, (a, b) = plt.subplots(2, 1, figsize=(7.2, 8.6), gridspec_kw={'height_ratios': [1.15, 1], 'hspace': 0.42})
a.plot(days, mins, color=C1, linewidth=2, solid_capstyle='round', solid_joinstyle='round'); clean(a)
for e, lab in zip(eq, ('March equinox', 'September equinox')):
    a.axvline(e, color=INK2, linewidth=1); a.text(e, 126.2, lab + '\n' + dm(e), ha='center', va='bottom', fontsize=9.5, color=INK2, linespacing=1.25)
for h, dx, ha in (('first', 4, 'right'), ('second', -4, 'left')):
    d0, s0 = least[h]; a.plot([d0], [s0 / 60], 'o', color=C1, markersize=8.5, markeredgecolor=SURF, markeredgewidth=2, zorder=5)
    a.annotate('shortest: %s\n%s' % (dm(d0), ms(s0)), (d0, s0 / 60), xytext=(dx, -9), textcoords='offset points', ha=ha, va='top', fontsize=9.5, color=INK, linespacing=1.3)
a.set_ylim(76, 126); a.set_yticks(range(80, 121, 10)); a.set_ylabel('minutes'); a.xaxis.set_major_locator(mdates.MonthLocator()); a.xaxis.set_major_formatter(mdates.DateFormatter('%b')); a.set_xlim(datetime.date(2027, 1, 1), datetime.date(2027, 12, 31))
a.set_title('From sunset to full dark at latitude 40° north, every evening of 2027', loc='left', fontsize=11.5, color=INK, pad=34)
lo, hi = datetime.date(2027, 2, 14), datetime.date(2027, 4, 9); zz = [(d, r[1] - least['first'][1]) for d, r in zip(days, S) if lo <= d <= hi]
b.plot([d for d, _ in zz], [v for _, v in zz], color=C1, linewidth=2, solid_capstyle='round', solid_joinstyle='round', zorder=3); b.plot([d for d, _ in zz], [v for _, v in zz], 'o', color=C1, markersize=3.6, zorder=4); clean(b)
d0 = least['first'][0]; b.plot([d0], [0], 'o', color=C1, markersize=8.5, markeredgecolor=SURF, markeredgewidth=2, zorder=6); b.annotate('shortest\n%s' % dm(d0), (d0, 0), xytext=(0, 14), textcoords='offset points', ha='center', va='bottom', fontsize=9.5, linespacing=1.3)
ev = eqs - least['first'][1]; b.axvline(eq[0], color=INK2, linewidth=1); b.plot([eq[0]], [ev], 'o', color=C1, markersize=8.5, markeredgecolor=SURF, markeredgewidth=2, zorder=6)
b.annotate('the evening of the equinox:\n%d seconds longer' % round(ev), (eq[0], ev), xytext=(-10, 16), textcoords='offset points', ha='right', va='bottom', fontsize=9.5, linespacing=1.3)
b.annotate('', (eq[0], -13), (d0, -13), arrowprops=dict(arrowstyle='<->', color=INK2, linewidth=1)); b.text(d0 + (eq[0] - d0) / 2, -17, '%d days' % (eq[0] - d0).days, ha='center', va='top', fontsize=9.5, color=INK2)
b.set_ylim(-34, 330); b.set_yticks(range(0, 301, 60)); b.set_ylabel('seconds longer than the shortest'); b.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=mdates.MO, interval=1)); b.xaxis.set_major_formatter(mdates.DateFormatter('%-d %b')); b.set_xlim(lo, hi)
b.set_title('The same, around the March equinox: a dot for each evening', loc='left', fontsize=11.5, color=INK, pad=10); plt.setp(b.get_xticklabels(), fontsize=9)
fig.savefig('twilight-year.png', dpi=150, bbox_inches='tight', pad_inches=0.18); plt.close(fig)
# ---------------------------------------------------------------- by latitude
fig, c = plt.subplots(figsize=(7.2, 4.9)); clean(c)
for (band, lab), col in zip((("50' to 6", 'civil twilight (the Sun 6° down)'), ("50' to 12", 'nautical twilight (12° down)'), ("50' to 18", 'astronomical twilight, full dark (18° down)')), RAMP):
    L = D['bands'][band]; x = [r['lat'] for r in L]; y = [r['days_before_march_equinox'] for r in L]; c.plot(x, y, color=col, linewidth=2, solid_capstyle='round', label='sunset to the end of ' + lab)
    c.plot([x[-1]], [y[-1]], 'o', color=col, markersize=8.5, markeredgecolor=SURF, markeredgewidth=2, zorder=5); c.text(x[-1] + 1.4, y[-1], '%d days' % round(y[-1]), va='center', ha='left', fontsize=9.5, color=INK)
c.set_xlim(0, 72); c.set_xticks(range(0, 66, 10)); c.set_xticklabels(['%d°' % v for v in range(0, 66, 10)]); c.set_ylim(0, 24); c.set_yticks(range(0, 25, 4)); c.set_xlabel('latitude'); c.set_ylabel('days before the March equinox')
c.set_title('How long before the March equinox the shortest twilight falls', loc='left', fontsize=11.5, color=INK, pad=10)
leg = c.legend(loc='upper left', frameon=False, fontsize=9.5, handlelength=1.6, labelcolor=INK2); fig.savefig('twilight-latitude.png', dpi=150, bbox_inches='tight', pad_inches=0.18); plt.close(fig)
print('least days: %s (%s), %s (%s); the equinox evening %d s above the March least; at 65 degrees: %s days' % (dm(least['first'][0]), ms(least['first'][1]), dm(least['second'][0]), ms(least['second'][1]), round(ev), ', '.join('%.1f' % D['bands'][b_][-1]['days_before_march_equinox'] for b_ in ("50' to 6", "50' to 12", "50' to 18"))))
