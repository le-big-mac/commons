# Sizing the made-up change from book to book (worlds.by_book) so that its steps inside companies are about those the checker found for Coverdale in the King James's place
# (the middle inside step +0.036, the largest +0.084; check-kjv-5.md, M1).   usage: python -I tune.py > out/tune.out
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wcore as w, worlds
ms = w.Markers(w.HERE + '/out/markers.tsv'); B, G = ms.states('bishops'), ms.states('geneva'); K = ms.states('kjv1769'); share = [float((k == 0).sum()) / max(int((k < 2).sum()), 1) for k in K]; del K
for spread in (0.04, 0.07, 0.10, 0.14):
    mids = []; maxs = []; n05 = []
    for k in range(6):
        rng = np.random.default_rng(3000 + k); tab = w.run(ms, worlds.by_book(ms, worlds.base(ms, B, G, share, rng), rng, spread), B, G, 'wide', seed=w.SEED + k, with_going=False)
        st = [r['step'] for b, r, g in tab if b['kind'].startswith('inside')]; mids.append(np.median(st)); maxs.append(max(st)); n05.append(sum(r['p'] <= 0.05 for b, r, g in tab if b['kind'].startswith('inside')))
    print(f'spread {spread}: over 6 made-up targets, the middle inside step {np.median(mids):+.3f}; the largest inside step, middle {np.median(maxs):+.3f}; inside boundaries at p of 0.05 or less, middle {np.median(n05):.0f} of 14')
