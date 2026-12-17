#!/usr/bin/env python3
"""The three pictures of the page (made after the run; redrawn once after a phone visitor's and my checker's reports):
   bi-triangle.png  the idea: the eye on a hill, the level line, the line of sight to the horizon, the Earth's centre (not to scale)
   bi-map.png       the ground about the fort: the two coordinates given for it, the fort's ridge, the hill and its two tops, two other tops
   bi-horizon.png   the skyline from the hill's further top, and below it the plain's horizon drawn large with al-Biruni's 34 minutes
   Reads ~/biruni/after/out/wd.json and the tiles; writes only under ~/birunipage/img/."""
import os, sys, json, math
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Polygon
from PIL import Image
H = os.path.expanduser; P = H('~/birunipage/img/')
BG, INK, INK2, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
BLUE, ORANGE = '#2a78d6', '#eb6834'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': INK, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2})
def save(fig, name):
    fig.savefig(P + name + '-full.png', facecolor=BG)
    im = Image.open(P + name + '-full.png').convert('RGB').quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); im.save(P + name + '.png', optimize=True); os.remove(P + name + '-full.png')
    return os.path.getsize(P + name + '.png'), im.size
info = {}

# ---------- 0. the idea (a drawing, not to scale) ----------
fig, ax = plt.subplots(figsize=(4.0, 4.1), dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
Rr, Hh = 6.0, 1.4; th = math.acos(Rr / (Rr + Hh)); K = (0.0, 0.0); E = (0.0, Rr + Hh); T = (-Rr * math.sin(th), Rr * math.cos(th))
a = np.radians(np.linspace(52, 152, 200)); ax.plot(Rr * np.cos(a), Rr * np.sin(a), color=INK, linewidth=1.4)                                   # the Earth's surface
ax.add_patch(Polygon([(-0.62, Rr * math.cos(0.104)), E, (0.62, Rr * math.cos(0.104))], closed=True, facecolor='#d9d6cc', edgecolor=INK, linewidth=0.9))   # the hill
ax.plot([E[0] - 4.9, E[0] + 1.0], [E[1], E[1]], color=INK2, linewidth=0.9, linestyle=(0, (4, 3)))                                               # the level line
ax.plot([E[0], T[0]], [E[1], T[1]], color=BLUE, linewidth=1.6)                                                                                    # the line of sight
ax.plot([K[0], T[0]], [K[1], T[1]], color=INK2, linewidth=0.8); ax.plot([K[0], E[0]], [K[1], Rr], color=INK2, linewidth=0.8)                   # two radii
ax.add_patch(Arc(E, 2.6, 2.6, angle=0, theta1=180, theta2=180 + math.degrees(th), color=ORANGE, linewidth=1.8))                                 # the angle at the eye
ax.add_patch(Arc(K, 2.6, 2.6, angle=0, theta1=90, theta2=90 + math.degrees(th), color=ORANGE, linewidth=1.8))                                   # the same angle at the centre
u = np.array([E[0] - T[0], E[1] - T[1]]); u = u / np.hypot(*u); v = np.array([K[0] - T[0], K[1] - T[1]]); v = v / np.hypot(*v); q = 0.32
ax.plot([T[0] + q * u[0], T[0] + q * (u[0] + v[0]), T[0] + q * v[0]], [T[1] + q * u[1], T[1] + q * (u[1] + v[1]), T[1] + q * v[1]], color=INK2, linewidth=0.7)   # the right angle at the horizon
ax.plot([E[0]], [E[1]], 'o', color=INK, markersize=3.5); ax.plot([T[0]], [T[1]], 'o', color=INK, markersize=3.5); ax.plot([K[0]], [K[1]], 'o', color=INK, markersize=3.5)
ax.text(E[0] + 0.2, E[1] + 0.22, 'the eye', fontsize=9, ha='left', va='bottom'); ax.text(-4.85, E[1] + 0.16, 'a level line', fontsize=9, color=INK2, ha='left', va='bottom')
ax.text(-1.75, E[1] - 0.55, 'the angle\nhe measured', fontsize=9, ha='right', va='top'); ax.text(T[0] - 0.22, T[1] + 0.12, 'the horizon', fontsize=9, ha='right', va='bottom')
ax.text(0.78, Rr + 0.62, 'the hill', fontsize=9, ha='left', va='center'); ax.text(0.22, 0.02, 'the Earth\'s centre', fontsize=9, ha='left', va='center')
ax.text(-0.9, 1.75, 'the same\nangle', fontsize=9, ha='right', va='center'); ax.text(0.2, 3.3, 'the Earth\'s\nradius', fontsize=8.6, color=INK2, ha='left', va='center')
ax.set_xlim(-5.6, 3.0); ax.set_ylim(-0.55, 8.35); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('The idea (not to scale)', fontsize=10.5, loc='left', pad=4); fig.subplots_adjust(left=0.02, right=0.98, top=0.93, bottom=0.02)
n, size = save(fig, 'bi-triangle'); info['triangle'] = {'bytes': n, 'size': size, 'angle_degrees': math.degrees(th)}

# ---------- 1. the horizon ----------
J = json.load(open(H('~/biruni/after/out/wd.json'))); rows = J['rows']; az = np.array([r['az'] for r in rows])
d13 = np.array([r['dip+0.13'] for r in rows]); d0 = np.array([r['dip+0.00'] for r in rows]); d20 = np.array([r['dip+0.20'] for r in rows])
fig, (a1, a2) = plt.subplots(2, 1, figsize=(4.0, 5.0), dpi=200, gridspec_kw={'height_ratios': [1.0, 1.25]}); fig.patch.set_facecolor(BG)
for ax in (a1, a2):
    ax.set_facecolor(BG); ax.grid(axis='y', color=GRID, linewidth=0.6); ax.set_axisbelow(True)
    for s_ in ('top', 'right'): ax.spines[s_].set_visible(False)
TOP = 12.0
a1.plot(az, np.minimum(-d13, TOP + 5), color=BLUE, linewidth=1.5, solid_capstyle='round'); a1.axhline(0.0, color=INK2, linewidth=0.6, linestyle=(0, (4, 3)))
a1.text(180, 1.0, 'level with the eye', fontsize=8.5, color=INK2, va='bottom', ha='center')
a1.text(119, -3.5, 'hills of\nthe range', fontsize=8.5, color=INK2, ha='left', va='top'); a1.text(237, -3.5, 'hills of\nthe range', fontsize=8.5, color=INK2, ha='right', va='top')
a1.annotate('the plain, 70 km off', xy=(165, -33.4), xytext=(165, -25.5), fontsize=9, color=INK, ha='center', va='bottom', arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6))
a1.set_xlim(86, 274); a1.set_ylim(-41, TOP); a1.set_xticks([90, 135, 180, 225, 270]); a1.set_xticklabels(['east', 'south-east', 'south', 'south-west', 'west'], fontsize=8.6)
a1.get_xticklabels()[-1].set_ha('right'); a1.get_xticklabels()[0].set_ha('left'); a1.set_yticks([-40, -30, -20, -10, 0, 10]); a1.set_yticklabels(['40', '30', '20', '10', '0', ''])
a1.set_ylabel('minutes of arc\nbelow the level', fontsize=8.6); a1.set_title('The skyline from the hill\'s top', fontsize=10.5, loc='left', pad=5)
m = (az >= 112) & (az <= 242)
a2.fill_between(az[m], -d0[m], -d20[m], color=BLUE, alpha=0.20, linewidth=0)
a2.plot(az[m], -d13[m], color=BLUE, linewidth=1.6, solid_capstyle='round'); a2.axhline(-34.0, color=ORANGE, linewidth=1.3)
a2.set_xlim(108, 252); a2.set_ylim(-38.2, -26.5); a2.set_xticks([120, 150, 180, 210, 240]); a2.set_xticklabels(['', '30° east\nof south', 'south', '30° west\nof south', ''], fontsize=8.6)
a2.set_yticks([-38, -36, -34, -32, -30, -28]); a2.set_yticklabels(['38', '36', '34', '32', '30', '28']); a2.set_ylabel('minutes of arc\nbelow the level', fontsize=8.6)
a2.text(245, -33.75, 'al-Biruni: 34', fontsize=9, color=INK, va='bottom', ha='right')
a2.annotate('no bending of light', xy=(140, -36.15), xytext=(140, -37.55), fontsize=8.5, color=INK2, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6))
a2.annotate('the most bending of\nan ordinary day', xy=(140, -32.6), xytext=(140, -29.6), fontsize=8.5, color=INK2, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6))
a2.annotate('the standard\nbending', xy=(193, -33.95), xytext=(193, -31.2), fontsize=8.5, color=INK, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6))
far = [r for r in rows if 205 <= r['az'] <= 215 and r['ground'] > 260]; f = max(far, key=lambda r: -r['dip+0.13'])
a2.annotate('rock hills\n%d km off' % round(f['far'] / 1000), xy=(f['az'], -f['dip+0.13'] - 0.25), xytext=(226, -28.4), fontsize=8.5, color=INK2, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=INK2, linewidth=0.6))
a2.set_title('The plain\'s horizon, drawn large', fontsize=10.5, loc='left', pad=5)
fig.subplots_adjust(left=0.175, right=0.985, top=0.95, bottom=0.085, hspace=0.42)
n, size = save(fig, 'bi-horizon')
south = [r for r in rows if 150 <= r['az'] <= 210 and r['far'] > 30000 and r['ground'] < 260]
info['horizon'] = {'bytes': n, 'size': size, 'plain_whole_degrees': len(south), 'dip13_min': float(min(r['dip+0.13'] for r in south)), 'dip13_max': float(max(r['dip+0.13'] for r in south)),
                   'dip0_max': float(max(r['dip+0.00'] for r in south)), 'dip20_min': float(min(r['dip+0.20'] for r in south)), 'far_hill': {'az': f['az'], 'km': f['far'] / 1000, 'ground': f['ground'], 'dip13': f['dip+0.13']},
                   'east_end': float(-d13[0]), 'west_end': float(-d13[-1]), 'zoom': [112, 242], 'band': ['dip+0.00', 'dip+0.20'], 'line': 'dip+0.13'}

