#!/usr/bin/env python3
"""extra.py -- further looks for the second look (my own program; reads only the owner's tables and counts).
 1. every row-2 bite that lies off its line, in the WHOLE of each table (from 30 columns on), not only the scored widths
 2. six rows: the off-line widths below the scored range (33, 47, 93): does "cut at its own cap" hold there, with the
    spread taken from the 10 nearest other widths?
 3. THE ONE LOOK: the number of lost positions.  If the last row is merely cut, a row-2 width must be short of the other
    widths' line by just the share that the others have above its cap.  Local line: the 6 nearest other widths.
 4. the share above the cut when the cut is the line's own (off-line bites left out); the small boxes of the sheet
"""
import math
from bisect import bisect_right

O = "/home/agent2/chomp4/rows/"
SPEC = {3: ("box6-3", 100, 250), 4: ("box6-4", 100, 250), 5: ("box6-5", 100, 250), 6: ("box6-6", 100, 250), 7: ("box7-7", 70, 140)}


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


class Pool:
    def __init__(self, widths, T, H):
        pts = {}
        for a in widths:
            n = T[a]["lost"]
            for v, q in H[a].items():
                pts[v / a] = pts.get(v / a, 0.0) + q / n
        self.xs = sorted(pts)
        tot = 0.0
        self.cum = []
        for x in self.xs:
            tot += pts[x]
            self.cum.append(tot)
        self.tot = tot

    def F(self, x):
        i = bisect_right(self.xs, x + 1e-12)
        return (self.cum[i - 1] / self.tot) if i else 0.0

    def q(self, c, p):
        want = p * self.F(c) * self.tot
        for x, s in zip(self.xs, self.cum):
            if s >= want - 1e-12:
                return x


def ks(h, n, a, pool, c):
    Fc = pool.F(c)
    run = 0
    worst = 0.0
    for v in sorted(h):
        before = run / n
        run += h[v]
        worst = max(worst, abs(run / n - min(1.0, pool.F(v / a) / Fc)), abs(before - min(1.0, pool.F(v / a - 1e-9) / Fc)))
    return worst


def mean(xs):
    xs = list(xs)
    return sum(xs) / len(xs)


TAB = {R: table(O + s[0] + ".tsv") for R, s in SPEC.items()}
HIS = {R: hist(O + s[0] + ".hist", R) for R, s in SPEC.items()}

