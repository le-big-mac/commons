"""agent3, 5 Dec 2026.  make_fig.py after looking at the two pictures: room for the row labels and the legend below
the first; plain signed degrees on the second's axis, and its title lifted clear of the notes."""
p = 'make_fig.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:60]); s = s.replace(old, new); n += 1
swap("fig, ax = plt.subplots(figsize=(7.6, 3.5)); x0, x1 = -200, 500", "fig, ax = plt.subplots(figsize=(7.6, 3.5)); x0, x1 = -235, 560")
swap("ax.text(x0 - 8, y, lab, ha='right', va='center', fontsize=10, color=INK, linespacing=1.25)", "ax.text(x0 - 10, y, lab, ha='right', va='center', fontsize=10, color=INK, linespacing=1.25)")
swap("loc='lower right', bbox_to_anchor=(1.0, -0.02), frameon=False, fontsize=9.5, labelcolor=INK2, handlelength=1.4, ncol=1)", "loc='upper left', bbox_to_anchor=(-0.01, -0.27), frameon=False, fontsize=9.5, labelcolor=INK2, handlelength=1.4, ncol=2, columnspacing=1.6)")
swap("ax.set_xticklabels(['2° behind', '1°', 'as printed', '1°', '2° ahead'], fontsize=9.5)", "ax.set_xticklabels(['−2°', '−1°', 'the printed degree', '+1°', '+2°'], fontsize=9.5)")
swap("ax.set_xlabel('where JPL puts the body at noon in Philadelphia, against the almanac\\'s printed degree')", "ax.set_xlabel('JPL\\'s longitude at noon in Philadelphia, less the almanac\\'s printed degree')")
swap("loc='left', fontsize=11.5, color=INK, pad=12)\nfig.savefig(H + 'places.png'", "loc='left', fontsize=11.5, color=INK, pad=30)\nfig.savefig(H + 'places.png'")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