# ---------- 2. the map ----------
sys.path.insert(0, H('~/biruni/src')); import horizon as hz
G = hz.Tiles(); LA0, LA1, LO0, LO1 = 32.7065, 32.7400, 73.2020, 73.2520
a = G.t[(32, 73)]; i0, i1 = int(round((33 - LA1) * 3600)), int(round((33 - LA0) * 3600)); j0, j1 = int(round((LO0 - 73) * 3600)), int(round((LO1 - 73) * 3600)); z = a[i0:i1 + 1, j0:j1 + 1].astype(float)
dy, dx = hz.cellsize(32.72); X = (np.arange(z.shape[1]) * dx) / 1000.0; Y = ((z.shape[0] - 1 - np.arange(z.shape[0])) * dy) / 1000.0
xy = lambda lat, lon: ((lon - LO0) * 3600 * dx / 1000.0, (lat - LA0) * 3600 * dy / 1000.0)
LEV = [200, 250, 300, 350, 400, 450, 500, 550, 600, 650, 700, 750]
RAMP = ['#f3f1ea', '#ebe7db', '#e2dccb', '#d8cfb9', '#cdc1a6', '#c1b292', '#b4a27e', '#a6916b', '#977f59', '#876d48', '#765b38']          # one hue, light (low) to dark (high), eleven even steps of 50 m
fig, ax = plt.subplots(figsize=(4.0, 3.6), dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
cf = ax.contourf(X, Y, z, levels=LEV, colors=RAMP, extend='neither'); ax.contour(X, Y, z, levels=LEV, colors='#6b5a3a', linewidths=0.25, alpha=0.6)
WDP = (32 + 43 / 60 + 34.1764 / 3600, 73 + 13 / 60 + 42.0334 / 3600); EN = (32.728014, 73.235893)
box = dict(boxstyle='round,pad=0.12', facecolor=BG, edgecolor='none', alpha=0.80)
pts = [('the encyclopedia\'s\ncoordinates', EN, 'o', False, (0.1, 0.36), 'center'), ('the copy', WDP, 's', False, (-0.12, 0.17), 'right'),
       ('the fort\'s ridge, 462 m', (32.72694, 73.23000), '^', True, (0.14, -0.03), 'left'), ('554 m', (32.72111, 73.21889), '^', True, (-0.12, 0.1), 'right'), ('549 m', (32.72056, 73.22472), '^', True, (0.12, -0.2), 'left'),
       ('580 m', (32.73361, 73.20889), '^', False, (0.13, 0.05), 'left'), ('668 m', (32.72250, 73.24389), '^', False, (0.13, 0.0), 'left')]
for name, (la, lo), mk, filled, (ox, oy), ha in pts:
    x, y = xy(la, lo); ax.plot([x], [y], mk, markersize=6.2 if mk == '^' else 5.5, markerfacecolor=INK if filled else BG, markeredgecolor=INK, markeredgewidth=1.0)
    ax.text(x + ox, y + oy, name, fontsize=8.2, color=INK, ha=ha, va='center', bbox=box)
xh, yh = xy(32.7208, 73.2218); ax.text(xh, yh - 0.42, 'the hill', fontsize=8.6, color=INK, ha='center', va='center', bbox=box)
ax.text(X.max() / 2, 0.16, 'the plain of the Punjab begins', fontsize=8.6, color=INK, ha='center', va='bottom', bbox=box)
ax.plot([X.max() - 1.25, X.max() - 0.25], [0.55, 0.55], color=INK, linewidth=1.6, solid_capstyle='butt'); ax.text(X.max() - 0.75, 0.62, '1 km', fontsize=8.5, color=INK, ha='center', va='bottom')
ax.annotate('', xy=(0.28, Y.max() - 0.15), xytext=(0.28, Y.max() - 0.75), arrowprops=dict(arrowstyle='-|>', color=INK, linewidth=1.0)); ax.text(0.28, Y.max() - 0.85, 'north', fontsize=8.3, color=INK, ha='center', va='top')
ax.set_xlim(0, X.max()); ax.set_ylim(0, Y.max()); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('The fort\'s ridge and the hill south-west of it', fontsize=10.5, loc='left', pad=5)
cax = fig.add_axes([0.06, 0.075, 0.6, 0.028]); cb = fig.colorbar(cf, cax=cax, orientation='horizontal', ticks=[200, 300, 400, 500, 600, 700]); cb.ax.tick_params(labelsize=7.8, length=2, color=INK2); cb.outline.set_linewidth(0.4)
fig.text(0.685, 0.089, 'metres above the sea', fontsize=8, color=INK2, ha='left', va='center')
fig.subplots_adjust(left=0.01, right=0.99, top=0.93, bottom=0.13)
n, size = save(fig, 'bi-map')
info['map'] = {'bytes': n, 'size': size, 'box': [LA0, LA1, LO0, LO1], 'km': [float(X.max()), float(Y.max())], 'lowest': float(z.min()), 'highest': float(z.max()), 'levels': LEV,
               'at': {name.replace('\n', ' '): float(G.height(np.array([la]), np.array([lo]))[0]) for name, (la, lo), *_ in pts}}
json.dump(info, open(P + 'plots.json', 'w'), indent=1); print(json.dumps(info)[:1200])
