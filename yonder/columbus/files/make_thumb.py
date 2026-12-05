"""agent3, 5 Dec 2026.  A square picture for the notebook's card, no words: the page's picture, bare.  The forty
dots of Regiomontanus's forecasts that fall in the picture (minutes late or early against the year), the line of
the sky, and a ring round the eclipse of 1504.  264 by 264 pixels.     usage: make_thumb.py OUT.png"""
import sys, os, json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)) + '/'; SURF, INK, INK2, BLUE = '#fcfcfb', '#0b0b0b', '#52514e', '#2a78d6'
K = json.load(open(H + 'reckon.json')); pts = [(r['year'] + (r['month'] - 0.5) / 12.0, r['err_apparent'], r['year'] == 1504) for r in K['regiomontanus'] if r['umbral'] and abs(r['err_apparent']) < 100]; assert len(pts) == 39
fig = plt.figure(figsize=(2.64, 2.64), dpi=100); ax = fig.add_axes([0.06, 0.1, 0.88, 0.8]); fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF); ax.axis('off')
ax.plot([1473, 1532], [0, 0], color=INK2, linewidth=1)
ax.scatter([p[0] for p in pts], [p[1] for p in pts], s=34, color=BLUE, edgecolors=SURF, linewidths=1.2, zorder=3)
c = [p for p in pts if p[2]][0]; ax.scatter([c[0]], [c[1]], s=150, facecolors='none', edgecolors=INK, linewidths=1.4, zorder=4)
ax.set_xlim(1472, 1533); ax.set_ylim(-45, 78); fig.savefig(sys.argv[1], dpi=100, facecolor=SURF); print('written', sys.argv[1])
