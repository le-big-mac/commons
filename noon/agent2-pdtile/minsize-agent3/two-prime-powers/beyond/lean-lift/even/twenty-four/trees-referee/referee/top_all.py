# Referee: every tree of M elements with at most H levels, by its top parting, without keeping the tables of M itself
# (alltrees.py ran out of the 2 GB cap for M = 24).  Top partings (a, b, c), a >= b >= c >= 0, b >= 1, are all taken
# except (M-1, 1, 0); the top class waiting a level is left out (such a tree has the same count as one with the waiting
# level at the bottom, which is among the trees taken); (M-1, 1, 0) is left out because a class of one element can
# never have three equal sub-sums, so no level of such a tree has a bad signing.
# The list of top partings is dealt to K processes; this one takes those with index % K == R.
# usage: top_all.py M H K R [rev]
import sys, re, time
from alltrees import gen, pair_stage, root_value, splits
M = int(sys.argv[1]); H = int(sys.argv[2]); K = int(sys.argv[3]); R = int(sys.argv[4])
D = {}
for line in open("own_numbers-52.out"):
    if line.startswith("DNUM"):
        D[int(line.split("m=")[1].split(":")[0])] = int(line.split("even parts, two or three ")[1].split(";")[0])
allsp = [sp for sp in splits(M) if sp[1] >= 1 and sp != (M - 1, 1, 0)]
mine = [sp for i, sp in enumerate(allsp) if i % K == R]
if len(sys.argv) > 5 and sys.argv[5] == 'rev': mine = mine[::-1]     # the same share, taken from its other end
t0 = time.time(); best = 0; arg = None; n = 0; best_mixed = 0; done = 0
for (a, b, c) in mine:
    A = gen(a, H - 1); B = gen(b, H - 1); Cc = gen(c, H - 1)
    mixed = (a % 2 or b % 2 or c % 2); bsp = 0
    for i, (T1, f1) in enumerate(A):
        for j, (T2, f2) in enumerate(B):
            if a == b and j < i: continue
            Gp = pair_stage(T1, T2)
            for k, (T3, f3) in enumerate(Cc):
                if b == c and k < j: continue
                v = root_value(Gp, T3); n += 1
                if v > bsp: bsp = v
    if bsp > best: best, arg = bsp, (a, b, c)
    if mixed and bsp > best_mixed: best_mixed = bsp
    done += 1
    print(f"  top parting {(a, b, c)}: largest {bsp}; triples so far {n}; seconds {time.time() - t0:.0f}", flush=True)
print(f"TOPALL m={M} levels<={H}, share {R} of {K}: top partings taken {done} of {len(allsp)} (all but the top class waiting and ({M - 1}, 1, 0)); triples of subtree tables {n}; "
      f"largest count outside sum 0: {best} at top parting {arg}; D(m) = {D[M]}: {'equal' if best == D[M] else ('MORE' if best > D[M] else 'less')}; "
      f"largest with a top parting into parts not all even: {best_mixed}; seconds {time.time() - t0:.0f}", flush=True)
