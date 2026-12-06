# Counts I had seen when the grid sheet was written: how many usable outlines lie within 30 degrees of north-south, by how long they are for their width.
# No direction inside that family is printed, and none is set beside a square's direction.   seen.py > seen.out
import sys, os, csv
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); import ostat, score_orient as so
seen = set(); R = []
for c in so.COUNTRIES:
    for r in csv.DictReader(open(D + f'out/axes/{c}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if ostat.use(r) and r['id'] not in seen: seen.add(r['id']); R.append((float(r['az_w']), float(r['az_m']), float(r['elong'])))
A = np.array(R); az, azm, el = A[:, 0], A[:, 1], A[:, 2]; nfam = (az < 30) | (az >= 150); d = np.abs(((az - azm + 90) % 180) - 90)
print(f'usable outlines {len(az)}; within 30 degrees of north-south {int(nfam.sum())}; within 30 degrees of east {int(((az >= 60) & (az < 120)).sum())}')
for lo, hi in ((1.3, 1.6), (1.6, 2.0), (2.0, 2.5), (2.5, 99)): print(f'   {lo} to {hi} times as long as wide: all {int(((el >= lo) & (el < hi)).sum())}; north-south {int((nfam & (el >= lo) & (el < hi)).sum())}; share of the class that lies north-south {np.mean(nfam[(el >= lo) & (el < hi)]):.3f}')
print(f'   north-south and twice as long as wide or more: {int((nfam & (el >= 2.0)).sum())}; under 1.6: {int((nfam & (el < 1.6)).sum())}; the two axis measures within 15 degrees: all {np.mean(d <= 15):.3f}, north-south {np.mean(d[nfam] <= 15):.3f}')