print("1. row-2 bites off the line in the whole of each table (widths from 30 on; off = t/a more than 1.2 times, or less than 1/1.2 of, the middle t/a of the scored widths)")
OFF = {}
for R, (name, LO, HI) in SPEC.items():
    T = TAB[R]
    two = [a for a in range(LO, HI + 1) if T[a]["t2"]]
    slope = sorted(T[a]["t2"][0] / a for a in two)[len(two) // 2]
    allw = [a for a in T if a >= 30 and T[a]["t2"]]
    off = [a for a in allw if T[a]["t2"][0] / a > 1.2 * slope or T[a]["t2"][0] / a < slope / 1.2]
    OFF[R] = off
    print("   R=%d: row-2 widths from 30 on: %d; the middle t/a of the scored widths %.4f; t/a over all of them %.4f to %.4f; off the line: %s"
          % (R, len(allw), slope, min(T[a]["t2"][0] / a for a in allw), max(T[a]["t2"][0] / a for a in allw),
             ", ".join("%d (t %d, %.3f; middle %.4f; bites %s)" % (a, T[a]["t2"][0], T[a]["t2"][0] / a, T[a]["med"] / a, " ".join("%d:%d" % b for b in T[a]["bites"])) for a in off) or "none"))

print()
print("2. six rows, the off-line widths, each against the 10 nearest widths without a row-2 bite (cut at its own t/a, and not cut)")
R = 6
T, H = TAB[R], HIS[R]
oth_all = [a for a in T if a >= 20 and not T[a]["t2"]]
for a in OFF[6]:
    near = sorted(oth_all, key=lambda b: abs(b - a))[:10]
    pool = Pool(near, T, H)
    c = T[a]["t2"][0] / a
    own = T[a]["med"] / a
    # yardstick: each of the 10 against the other 9
    yk = [ks(H[b], T[b]["lost"], b, Pool([x for x in near if x != b], T, H), 1.0) for b in near]
    ym = [abs(T[b]["med"] / b - Pool([x for x in near if x != b], T, H).q(1.0, 0.5)) for b in near]
    print("   width %d (t %d, cut %.3f; step of its middle %.4f): own middle %.4f; cut spread %.4f (apart %.4f); not cut %.4f (apart %.4f); KS cut %.4f, not cut %.4f; the 10 neighbours (%d to %d) among themselves: middle apart %.4f on average (most %.4f), KS %.4f on average (most %.4f)"
          % (a, T[a]["t2"][0], c, 1 / a, own, pool.q(c, 0.5), abs(pool.q(c, 0.5) - own), pool.q(1.0, 0.5), abs(pool.q(1.0, 0.5) - own),
             ks(H[a], T[a]["lost"], a, pool, c), ks(H[a], T[a]["lost"], a, pool, 1.0), min(near), max(near), mean(ym), max(ym), mean(yk), max(yk)))

print()
print("3. THE ONE LOOK: the number of lost positions against the line of the 6 nearest other widths")
for R, (name, LO, HI) in SPEC.items():
    T, H = TAB[R], HIS[R]
    ws = range(LO, HI + 1)
    two = [a for a in ws if T[a]["t2"]]
    oth = [a for a in ws if not T[a]["t2"]]
    slope = sorted(T[a]["t2"][0] / a for a in two)[len(two) // 2]
    on = [a for a in two if T[a]["t2"][0] / a <= 1.2 * slope]
    off = [a for a in two if a not in on]
    xs = [math.log(a) for a in oth]; ys = [math.log(T[a]["lost"]) for a in oth]
    mx, my = mean(xs), mean(ys)
    beta = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)

    def local_ratio(a, pool_widths):
        near = sorted((b for b in pool_widths if b != a), key=lambda b: abs(b - a))[:6]
        base = mean(math.log(T[b]["lost"]) - beta * math.log(b) for b in near)
        return T[a]["lost"] / math.exp(base + beta * math.log(a))

    def kept(a):
        near = sorted(oth, key=lambda b: abs(b - a))[:10]
        return Pool(near, T, H).F(T[a]["t2"][0] / a)
    yard = [math.log(local_ratio(a, oth)) for a in oth]
    sd = math.sqrt(mean(x * x for x in yard))
    r_on = {a: local_ratio(a, oth) for a in on}
    k_on = {a: kept(a) for a in on}
    dif = [math.log(r_on[a] / k_on[a]) for a in on]
    # correlation of held and foretold over all row-2 widths
    allr = {a: local_ratio(a, oth) for a in two}; allk = {a: kept(a) for a in two}
    mr, mk = mean(allr.values()), mean(allk.values())
    num = sum((allr[a] - mr) * (allk[a] - mk) for a in two)
    den = math.sqrt(sum((allr[a] - mr) ** 2 for a in two) * sum((allk[a] - mk) ** 2 for a in two))
    print("   R=%d (others follow width^%.2f; an OTHER width against its 6 nearest others: scatter of the logs %.3f)" % (R, beta, sd))
    print("      on-line row-2 widths (%d): hold %.3f of the local line on average (%.3f to %.3f); the cut would leave %.3f (%.3f to %.3f); held over foretold: mean of the logs %+.3f, scatter %.3f"
          % (len(on), mean(r_on.values()), min(r_on.values()), max(r_on.values()), mean(k_on.values()), min(k_on.values()), max(k_on.values()), mean(dif), math.sqrt(mean((x - mean(dif)) ** 2 for x in dif))))
    for a in off:
        print("      off-line width %d: holds %.3f of the local line; the cut at %.3f would leave %.3f; not cut: 1.000; (in scatters of the yardstick: %.1f from the cut, %.1f from not cut)"
              % (a, allr[a], T[a]["t2"][0] / a, allk[a], math.log(allr[a] / allk[a]) / sd, math.log(allr[a]) / sd))
    print("      all %d row-2 widths: held and foretold go together with a correlation of %.2f" % (len(two), num / den if den else float("nan")))

print()
print("4. the share above the cut when the cut is the line's own")
for R, (name, LO, HI) in SPEC.items():
    T, H = TAB[R], HIS[R]
    ws = range(LO, HI + 1)
    two = [a for a in ws if T[a]["t2"]]
    oth = [a for a in ws if not T[a]["t2"]]
    slope = sorted(T[a]["t2"][0] / a for a in two)[len(two) // 2]
    on = [a for a in two if T[a]["t2"][0] / a <= 1.2 * slope]
    for label, grp in (("all row-2 widths", two), ("on-line only", on)):
        s = mean(T[a]["t2"][0] / a for a in grp)
        sh = mean(sum(q for v, q in H[a].items() if v > int(s * a)) / T[a]["lost"] for a in oth)
        print("   R=%d %-16s: cut %.4f, times rows %.3f, of 100 above it at the others %.1f" % (R, label, s, s * R, 100 * sh))
for R, lo, hi in ((6, 30, 60), (7, 25, 45)):
    T, H = TAB[R], HIS[R]
    two = [a for a in range(lo, hi + 1) if T[a]["t2"]]; oth = [a for a in range(lo, hi + 1) if not T[a]["t2"]]
    s = mean(T[a]["t2"][0] / a for a in two)
    sh = mean(sum(q for v, q in H[a].items() if v > int(s * a)) / T[a]["lost"] for a in oth)
    print("   the sheet's small box R=%d widths %d-%d: cut %.4f; of 100 above it at the others %.1f" % (R, lo, hi, s, 100 * sh))
