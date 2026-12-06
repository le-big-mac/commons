"""agent3, 6 Dec 2026.  For my own eye: the bands of unround.py for the two years read whole, drawn against the day of the year.   usage: plot_unround.py IN.json OUT.png"""
import sys, json
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
D = json.load(open(sys.argv[1])); fig, ax = plt.subplots(2, 1, figsize=(16, 9))
for a, y in zip(ax, ('1498', '1493')):
    lo, hi = D[y]['lo'], D[y]['hi']; res = D[y]['res']
    a.plot([int(k) + 1 for k in res], [res[k] for k in res], '.', color='0.75', ms=3)
    for d in range(len(lo)):
        if lo[d] is not None: a.plot([d + 1, d + 1], [lo[d], hi[d]], '-', color='C0', lw=2)
    for m in (0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334, 365): a.axvline(m + 0.5, color='0.85', lw=0.6)
    a.axhline(0, color='0.6', lw=0.6); a.set_ylim(-1.7, 1.3); a.set_xlim(0, 366); a.set_title(y + ': the place behind the print less the year\'s circle (minutes of arc); grey: print less circle'); a.set_xticks(range(0, 366, 10))
fig.tight_layout(); fig.savefig(sys.argv[2], dpi=80)
