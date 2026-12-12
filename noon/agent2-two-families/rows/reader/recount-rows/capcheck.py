#!/usr/bin/env python3
"""capcheck.py -- "one spread, cut at the width's own cap", looked at by my own program.

Reads only the owner's tables and counts (box6-R.tsv/.hist, box7-7.tsv/.hist).
 A. the text's figures again (1,000 bins, each other width's counts divided by a^(R-2)).
 B. how close is close: the step of a middle (1/a), a flat guess, the scatter of the
    other widths about their own common spread.
 C. is it fair: the spread taken from the other HALF of the range, and from the 10
    nearest other widths, instead of from all of the same range.
 D. the one look: the WHOLE spread below the cap, not its middle: quarter points,
    the 90-in-100 point, the largest gap between the two cumulative curves (KS), and
    the share of positions with an empty last row; with the same for every other
    width against the pool of the remaining other widths, as the yardstick.
 E. the number of lost positions: a cut should also take away that share of them.
"""
import sys, math
from bisect import bisect_right

O = "/home/agent2/chomp4/rows/"
SPEC = {3: ("box6-3", 100, 250), 4: ("box6-4", 100, 250), 5: ("box6-5", 100, 250),
        6: ("box6-6", 100, 250), 7: ("box7-7", 70, 140)}


def table(path):
    T = {}
    with open(path) as f:
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            bites = [tuple(int(z) for z in b.split(":")) for b in p[2].split()]
            T[int(p[0])] = dict(lost=int(p[1]), bites=bites, t2=[t for i, t in bites if i == 2], mx=int(p[3]), med=int(p[4]), z=int(p[5]))
    return T


def hist(path, R):
    H = {}
    with open(path) as f:
        for line in f:
            p = line.split()
            if len(p) == 4 and p[0].isdigit() and int(p[0]) == R:
                H.setdefault(int(p[1]), {})[int(p[2])] = int(p[3])
    return H


def quantile_own(h, n, a, p):
    """the share v/a at which the width's own cumulative count first reaches p*n"""
    run = 0
    for v in sorted(h):
        run += h[v]
        if run >= p * n:
            return v / a
    return max(h) / a


class Pool:
    """a pooled spread of shares: every width in it weighs alike (its counts divided by its number of lost positions)"""

    def __init__(self, widths, T, H):
        pts = {}
        for a in widths:
            n = T[a]["lost"]
            for v, q in H[a].items():
                x = v / a
                pts[x] = pts.get(x, 0.0) + q / n
        self.xs = sorted(pts)
        tot = 0.0
        self.cum = []
        for x in self.xs:
            tot += pts[x]
            self.cum.append(tot)
        self.tot = tot

    def F(self, x):
        """share of the pool at or below x"""
        i = bisect_right(self.xs, x + 1e-12)
        return (self.cum[i - 1] / self.tot) if i else 0.0

    def quantile_cut(self, c, p):
        """the share at which the pool, cut off above c, first reaches p"""
        top = self.F(c) * self.tot
        want = p * top
        lo, hi = 0, len(self.xs) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if self.cum[mid] >= want - 1e-12:
                hi = mid
            else:
                lo = mid + 1
        return self.xs[lo]


def ks(h, n, a, pool, c):
    """largest gap between the width's own cumulative curve and the pool cut at c (looked at at the width's own lengths, both sides of each step)"""
    Fc = pool.F(c)
    run = 0
    worst = 0.0
    for v in sorted(h):
        before = run / n
        run += h[v]
        after = run / n
        x = v / a
        g_at = min(1.0, pool.F(x) / Fc)
        g_before = min(1.0, pool.F(x - 1e-9) / Fc)
        worst = max(worst, abs(after - g_at), abs(before - g_before))
    return worst


