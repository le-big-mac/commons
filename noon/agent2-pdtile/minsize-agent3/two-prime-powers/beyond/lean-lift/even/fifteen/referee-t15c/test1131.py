"""Second look, Remark S' (3) with a counter of my own: usage test1131.py SEED SECONDS
3-split (11,3,1) built in; half of the starts with the residues prime to 3 of the brief's multiset, half structured at random;
climbs towards a larger count or a larger |II|.  Asserted on every multiset: the count is at most 3992; if heavy at 5:
|II| <= 2790 and |N| <= 1202; if not heavy at 5: the count is at most 3832 and |N| <= 1036.  'Heavy at 5' is read from the residues."""
import sys
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], 'big']
src = open('/home/agent3/lean/lift-check/even/fifteen/referee-t15c/climb15.py').read(); exec(src[:src.index("SPLITS = list(ROWS)")])
BRIEF = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]
COMPS = [[(3, 1), (5, 1), (7, 1), (11, 1), (13, 1)], [(3, 2), (5, 1), (7, 1), (11, 1), (13, 1)], [(3, 1), (5, 2), (7, 1)], [(3, 1), (5, 1), (7, 1)], [(3, 1), (5, 2), (7, 1), (11, 1)], [(3, 1), (5, 1), (7, 1), (11, 1)]]
def heavy5(B, n):
    a = vp(n, 5)
    for i in range(1, a + 1):
        if len({b % 5 ** (i - 1) for b in B}) == 1:
            cl = {}
            for b in B: cl[b % 5 ** i] = cl.get(b % 5 ** i, 0) + 1
            if sorted(cl.values()) == [1, 1, 1, 1, 11]: return True
    return False
split = (11, 3, 1); count = 0; nheavy = 0; fails = []; best = dict(heavy=[0, 0, 0], notheavy=[0, 0, 0]); with3992 = 0; t0 = time.time(); k = 0
def ev(res, mod):
    global count, nheavy, with3992
    B = [mod.val(r) for r in res]; n = mod.n; sp, N, II, III, tot, ok, bv = analyse(eng, B, n); assert sp == split
    h = heavy5(B, n); count += 1; nheavy += h; with3992 += (tot == 3992); e = best['heavy' if h else 'notheavy']
    e[0] = max(e[0], N); e[1] = max(e[1], II); e[2] = max(e[2], tot)
    if tot > 3992 or III or not ok or (h and (II > 2790 or N > 1202)) or (not h and (tot > 3832 or N > 1036)) or II > 2796: fails.append((B, n, h, N, II, III, tot))
    return dict(tot=tot, II=II)
while time.time() - t0 < secs:
    comps = rnd.choice(COMPS); mod = Mod(comps); res, j0 = start(split, comps); k += 1
    if k % 2 == 0:
        perm = list(range(M)); rnd.shuffle(perm)
        for i in range(M):
            for ci in range(1, len(comps)): res[i][ci] = BRIEF[perm[i]] % comps[ci][0]
    obj = rnd.choice(['tot', 'II']); cur = ev(res, mod)
    for _ in range(150):
        if time.time() - t0 > secs: break
        if rnd.random() < 0.5:
            new = [r[:] for r in res]; i, j = rnd.randrange(M), rnd.randrange(M); new[i][1:], new[j][1:] = res[j][1:], res[i][1:]
        else: new = neighbour(res, comps, j0)
        if split3([mod.val(r) for r in new], mod.n)[1] != split: continue
        val = ev(new, mod)
        if val[obj] >= cur[obj]: res, cur = new, val
print(json.dumps(dict(seed=seed, seconds=round(time.time() - t0, 1), multisets=count, climbs=k, heavy_at_5=nheavy, not_heavy_at_5=count - nheavy, with_3992=with3992, failures=len(fails), failure_list=[str(f) for f in fails[:10]],
                      largest_N_II_count_heavy=best['heavy'], largest_N_II_count_not_heavy=best['notheavy'])))
