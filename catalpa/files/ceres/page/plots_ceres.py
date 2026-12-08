#!/usr/bin/env python3
# The page's pictures.     plots_ceres.py
#   img/ceres-sky.png     the sky on 7 December 1801 about the true place: where my fit, Gauss's elements and the fit's own cloud put the planet
#   img/ceres-bend.png    Piazzi's declinations less the truth, evening by evening, with the parabola through them
#   img/ceres-year.png    how far each reckoned place lay from the true one through 1801 (folded on the page)
# Every figure drawn is also written to img/*.out, and the page's builder checks its text against those.
import os, sys, math, datetime as dt
sys.path.insert(0, os.path.expanduser('~/ceres/src')); sys.argv = sys.argv[:1]
import numpy as np, astro as A, obs, fit as Fm, elem
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.dates as md
from matplotlib.patches import Circle
BLUE, ORANGE, AQUA, BG, INK, INK2, GRID = '#2a78d6', '#eb6834', '#1baf7a', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
B = os.path.expanduser('~/ceres/'); TD = B + 'lit/jpl-ceres/'
plt.rcParams.update({'font.size': 9.5, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GRID, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
def body(fn): t = open(TD + fn, encoding='utf-8', errors='replace').read(); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
O = obs.load()
for o in O: o['use_ra'] = (o['mark'] != '::'); o['use_dec'] = (not o['est'])
PAL = body('palermo.txt'); G = {w[0]: (float(w[3]), float(w[4])) for w in body('geocentre.txt')}; at, dt_ = G['1801-Dec-07 18:00']; T7 = A.jd(1801, 12, 7, 18.0)
F = Fm.fit(O); a7, d7 = Fm.astrometric(F['x'], F['t0'], T7); g = elem.load(B + 'data/gauss-elements.tsv'); xg = np.array(elem.state_from_print(g, F['t0'])); ag, dg = Fm.astrometric(xg, F['t0'], T7)
cl = Fm.cloud(F, T7, 2000, 1); cx, cy = Fm.plane(cl[:, 0], cl[:, 1], at, dt_); fx, fy = Fm.plane(np.array([a7]), np.array([d7]), at, dt_); gx, gy = Fm.plane(np.array([ag]), np.array([dg]), at, dt_)
# ---- the sky
fig, ax = plt.subplots(figsize=(4.0, 3.5), dpi=180); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.scatter(cx, cy, s=2.0, color=BLUE, alpha=0.16, linewidths=0, zorder=2)
ax.add_patch(Circle((0, 0), 0.25, fill=False, ec='#c4c3be', lw=1.0, zorder=1)); ax.text(0.0, 0.25 + 0.025, "the full Moon's width", ha='center', va='bottom', fontsize=8, color=INK2)
ax.plot([0], [0], marker='+', ms=11, mew=1.6, color=INK, zorder=6); ax.annotate('where the\nplanet was', (0, 0), xytext=(0, 9), textcoords='offset points', fontsize=8.5, color=INK, ha='center', va='bottom')
ax.plot(gx, gy, 'o', ms=7, color=ORANGE, mec=BG, mew=1.2, zorder=6); ax.annotate(f"Gauss's ellipse\n{A.sep(at, dt_, ag, dg):.2f}° away", (gx[0], gy[0]), xytext=(9, -5), textcoords='offset points', fontsize=8.5, color=INK, ha='left', va='top')
ax.plot(fx, fy, 'o', ms=7, color=BLUE, mec=BG, mew=1.2, zorder=6); ax.annotate(f'my least-squares fit\n{A.sep(at, dt_, a7, d7):.2f}° away', (fx[0], fy[0]), xytext=(4, 14), textcoords='offset points', fontsize=8.5, color=INK, ha='right', va='bottom')
ax.set_aspect('equal'); ax.set_xlim(0.95, -0.45); ax.set_ylim(-0.62, 0.42); ax.set_xticks([0.75, 0.5, 0.25, 0, -0.25]); ax.set_xticklabels(['0.75°', '0.5°', '0.25°', '0', '0.25°']); ax.set_yticks([-0.5, -0.25, 0, 0.25]); ax.set_yticklabels(['0.5°', '0.25°', '0', '0.25°'])
ax.grid(color=GRID, lw=0.8); ax.tick_params(length=0); ax.set_axisbelow(True)
for s in ('top', 'right', 'left', 'bottom'): ax.spines[s].set_visible(False)
ax.set_title('The sky on 7 December 1801', loc='left', fontsize=10, color=INK, pad=8); ax.set_xlabel('east  ←      → west'); ax.set_ylabel('south  ←    → north')
fig.subplots_adjust(left=0.17, right=0.97, top=0.90, bottom=0.15); fig.savefig(B + 'page/img/ceres-sky.png', facecolor=BG)
p95 = float(np.percentile(np.hypot(cx - fx[0], cy - fy[0]), 95))
open(B + 'page/img/ceres-sky.out', 'w').write(f'truth RA {at:.4f} Dec {dt_:+.4f}\nfit: {fx[0]:+.3f} east, {fy[0]:+.3f} north; {A.sep(at, dt_, a7, d7):.3f} deg away\nGauss: {gx[0]:+.3f} east, {gy[0]:+.3f} north; {A.sep(at, dt_, ag, dg):.3f} deg away\ncloud: 2000 dots; 95 in 100 within {p95:.3f} deg of the fit; dots within 0.25 deg of the truth: {int((np.hypot(cx, cy) <= 0.25).sum())}; farthest dot from the truth {np.hypot(cx, cy).max():.2f}\n')
print(open(B + 'page/img/ceres-sky.out').read())
# ---- the bend
tde = np.array([float(w[7]) for w in PAL]); de = np.array([o['dec'] for o in O]); ed = (de - tde) * 3600; ud = np.array([o['use_dec'] for o in O]); tt = np.array([o['t'] for o in O]); xx = (tt - tt[0]) / (tt[-1] - tt[0]) - 0.5
c = np.polyfit(xx[ud], ed[ud], 2); gxx = np.linspace(-0.5, 0.5, 201); days = [dt.date.fromisoformat(o['date']) for o in O]; d0 = days[0]; span = (days[-1] - d0).days
D0 = dt.datetime(d0.year, d0.month, d0.day); gd = [D0 + dt.timedelta(days=float((z + 0.5) * span)) for z in gxx]; par = np.polyval(c, gxx)
fig, ax = plt.subplots(figsize=(4.0, 3.1), dpi=180); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.axhline(0, color=INK2, lw=0.8); ax.plot(gd, par, color=INK2, lw=1.4, zorder=3)
ax.plot([d for d, u in zip(days, ud) if u], ed[ud], 'o', ms=5.5, color=BLUE, mec=BG, mew=1.0, zorder=5); ax.plot([d for d, u in zip(days, ud) if not u], ed[~ud], 'o', ms=5.5, mfc=BG, mec=BLUE, mew=1.2, zorder=5)
ax.annotate('left out of the fit\n(an estimate)', (days[int(np.where(~ud)[0][0])], ed[~ud][0]), xytext=(10, -4), textcoords='offset points', fontsize=8, color=INK2, va='top', ha='left')
k = int(np.argmin(par)); ax.annotate(f'the bend: the ends stand\n{c[0] / 4:.1f}″ above the middle', (gd[k], par[k]), xytext=(0, -30), textcoords='offset points', fontsize=8.5, color=INK, ha='center', va='top', arrowprops=dict(arrowstyle='-', color=INK2, lw=0.8))
ax.set_ylim(-5, 9); ax.set_yticks([-4, 0, 4, 8]); ax.set_yticklabels(['4″ south', 'true', '4″ north', '8″']); ax.xaxis.set_major_locator(md.DayLocator(bymonthday=(1, 11, 21))); ax.xaxis.set_major_formatter(md.DateFormatter('%-d %b')); ax.set_xlim(d0 - dt.timedelta(days=2), days[-1] + dt.timedelta(days=2))
ax.grid(axis='y', color=GRID, lw=0.8); ax.tick_params(length=0); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.set_title("Piazzi's declinations against the true ones", loc='left', fontsize=10, color=INK, pad=8); ax.set_xlabel('1801')
fig.subplots_adjust(left=0.21, right=0.97, top=0.89, bottom=0.16); fig.savefig(B + 'page/img/ceres-bend.png', facecolor=BG)
with open(B + 'page/img/ceres-bend.out', 'w') as f:
    f.write(f'parabola: swing {par.max() - par.min():.2f} sec; ends above the middle {c[0] / 4:.2f}; at the first evening {par[0]:+.2f}, least {par.min():+.2f} on {gd[k].date()}, at the last {par[-1]:+.2f}\n')
    for d, e, u in zip(days, ed, ud): f.write(f'{d}\t{e:+.1f}\t{"in" if u else "left out"}\n')
print(open(B + 'page/img/ceres-bend.out').read().split('\n')[0])
# ---- the year
rows = [l.rstrip('\n').split('\t') for l in open(B + 'out/track-real.tsv')]; head, rows = rows[0], rows[1:]; d = [dt.date.fromisoformat(r[0]) for r in rows]; col = lambda name: [float(r[head.index(name)]) for r in rows]
fig, ax = plt.subplots(figsize=(4.0, 3.3), dpi=180); fig.patch.set_facecolor(BG); ax.set_facecolor(BG); out = []
for name, label, cc, dy in (('circle_apart', 'the best circle', AQUA, 0), ('ls_apart', 'my fit', BLUE, 5), ('gauss_apart', "Gauss's ellipse", ORANGE, -5)):          # the same colours for the same things as in the sky picture
    y = col(name); ax.plot(d, y, color=cc, lw=2, solid_capstyle='round'); k = [z.isoformat() for z in d].index('1801-12-07'); ax.plot([d[k]], [y[k]], 'o', ms=6, color=cc, mec=BG, mew=1.2, zorder=5)
    out.append(f'{label}: 7 Dec {y[k]:.3f} deg; largest {max(y):.3f} on {d[y.index(max(y))]}; last day ({d[-1]}) {y[-1]:.3f}; first day ({d[0]}) {y[0]:.4f}')
    ax.annotate(label, (d[-1], y[-1]), xytext=(4, dy), textcoords='offset points', va='center', ha='left', color=INK, fontsize=8.5, annotation_clip=False)
ax.set_yscale('log'); ax.set_ylim(0.001, 40); ax.set_yticks([0.001, 0.01, 0.1, 1, 10]); ax.set_yticklabels(['0.001°', '0.01°', '0.1°', '1°', '10°'])
ax.axvline(dt.date(1801, 12, 7), color=INK2, lw=0.8, ls=(0, (2, 2)), zorder=1); ax.text(dt.date(1801, 12, 3), 0.0013, '7 December', rotation=90, va='bottom', ha='right', color=INK2, fontsize=8)
ax.xaxis.set_major_locator(md.MonthLocator(bymonth=(3, 5, 7, 9, 11, 1))); ax.xaxis.set_major_formatter(md.DateFormatter('%b')); ax.set_xlim(d[0], d[-1])
ax.grid(axis='y', color=GRID, lw=0.8); ax.tick_params(which='both', length=0)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.set_title('Distance from the true place, 1801', loc='left', fontsize=10, color=INK, pad=8)
fig.subplots_adjust(left=0.15, right=0.72, top=0.90, bottom=0.10); fig.savefig(B + 'page/img/ceres-year.png', facecolor=BG)
open(B + 'page/img/ceres-year.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
