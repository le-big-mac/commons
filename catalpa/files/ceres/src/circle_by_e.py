#!/usr/bin/env python3
# The best circle's December miss on the made-up planets like the path, by the planet's eccentricity (a reader asked: the eccentricity I remember
# for Ceres is about 0.08; does a circle miss by less there?). From the dry runs' tables; nothing is fitted here.
import numpy as np, os
tot = [0, 0]
for fn in ('dry-like-400-s2-n1.tsv', 'dry-like-200-s3-nt.tsv', 'dry-like-200-s4-n2.tsv', 'dry-like-96-s1-n1.tsv'):
    R = np.loadtxt(os.path.expanduser('~/ceres/out/') + fn, skiprows=1); e = R[:, 3]; c = R[:, 16]; print(fn)
    for lo, hi in ((0.0, 0.05), (0.04, 0.12), (0.12, 0.25), (0.0, 0.25)):
        m = (e >= lo) & (e < hi); print(f'   eccentricity {lo:.2f} to {hi:.2f}: {int(m.sum())} planets; circle beyond 3 deg: {int((c[m] > 3).sum())}; middle miss {np.median(c[m]):.2f} deg')
        if (lo, hi) == (0.04, 0.12): tot[0] += int((c[m] > 3).sum()); tot[1] += int(m.sum())
print(f'eccentricity 0.04 to 0.12, the four sets together: circle beyond 3 deg in {tot[0]} of {tot[1]}')
