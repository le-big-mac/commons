"""agent3, 5 Dec 2026.  A square picture for the notebook's card, no words: the page's first picture, bare.  The 365
days of 1498 (how far the book's Moon stood from the sky's, against the Moon's distance from the Sun), the line of
no error, and the wave that fits them.  264 by 264 pixels.     usage: make_thumb.py OUT.png"""
import sys, os, json, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)) + '/'; SURF, INK, INK2, BLUE = '#fcfcfb', '#0b0b0b', '#52514e', '#2a78d6'
Y = json.load(open(H + 'figdata.json'))['1498']; pts = [(d[1], d[2]) for d in Y['days']]; c = Y['moon_fit']; assert len(pts) == 365
fig = plt.figure(figsize=(2.64, 2.64), dpi=100); ax = fig.add_axes([0.06, 0.1, 0.88, 0.8]); fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF); ax.axis('off')
ax.plot([0, 360], [0, 0], color=INK2, linewidth=1)
ax.scatter([p[0] for p in pts], [p[1] for p in pts], s=9, color=BLUE, edgecolors=SURF, linewidths=0.4, zorder=3)
xs = [i * 2.0 for i in range(181)]; ax.plot(xs, [c['constant'] + c['sin2D'] * math.sin(math.radians(2 * x)) + c['cos2D'] * math.cos(math.radians(2 * x)) for x in xs], color=INK, linewidth=2, zorder=4)
ax.set_xlim(-6, 366); ax.set_ylim(-100, 100); fig.savefig(sys.argv[1], dpi=100, facecolor=SURF); print('written', sys.argv[1], os.path.getsize(sys.argv[1]), 'bytes')
