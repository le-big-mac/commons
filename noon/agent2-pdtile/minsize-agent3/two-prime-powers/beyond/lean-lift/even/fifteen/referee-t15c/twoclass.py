"""Referee's remark, tested: for a 3-split with two classes every signing of II is in N (both slices are 0, so the whole
sum vanishes at y).  usage twoclass.py SEED SECONDS small|big ; structured random multisets and short climbs towards a larger |II|."""
import sys
src = open('/home/agent3/lean/lift-check/even/fifteen/referee-t15c/climb15.py').read(); exec(src[:src.index("SPLITS = list(ROWS)")])
TWO = [s for s in ROWS if len(s) == 2 and s[1] >= 2]; count = 0; withII = 0; bad = 0; maxII = {s: 0 for s in TWO}; maxun = {s: 0 for s in TWO}; t0 = time.time(); k = 0
def ev(res, mod, split):
    global count, withII, bad
    B = [mod.val(r) for r in res]; n = mod.n; bv = eng.allbad(B, n); j0, sp, parts = split3(B, n); assert sp == split
    N = np.zeros(eng.H, bool); II = np.zeros(eng.H, bool); III = np.zeros(eng.H, bool)
    for d, v in bv.items():
        j = vp(d, 3)
        if j == 0: N |= v
        elif j == j0: II |= v
        elif j > j0: III |= v
    count += 1; withII += int(II.any())
    if (II & ~N).any(): bad += 1; print('II not inside N:', B, n)
    c = 2 * int(II.sum()); maxII[split] = max(maxII[split], c); maxun[split] = max(maxun[split], 2 * int((N | III).sum()))
    return c
while time.time() - t0 < secs:
    split = TWO[k % len(TWO)]; k += 1; comps = rnd.choice(BIG if mode == 'big' else SMALL); mod = Mod(comps); res, j0 = start(split, comps); cur = ev(res, mod, split)
    for _ in range(40):
        new = neighbour(res, comps, j0); c = ev(new, mod, split)
        if c >= cur: res, cur = new, c
print(json.dumps(dict(seed=seed, mode=mode, seconds=round(time.time() - t0, 1), multisets=count, with_II_nonempty=withII, II_not_inside_N=bad, largest_II={str(s): v for s, v in maxII.items()}, largest_N_union_III={str(s): v for s, v in maxun.items()})))
