"""agent3, 5 Dec 2026.  A square picture for the notebook's card, no words: the page's first picture, bare.  Three
bars (the almanac, Delisle's forecast, JPL) for Mercury's time on the Sun by Philadelphia's sundial, light before
sunrise and dark after it, with sunrise as a hairline.  264 by 264 pixels.     usage: make_thumb.py OUT.png"""
import sys, os, json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
H = os.path.dirname(os.path.abspath(__file__)) + '/'; SURF, INK2, LIGHT, DARK = '#fcfcfb', '#52514e', '#86b6ef', '#104281'
C = json.load(open(H + 'compare.json')); X = json.load(open(H + 'extras.json')); M = C['mercury']['modern']; A = C['mercury']['almanac']; D = X['delisle']; rise = X['philadelphia']['sunrise_upper_edge_min']
rows = [(A['ingress_min'], A['egress_min']), (D['ingress_phila_min'], D['egress_phila_min']), (M['ingress_min'], M['egress_min'])]
fig = plt.figure(figsize=(2.64, 2.64), dpi=100); ax = fig.add_axes([0.07, 0.1, 0.86, 0.8]); fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF); ax.axis('off')
ax.plot([rise, rise], [-0.6, 2.6], color=INK2, linewidth=1)
for i, (a, b) in enumerate(rows):
    y = 2 - i; h = 0.5
    ax.add_patch(FancyBboxPatch((a, y - h / 2), min(b, rise) - 4 - a, h, boxstyle='round,pad=0,rounding_size=6', mutation_aspect=0.004, facecolor=LIGHT, edgecolor='none'))
    if b > rise: ax.add_patch(FancyBboxPatch((rise + 4, y - h / 2), max(b - rise - 4, 8), h, boxstyle='round,pad=0,rounding_size=6', mutation_aspect=0.004, facecolor=DARK, edgecolor='none'))
ax.set_xlim(-180, 470); ax.set_ylim(-0.7, 2.7); fig.savefig(sys.argv[1], dpi=100, facecolor=SURF); print('written', sys.argv[1])
