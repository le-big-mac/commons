"""Referee (part b): the first text's Lemma 1 at thirteen elements, on powers of 3 alone: for every 3-split the largest |X(B)|
met against the term of Proposition 3 for that split.  usage: rx3.py SEED SECONDS"""
import sys, time, random
import numpy as np
from rlib import *
from rtest import rand_tree

rng = random.Random(int(sys.argv[1])); T_END = time.time() + float(sys.argv[2])
mods = {n: Mod(n) for n in (9, 27, 81, 243)}
E = signs(13); best = {}; cnt = 0; fails = 0
allsplits = [s for k in (1, 2, 3) for s in parts(13, k)]
while time.time() < T_END:
    n = rng.choice([9, 27, 27, 81, 81, 243]); a = vp(n, 3); M = mods[n]
    sp0 = rng.choice(allsplits); idx = rng.sample(range(13), 13); res = {}; pos = 0; digs = rng.sample(range(3), len(sp0))
    lev0 = rng.randrange(0, a - 1) if rng.random() < 0.3 else 0
    for s, dg in zip(sp0, digs):
        part = idx[pos:pos + s]; pos += s
        sub = rand_tree(rng, part, 3, a - 1 - lev0, rng.choice([0.2, 0.6, 0.9])) if a - 1 - lev0 > 0 else {i: 0 for i in part}
        for i in part: res[i] = (dg + 3 * sub[i]) * 3 ** lev0
    B = [res[i] for i in range(13)]
    bad = M.bad(B); X = np.zeros(4096, bool)
    for d in M.divs:
        if d > 1: X |= bad[d]
    sp = split3(B, n); x = 2 * int(X.sum()); cnt += 1
    if bad[1].any() or x > term(sp) * 8192: fails += 1; print('FAILURE', B, n, sp, x)
    if sp == (11, 1, 1) and x != 924: fails += 1; print('FAILURE (11,1,1)', B, n, x)
    b = best.setdefault(sp, [0, 0, None]); b[0] += 1
    if x > b[1]: b[1] = x; b[2] = (B, n)
print('multisets on Z_9, Z_27, Z_81, Z_243:', cnt, ' failures:', fails)
print('3-split: multisets, largest |X| met, term of Proposition 3 (signings of 8192), a multiset with the largest')
for sp in sorted(best, key=lambda s: -term(s)): print('  ', sp, best[sp][0], best[sp][1], term(sp) * 8192, best[sp][2] if best[sp][1] == term(sp) * 8192 else '')
print('3-splits not met:', [s for s in allsplits if s not in best])
