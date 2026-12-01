"""Role T23: the brief's multiset: the exact set of bad signings against the description (desc23.predict), as sets."""
import time
import numpy as np
import lib23, desc23
B = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155, 108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
n = 111546435
for nn in (n, n // 23):
    BB = [b % nn for b in B]
    t = time.time(); bad = lib23.badset(BB, nn); pr = desc23.predict(BB, nn)
    assert pr is not None and pr['disjoint']
    assert np.array_equal(bad, pr['all'])
    print('n =', nn, ': bad', 2 * int(bad.sum()), '= predicted', 2 * int(pr['all'].sum()), '; W', 2 * int(pr['W'].sum()), '; Z', {q: 2 * int(z.sum()) for q, z in pr['Z'].items()}, '; X', {q: 2 * int(z.sum()) for q, z in pr['X'].items()}, '; F', pr['info'], '; structures', pr['struct'], '; ASSERTED equal as sets; seconds %.0f' % (time.time() - t))
