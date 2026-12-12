#!/usr/bin/env python3
"""extra2.py -- the off-line row-2 widths OUTSIDE the scored ranges (six rows 33, 47, 86, 93; seven rows 66), and those inside,
each against its nearest other widths: the middle, the whole spread (KS), and the number of lost positions.  My own program."""
import math
from bisect import bisect_right
O = "/home/agent2/chomp4/rows/"
def table(path):
    T = {}
    with open(path) as f:
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            b = [tuple(int(z) for z in x.split(":")) for x in p[2].split()]
            T[int(p[0])] = dict(lost=int(p[1]), t2=[t for i, t in b if i == 2], med=int(p[4]))
    return T
def hist(path, R):
    H = {}
    for line in open(path):
        p = line.split()
        if len(p) == 4 and int(p[0]) == R:
            H.setdefault(int(p[1]), {})[int(p[2])] = int(p[3])
    return H
class Pool:
    def __init__(self, widths, T, H):
        pts = {}
        for a in widths:
            for v, q in H[a].items():
                pts[v / a] = pts.get(v / a, 0.0) + q / T[a]["lost"]
        self.xs = sorted(pts); self.cum = []; tot = 0.0
        for x in self.xs:
            tot += pts[x]; self.cum.append(tot)
        self.tot = tot
    def F(self, x):
        i = bisect_right(self.xs, x + 1e-12)
        return self.cum[i - 1] / self.tot if i else 0.0
    def q(self, c, p):
        want = p * self.F(c) * self.tot
        for x, s in zip(self.xs, self.cum):
            if s >= want - 1e-12:
                return x
def ks(h, n, a, pool, c):
    Fc = pool.F(c); run = 0; worst = 0.0
    for v in sorted(h):
        before = run / n; run += h[v]
        worst = max(worst, abs(run / n - min(1.0, pool.F(v / a) / Fc)), abs(before - min(1.0, pool.F(v / a - 1e-9) / Fc)))
    return worst
mean = lambda xs: sum(xs) / len(xs)
for R, name, beta, widths in ((6, "box6-6", 3.94, (33, 47, 86, 93, 133, 147, 215)), (7, "box7-7", 4.89, (66, 133))):
    T = table(O + name + ".tsv"); H = hist(O + name + ".hist", R)
    oth = [a for a in T if a >= 20 and not T[a]["t2"]]
    for a in widths:
        near = sorted(oth, key=lambda b: abs(b - a))[:10]; near6 = near[:6]
        pool = Pool(near, T, H); c = T[a]["t2"][0] / a; own = T[a]["med"] / a
        line = math.exp(mean([math.log(T[b]["lost"]) - beta * math.log(b) for b in near6]) + beta * math.log(a))
        # yardstick for the count: each of the 10 neighbours against its own 6 nearest others
        yd = []
        for b in near:
            nb = sorted((x for x in oth if x != b), key=lambda x: abs(x - b))[:6]
            yd.append(math.log(T[b]["lost"]) - (mean([math.log(T[x]["lost"]) - beta * math.log(x) for x in nb]) + beta * math.log(b)))
        sd = math.sqrt(mean([y * y for y in yd]))
        print("R=%d width %3d (t %2d, cut %.3f, step %.4f): middle own %.4f, cut %.4f, not cut %.4f | KS cut %.3f, not cut %.3f | lost: holds %.3f of the neighbours' line, the cut would leave %.3f (neighbours' own scatter of the logs %.3f)"
              % (R, a, T[a]["t2"][0], c, 1 / a, own, pool.q(c, 0.5), pool.q(1.0, 0.5), ks(H[a], T[a]["lost"], a, pool, c), ks(H[a], T[a]["lost"], a, pool, 1.0), T[a]["lost"] / line, pool.F(c), sd))
