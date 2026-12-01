# Referee: the two small-case statements of Step B, on every tree (by tables of exact counts, alltrees.py):
#  (1) x = 6, 8, 10; X parts first into a, b odd and c even.  At every later level: of the signings of X that are balanced
#      there, half have sum 0 in X and a quarter each sum +6 and -6; and their number g is at most G(x) = 4, 12, 40.
#  (2) "2|R| - |R_0| <= P" for a rest of ONE and of TWO classes of even size (R: signings of the rest balanced at one
#      level, R_0: those of sum 0, P the product of C0 over the classes).
# usage: stepb_small.py H
import sys, math
from alltrees import gen, splits, pair_stage, third_stage
H = int(sys.argv[1])
def c0(s): return math.comb(s, s // 2) if s % 2 == 0 else 0

# (1)
G = {6: 4, 8: 12, 10: 40}
for x in (6, 8, 10, 12, 14, 16):
    n = 0; bad_shape = 0; gmax = 0; outmax = 0; shapes = {}
    for (a, b, c) in splits(x):
        if not (a % 2 or b % 2 or c % 2): continue
        if (a, b, c) == (x, 0, 0): continue
        A = gen(a, H - 1); B = gen(b, H - 1); Cc = gen(c, H - 1)
        for i, (T1, f1) in enumerate(A):
            for j, (T2, f2) in enumerate(B):
                if a == b and j < i: continue
                Gp = pair_stage(T1, T2)
                for k, (T3, f3) in enumerate(Cc):
                    if b == c and k < j: continue
                    F = third_stage(Gp, T3, 1 << (H - 1))
                    for bit in range(H):
                        dist = {}
                        for (s, mask), cnt in F.items():
                            if (mask >> bit) & 1: dist[s] = dist.get(s, 0) + cnt
                        g = sum(dist.values())
                        if g == 0: continue
                        n += 1
                        gmax = max(gmax, g)
                        ok = (set(dist) == {-6, 0, 6} and dist[0] == 2 * dist[6] == 2 * dist[-6])
                        if not ok:
                            bad_shape += 1
                            key = tuple(sorted(dist.items()))
                            if len(shapes) < 3: shapes[key] = (a, b, c)
                    outside = sum(cnt for (s, mask), cnt in F.items() if s != 0 and mask != 0)
                    outmax = max(outmax, outside)
    print(f"SMALLX x={x} levels<={H}: (tree, level) with balanced signings after a first parting into parts not all even: {n}; "
          f"largest g {gmax}{' (G = %d)' % G[x] if x in G else ''}; not of the shape (quarter -6, half 0, quarter +6): {bad_shape}"
          f"{'; e.g. ' + str(shapes) if shapes else ''}; largest count outside sum 0 of such a tree: {outmax}", flush=True)

# (2)
def level_dists(x, h):
    """distinct (R as a dict sum -> number) over the trees of x elements and the levels"""
    out = set()
    for (T, fl) in gen(x, h):
        for bit in range(h):
            dist = {}
            for (s, mask), cnt in T.items():
                if (mask >> bit) & 1: dist[s] = dist.get(s, 0) + cnt
            if dist: out.add(tuple(sorted(dist.items())))
    return [dict(t) for t in out]
LD = {x: level_dists(x, H) for x in (2, 4, 6, 8, 10)}
for x in LD:
    bad = sum(1 for d in LD[x] if 2 * sum(d.values()) - d.get(0, 0) > c0(x))
    worst = max(2 * sum(d.values()) - d.get(0, 0) for d in LD[x])
    print(f"REST one class x={x} levels<={H}: distinct distributions {len(LD[x])}; 2|R|-|R_0| > C0(x) in {bad}; largest 2|R|-|R_0| = {worst}, C0(x) = {c0(x)}")
for x1 in LD:
    for x2 in LD:
        if x2 > x1: continue
        bad = 0; worst = 0
        for d1 in LD[x1]:
            r1 = sum(d1.values())
            for d2 in LD[x2]:
                r = r1 * sum(d2.values())
                r0 = sum(v * d2.get(-s, 0) for s, v in d1.items())
                w = 2 * r - r0
                if w > worst: worst = w
                if w > c0(x1) * c0(x2): bad += 1
        print(f"REST two classes {x1}, {x2} levels<={H}: pairs {len(LD[x1]) * len(LD[x2])}; 2|R|-|R_0| > P in {bad}; largest {worst}, P = {c0(x1) * c0(x2)}")