def owner_style(T, H, R, oth, two, NB=1000):
    S = [0.0] * (NB + 1)
    for a in oth:
        for v, q in H[a].items():
            S[min(NB, v * NB // a)] += q / a ** (R - 2)

    def cm(c):
        k = min(NB, int(c * NB + 1e-9))
        tot = sum(S[:k + 1])
        s = 0.0
        for i in range(k + 1):
            s += S[i]
            if s >= tot / 2:
                return (i + 0.5) / NB
    return {a: cm(T[a]["t2"][0] / a) for a in two}, cm(1.0)


def mean(xs):
    xs = list(xs)
    return sum(xs) / len(xs)


for R, (name, LO, HI) in SPEC.items():
    T = table(O + name + ".tsv")
    H = hist(O + name + ".hist", R)
    ws = list(range(LO, HI + 1))
    two = [a for a in ws if T[a]["t2"]]
    oth = [a for a in ws if not T[a]["t2"]]
    mid = lambda a: T[a]["med"] / a
    cap = lambda a: T[a]["t2"][0] / a
    slope = sorted(cap(a) for a in two)[len(two) // 2]
    on = [a for a in two if cap(a) <= 1.2 * slope]
    off = [a for a in two if a not in on]
    print("=" * 100)
    print("R=%d, widths %d to %d: %d row-2 widths (%d on the line, off it: %s), %d others" % (R, LO, HI, len(two), len(on), off, len(oth)))

    # A
    pred, whole = owner_style(T, H, R, oth, two)
    err = {a: abs(pred[a] - mid(a)) for a in two}
    worst = max(two, key=lambda a: err[a])
    print("A. as in the text (1,000 bins): apart by %.4f on average, at most %.4f (width %d: cut %.3f, cut spread %.4f, own %.4f); whole spread's middle %.4f"
          % (mean(err.values()), err[worst], worst, cap(worst), pred[worst], mid(worst), whole))
    for a in off:
        print("      off the line: width %d, cut at %.4f: the cut spread's middle %.4f, its own %.4f (apart %.4f); the whole spread's middle %.4f (apart %.4f); the on-line widths' mean middle %.4f (apart %.4f)"
              % (a, cap(a), pred[a], mid(a), abs(pred[a] - mid(a)), whole, abs(whole - mid(a)), mean(mid(b) for b in on), abs(mean(mid(b) for b in on) - mid(a))))

    # B
    flat = mean(mid(a) for a in on)
    print("B. how close is close.  The step of a middle (1/a) at the row-2 widths: %.4f to %.4f, mean %.4f; half a step on average %.4f"
          % (min(1 / a for a in two), max(1 / a for a in two), mean(1 / a for a in two), mean(0.5 / a for a in two)))
    print("      on-line widths only: the cut spread is apart from the own middle by %.4f on average; ONE FLAT GUESS (the mean of their own middles, %.4f) by %.4f on average, at most %.4f"
          % (mean(err[a] for a in on), flat, mean(abs(flat - mid(a)) for a in on), max(abs(flat - mid(a)) for a in on)))
    # leave-one-out flat guess
    loo = [abs(mean(mid(b) for b in on if b != a) - mid(a)) for a in on]
    print("      the flat guess made without the width itself: apart by %.4f on average, at most %.4f" % (mean(loo), max(loo)))
    # the scatter of the others about their own spread
    eo = [abs(whole - mid(a)) for a in oth]
    print("      the OTHER widths against the whole spread's middle (%.4f), nothing cut: apart by %.4f on average, at most %.4f (width %d, own %.4f)"
          % (whole, mean(eo), max(eo), max(oth, key=lambda a: abs(whole - mid(a))), mid(max(oth, key=lambda a: abs(whole - mid(a))))))
    # drift with the width
    third = (HI - LO + 1) // 3
    parts = [(LO, LO + third - 1), (LO + third, LO + 2 * third - 1), (LO + 2 * third, HI)]
    print("      drift: mean middle by thirds of the range: " + "; ".join(
        "%d-%d: on-line %.4f (%d), others %.4f (%d)" % (p, q, mean([mid(a) for a in on if p <= a <= q] or [float('nan')]), sum(1 for a in on if p <= a <= q),
                                                         mean(mid(a) for a in oth if p <= a <= q), sum(1 for a in oth if p <= a <= q)) for p, q in parts))

    # C: unbinned pools; other half; nearest 10
    pool_all = Pool(oth, T, H)
    half = (LO + HI) // 2
    pool_lo = Pool([a for a in oth if a <= half], T, H)
    pool_hi = Pool([a for a in oth if a > half], T, H)
    e_all, e_cross, e_near = {}, {}, {}
    for a in two:
        c = cap(a)
        e_all[a] = pool_all.quantile_cut(c, 0.5) - mid(a)
        e_cross[a] = (pool_hi if a <= half else pool_lo).quantile_cut(c, 0.5) - mid(a)
        near = sorted(oth, key=lambda b: abs(b - a))[:10]
        e_near[a] = Pool(near, T, H).quantile_cut(c, 0.5) - mid(a)
    for nm, e in (("all others of the range, widths weighing alike, no bins", e_all), ("others of the OTHER half of the range", e_cross), ("the 10 nearest others", e_near)):
        print("C. spread from %s: apart by %.4f on average (on-line %.4f), at most %.4f (width %d); mean signed %.4f; off-line: %s"
              % (nm, mean(abs(x) for x in e.values()), mean(abs(e[a]) for a in on), max(abs(x) for x in e.values()), max(e, key=lambda a: abs(e[a])), mean(e.values()),
                 ", ".join("%d: %+.4f" % (a, e[a]) for a in off) or "none"))

    # D: the whole shape
    def shape(a, pool, c):
        h, n = H[a], T[a]["lost"]
        own = [quantile_own(h, n, a, p) for p in (0.25, 0.5, 0.75, 0.9)]
        prd = [pool.quantile_cut(c, p) for p in (0.25, 0.5, 0.75, 0.9)]
        z_own = h.get(0, 0) / n
        z_prd = pool.F(0.0) / pool.F(c)
        return own, prd, ks(h, n, a, pool, c), z_own, z_prd
    rows2 = {a: shape(a, pool_all, cap(a)) for a in two}
    rowso = {a: shape(a, Pool([b for b in oth if b != a], T, H), 1.0) for a in oth}
    def summ(rows, keys):
        d = [[abs(rows[a][0][i] - rows[a][1][i]) for a in keys] for i in range(4)]
        sg = [[rows[a][0][i] - rows[a][1][i] for a in keys] for i in range(4)]
        return ("quarter %.4f (signed %+.4f), middle %.4f (%+.4f), three quarters %.4f (%+.4f), nine tenths %.4f (%+.4f); KS mean %.4f, largest %.4f (width %d); empty last row: own %.4f against %.4f foretold (ratio %.3f)"
                % (mean(d[0]), mean(sg[0]), mean(d[1]), mean(sg[1]), mean(d[2]), mean(sg[2]), mean(d[3]), mean(sg[3]),
                   mean(rows[a][2] for a in keys), max(rows[a][2] for a in keys), max(keys, key=lambda a: rows[a][2]),
                   mean(rows[a][3] for a in keys), mean(rows[a][4] for a in keys), mean(rows[a][3] / rows[a][4] for a in keys)))
    print("D. the whole spread below the cap (own minus foretold; means of the absolute gaps, in shares of the width)")
    if on:
        print("      on-line row-2 widths, against all others cut at t/a : " + summ(rows2, on))
    print("      YARDSTICK: each other width, against the remaining others, nothing cut: " + summ(rowso, oth))
    for a in off:
        own, prd, k, zo, zp = rows2[a]
        print("      off-line width %d (cut %.4f): own quarter/middle/three quarters/nine tenths %.4f %.4f %.4f %.4f; foretold %.4f %.4f %.4f %.4f; KS %.4f; empty last row %.4f against %.4f"
              % (a, cap(a), own[0], own[1], own[2], own[3], prd[0], prd[1], prd[2], prd[3], k, zo, zp))
        # the same width against the pool NOT cut (the plain upper band)
        own, prd, k, zo, zp = shape(a, pool_all, 1.0)
        print("                 the same width against the others NOT cut: foretold %.4f %.4f %.4f %.4f; KS %.4f; empty last row %.4f against %.4f"
              % (prd[0], prd[1], prd[2], prd[3], k, zo, zp))

    # E: numbers of lost positions
    xs = [math.log(a) for a in oth]; ys = [math.log(T[a]["lost"]) for a in oth]
    mx, my = mean(xs), mean(ys)
    beta = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    alpha = my - beta * mx
    res = lambda a: T[a]["lost"] / math.exp(alpha + beta * math.log(a))
    kept = {a: pool_all.F(cap(a)) for a in two}
    sd = math.sqrt(mean((math.log(res(a))) ** 2 for a in oth))
    print("E. the number of lost positions: the others follow width^%.2f (scatter of the logs %.3f).  Against that line: on-line row-2 widths hold %.3f of it on average (%.3f to %.3f); a cut would leave %.3f of the spread on average"
          % (beta, sd, mean(res(a) for a in on) if on else float('nan'), min(res(a) for a in on) if on else float('nan'), max(res(a) for a in on) if on else float('nan'), mean(kept[a] for a in on) if on else float('nan')))
    for a in off:
        print("      off-line width %d: holds %.3f of the others' line; a cut at %.4f would leave %.3f" % (a, res(a), cap(a), kept[a]))
