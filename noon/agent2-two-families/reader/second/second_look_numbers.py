#!/usr/bin/env python3
"""Second look, part (d): the figures of the write-up and the page, recomputed from MY OWN tables
(four.tsv, four-cut.tsv, three.tsv, my histogram files, my plain-search lists, my dump of whole
three-row levels) and held against numbers.json, the page's words and the paper's own figures.

usage (run with -I): second_look_numbers.py
Prints one line per group and every figure that does not come out the same.
"""
import json
import math
import re
import numpy as np

ME = "/home/agent2/chomp4-check/"
ST = "/home/agent2/chomp4/"

held = {}
bad = []


def hold(group, name, mine, theirs):
    held[group] = held.get(group, 0) + 1
    if str(mine) != str(theirs):
        bad.append((group, name, mine, theirs))


def num(n):
    return "{:,}".format(n)


def mean(v):
    return sum(v) / len(v)


def slope(pairs):  # slope of a on t, least squares, pairs (a, t)
    n = len(pairs); st = sum(t for a, t in pairs); sa = sum(a for a, t in pairs)
    stt = sum(t * t for a, t in pairs); sta = sum(t * a for a, t in pairs)
    return (n * sta - st * sa) / (n * stt - st * st)


def sd(v):
    m = mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))


# ---------------------------------------------------------------- my tables
F = {}
for line in open(ME + "four.tsv").read().split("\n")[1:]:
    if line:
        f = line.split("\t")
        a = int(f[0])
        bites = [tuple(map(int, x.split(","))) for x in f[2].split()]
        F[a] = dict(lost=int(f[1]), bites=bites, max_d=int(f[3]), med_d=int(f[4]), med_c=int(f[5]), med_b=int(f[6]))
C = {}
for line in open(ME + "four-cut.tsv").read().split("\n")[1:]:
    if line:
        v = list(map(int, line.split("\t")))
        C[v[0]] = dict(q=v[4], below=v[5], md=v[6], mc=v[7], mb=v[8])
T3 = {}
for line in open(ME + "three.tsv").read().split("\n")[1:]:
    if line:
        f = line.split("\t")
        a = int(f[0])
        bites = [tuple(map(int, x.split(","))) for x in f[2].split()]
        T3[a] = dict(lost=int(f[1]), bites=bites, max_c=int(f[3]), med_c=int(f[4]), med_b=int(f[5]))
A4, A3 = max(F), max(T3)
# level 1: the bar (1,1,1,1) has the bite (2,1), which my table leaves empty as the brief asked
row = lambda a: F[a]["bites"][0][0] if a >= 2 else 2
t = lambda a: F[a]["bites"][0][1] - 1 if a >= 2 else 0
m = lambda a: F[a]["med_d"] / a
row3 = lambda a: T3[a]["bites"][0][0] if a >= 2 else 2
t3 = lambda a: T3[a]["bites"][0][1] - 1 if a >= 2 else 0
N1 = A4 + 1
hd = np.memmap(ME + "four-6000.hd.u16", dtype=np.uint16, mode="r", shape=(N1, N1))
hblo = np.memmap(ME + "four-6000.hblo.u16", dtype=np.uint16, mode="r", shape=(N1, N1))
hbhi = np.memmap(ME + "four-6000.hbhi.u16", dtype=np.uint16, mode="r", shape=(N1, N1))

J = json.load(open(ST + "numbers.json"))
N, T = J["N"], J["T"]


def cells(table):
    out = []
    for line in table.split("\n"):
        if line.startswith("|") and not line.startswith("|---"):
            out.append([c.strip() for c in line.strip().strip("|").split("|")])
    return out[1:]


# ---------------------------------------------------------------- single figures
g = "single figures of numbers.json"
hold(g, "TOTAL4", num(sum(F[a]["lost"] for a in F)), N["TOTAL4"])
hold(g, "TOTAL3", num(sum(T3[a]["lost"] for a in T3)), N["TOTAL3"])
hold(g, "GARG_TOTAL", num(sum(F[a]["lost"] for a in range(1, 3001))), N["GARG_TOTAL"])
hold(g, "GARG_500", num(sum(F[a]["lost"] for a in range(1, 501))), N["GARG_500"])
lev = range(200, A4 + 1)
hold(g, "LEV_ALL", num(len(lev)), N["LEV_ALL"])
hold(g, "LEV_GARG", num(len(range(200, 3001))), N["LEV_GARG"])
hold(g, "LEV_BEYOND", num(len(range(3001, 6001))), N["LEV_BEYOND"])
hold(g, "disagreements 200..6000", sum(1 for a in lev if (F[a]["med_d"] * 100 <= 21 * a) != (row(a) == 2)), 0)
hi = max((m(a), a) for a in lev if row(a) == 2); lo = min((m(a), a) for a in lev if row(a) != 2)
hold(g, "HI_LOW", "%.4f" % hi[0], N["HI_LOW"]); hold(g, "HI_LOW_AT", str(hi[1]), N["HI_LOW_AT"])
hold(g, "LO_HIGH", "%.4f" % lo[0], N["LO_HIGH"]); hold(g, "LO_HIGH_AT", str(lo[1]), N["LO_HIGH_AT"])
badl = [a for a in range(4, 200) if (F[a]["med_d"] * 100 <= 21 * a) != (row(a) == 2)]
hold(g, "RULE_BELOW_BAD", {10: "ten"}.get(len(badl), str(len(badl))), N["RULE_BELOW_BAD"])
hold(g, "RULE_LAST_BAD", str(badl[-1]), N["RULE_LAST_BAD"]); hold(g, "RULE_FROM", str(badl[-1] + 1), N["RULE_FROM"])
r2 = [a for a in range(2, A4 + 1) if row(a) == 2]
hold(g, "CAP_N", num(len(r2)), N["CAP_N"])
hold(g, "cap holds at all", sum(1 for a in r2 if F[a]["max_d"] == t(a)), len(r2))
ts = sorted(t(a) for a in r2)
hold(g, "T2_MAX", num(ts[-1]), N["T2_MAX"]); hold(g, "every t once", ts == list(range(1, ts[-1] + 1)), True)
r2b = [a for a in range(4, A4 + 1) if row(a) == 2]
hold(g, "T2_FALLS", str(sum(1 for x, y in zip(r2b, r2b[1:]) if t(y) < t(x))), N["T2_FALLS"])
oth = [F[a]["max_d"] / a for a in lev if row(a) != 2]
hold(g, "MAXD_LO", "%.3f" % min(oth), N["MAXD_LO"]); hold(g, "MAXD_HI", "%.3f" % max(oth), N["MAXD_HI"]); hold(g, "MAXD_OTHER", "%.2f" % mean(oth), N["MAXD_OTHER"])
r4 = [a for a in lev if row(a) == 4]
hold(g, "ROW4_N", num(len(r4)), N["ROW4_N"]); hold(g, "ROW4_OWN", str(sum(1 for a in r4 if F[a]["max_d"] == t(a))), N["ROW4_OWN"])
hold(g, "row 3 never", sum(1 for a in lev if row(a) == 3 and F[a]["max_d"] == t(a)), 0)
hold(g, "BARS4", num(len(range(4, A4 + 1))), N["BARS4"])
hold(g, "bars 4..6000 with other than one bite", sum(1 for a in range(4, A4 + 1) if len(F[a]["bites"]) != 1), 0)
for k, key in ((2, "SH2"), (3, "SH3"), (4, "SH4")):
    v = 100 * sum(1 for a in range(4, A4 + 1) if row(a) == k) / len(range(4, A4 + 1))
    hold(g, key, "%.1f" % (math.floor(v * 10) / 10) if key == "SH4" else "%.1f" % v, N[key])
P2 = [(a, t(a)) for a in range(500, A4 + 1) if row(a) == 2]
hold(g, "T2_SHARE", "%.3f" % (1 / slope(P2)), N["T2_SHARE"])
dq = [t(a) - C[a]["q"] for a in lev if row(a) == 2]
hold(g, "CUT_T_BELOW", str(-min(dq)), N["CUT_T_BELOW"]); hold(g, "CUT_T_ABOVE", str(max(dq)), N["CUT_T_ABOVE"])
m3v = [m(a) for a in lev if row(a) == 3]; m4v = [m(a) for a in lev if row(a) == 4]
hold(g, "M34_3", "%.5f" % mean(m3v), N["M34_3"]); hold(g, "M34_4", "%.5f" % mean(m4v), N["M34_4"])
dif = [mean([m(a) for a in range(lo_, lo_ + 1000) if row(a) == 4]) - mean([m(a) for a in range(lo_, lo_ + 1000) if row(a) == 3]) for lo_ in (1001, 2001, 3001, 4001, 5001)]
hold(g, "M34_DLO", "%.5f" % min(dif), N["M34_DLO"]); hold(g, "M34_DHI", "%.5f" % max(dif), N["M34_DHI"])
hold(g, "HIGH_D_LIST", ", ".join("%.4f" % mean([m(a) for a in range(lo_, lo_ + 1000) if row(a) != 2]) for lo_ in (1001, 2001, 3001, 4001, 5001)), N["HIGH_D_LIST"])
# the smallest second row
minb = {}
for a in lev:
    h = np.asarray(hblo[a, :a + 1], dtype=np.int64) + np.asarray(hbhi[a, :a + 1], dtype=np.int64)
    minb[a] = int(np.flatnonzero(h)[0])
v = [minb[a] / a for a in lev]
hold(g, "MINB_LO", "%.3f" % min(v), N["MINB_LO"]); hold(g, "MINB_HI", "%.3f" % max(v), N["MINB_HI"])
k2 = [a for a in lev if row(a) == 2]
hold(g, "MINB_N", num(len(k2)), N["MINB_N"]); hold(g, "MINB_EQ", num(sum(1 for a in k2 if minb[a] == t(a))), N["MINB_EQ"])
# neighbouring pairs
dd = []
for a in range(1001, 6001):
    if row(a) != 2:
        continue
    nb = [x for x in (a - 1, a + 1) if x <= 6000 and row(x) != 2]
    if nb:
        x = nb[0]; dd.append(F[a]["med_d"] / a - C[x]["md"] / x)
hold(g, "PAIRS_N", num(len(dd)), N["PAIRS_N"]); hold(g, "PAIRS_MEAN", "%.5f" % abs(mean(dd)), N["PAIRS_MEAN"]); hold(g, "PAIRS_SD", "%.5f" % sd(dd), N["PAIRS_SD"])
oo = [C[a]["md"] / a - C[a + 1]["md"] / (a + 1) for a in range(1001, 6000) if row(a) != 2 and row(a + 1) != 2]
hold(g, "PAIRS_SD_SAME", "%.5f" % sd(oo), N["PAIRS_SD_SAME"])
# the tie with three rows
hold(g, "d = 0 slice is the three-row level, 1..6000", sum(1 for a in range(1, A4 + 1) if int(hd[a, 0]) != T3[a]["lost"]), 0)
ko = [a for a in lev if row(a) != 2]
hold(g, "TIE_2", "%.1f" % (100 * sum(1 for a in k2 if row3(a) == 2) / len(k2)), N["TIE_2"]); hold(g, "TIE_O", "%.1f" % (100 * sum(1 for a in ko if row3(a) == 2) / len(ko)), N["TIE_O"])
# the wandering
for k, klo, khi, fmt in ((2, "W2_LO", "W2_HI", "%.4f"), (3, "W3_LO", "W3_HI", "%.4f"), (4, "W4_LO", "W4_HI", "%.2f")):
    vv = [1 / slope([(a, t(a)) for a in range(lo_, (lo_ + 499 if lo_ + 500 < 6000 else 6000) + 1) if row(a) == k]) for lo_ in range(500, 6000, 500)]
    hold(g, klo, fmt % min(vv), N[klo]); hold(g, khi, fmt % max(vv), N[khi])
hold(g, "R3_LOC_LO", N["W3_LO"], N["R3_LOC_LO"]); hold(g, "R3_LOC_HI", N["W3_HI"], N["R3_LOC_HI"])
# three rows
l3 = range(2000, A3 + 1)
hold(g, "M3_HI2", "%.4f" % max(T3[a]["med_c"] / a for a in l3 if row3(a) == 2), N["M3_HI2"])
hold(g, "M3_LO3", "%.4f" % min(T3[a]["med_c"] / a for a in l3 if row3(a) == 3), N["M3_LO3"])
s = range(35001, 50001)
hold(g, "M3_LOW", "%.5f" % mean([T3[a]["med_c"] / a for a in s if row3(a) == 2]), N["M3_LOW"]); hold(g, "M3_HIGH", "%.5f" % mean([T3[a]["med_c"] / a for a in s if row3(a) == 3]), N["M3_HIGH"])
hold(g, "N3_LOW", "%.5f" % mean([T3[a]["lost"] / a for a in s if row3(a) == 2]), N["N3_LOW"]); hold(g, "N3_HIGH", "%.5f" % mean([T3[a]["lost"] / a for a in s if row3(a) == 3]), N["N3_HIGH"])
# plain search to 26
p = [tuple(map(int, l.split())) for l in open(ME + "p4-130.lost.tsv")]
hold(g, "BRUTE_N", str(sum(1 for x in p if x[0] <= 26)), N["BRUTE_N"])
hold(g, "BARS4_OLD (bars 4..1500)", num(len(range(4, 1501))), N["BARS4_OLD"]); hold(g, "BARS3_OLD (bars 3..1500)", num(len(range(3, 1501))), N["BARS3_OLD"])

# ---------------------------------------------------------------- the tables
g = "table FAMILIES (5.1)"
rows = cells(T["FAMILIES"])
for r, (lo_, hi_) in zip(rows, ((200, 999), (1000, 1999), (2000, 2999), (3000, 3999), (4000, 4999), (5000, 6000))):
    two = [m(a) for a in range(lo_, hi_ + 1) if row(a) == 2]; o = [m(a) for a in range(lo_, hi_ + 1) if row(a) != 2]
    hold(g, "%d row-2 n" % lo_, str(len(two)), r[1]); hold(g, "%d row-2 range" % lo_, "%.4f, %.4f (%.4f)" % (min(two), max(two), mean(two)), r[2])
    hold(g, "%d other n" % lo_, str(len(o)), r[3]); hold(g, "%d other range" % lo_, "%.4f, %.4f (%.4f)" % (min(o), max(o), mean(o)), r[4])
g = "table CUT (5.2)"
rows = cells(T["CUT"]); ab = []; wn = 0; wm = 0
for r, lo_ in zip(rows, (1001, 2001, 3001, 4001, 5001)):
    high = [a for a in range(lo_, lo_ + 1000) if row(a) != 2]; low = [a for a in range(lo_, lo_ + 1000) if row(a) == 2]
    nh = mean([C[a]["below"] / a / a for a in high]); nl = mean([F[a]["lost"] / a / a for a in low]); wn = max(wn, abs(nh / nl - 1))
    dh, ch, bh = [mean([C[a][k] / a for a in high]) for k in ("md", "mc", "mb")]; dl, cl, bl = [mean([F[a][k] / a for a in low]) for k in ("med_d", "med_c", "med_b")]
    wm = max(wm, abs(dh - dl), abs(ch - cl), abs(bh - bl)); sh = mean([1 - C[a]["below"] / F[a]["lost"] for a in high]); ab.append(sh)
    hold(g, "%d above" % lo_, "%.1f" % (100 * sh), r[1])
    for x, y, nm in zip(("%.5f, %.4f, %.4f, %.4f" % (nh, dh, ch, bh)).split(", "), r[2].split(", "), "n d c b".split()):
        hold(g, "%d HIGH under %s" % (lo_, nm), x, y)
    for x, y, nm in zip(("%.5f, %.4f, %.4f, %.4f" % (nl, dl, cl, bl)).split(", "), r[3].split(", "), "n d c b".split()):
        hold(g, "%d LOW %s" % (lo_, nm), x, y)
hold(g, "CUT_N_PARTS", "%d" % math.ceil(10000 * wn), N["CUT_N_PARTS"]); hold(g, "CUT_MID", "%.4f" % (math.ceil(wm * 10000) / 10000), N["CUT_MID"])
hold(g, "ABOVE_LO", "%.1f" % (100 * min(ab)), N["ABOVE_LO"]); hold(g, "ABOVE_HI", "%.1f" % (100 * max(ab)), N["ABOVE_HI"])
g = "table LIMITS (5.5)"
rows = cells(T["LIMITS"])
for r, lo_ in zip(rows, (1001, 2001, 3001, 4001, 5001)):
    high = [a for a in range(lo_, lo_ + 1000) if row(a) != 2]; low = [a for a in range(lo_, lo_ + 1000) if row(a) == 2]
    for x, y, nm in zip(("%.4f, %.4f, %.4f" % tuple(mean([F[a][k] / a for a in high]) for k in ("med_d", "med_c", "med_b"))).split(", "), r[1].split(", "), "dcb"):
        hold(g, "%d HIGH %s" % (lo_, nm), x, y)
    for x, y, nm in zip(("%.4f, %.4f, %.4f" % tuple(mean([F[a][k] / a for a in low]) for k in ("med_d", "med_c", "med_b"))).split(", "), r[2].split(", "), "dcb"):
        hold(g, "%d LOW %s" % (lo_, nm), x, y)
    hold(g, "%d share HIGH" % lo_, "%.1f" % (100 * len(high) / 1000), r[3])
g = "table TRACKS (5.4)"
rows = cells(T["TRACKS"])
for r, lo_ in zip(rows, range(500, 6000, 500)):
    hi_ = lo_ + 499 if lo_ + 500 < 6000 else 6000
    for k in (2, 3, 4):
        pts = [(a, t(a)) for a in range(lo_, hi_ + 1) if row(a) == k]
        x = "%.1f, %.4f" % (100 * len(pts) / (hi_ - lo_ + 1), 1 / slope(pts))
        for xx, yy, nm in zip(x.split(", "), r[k - 1].split(", "), ("share", "t/a")):
            hold(g, "%d row %d %s" % (lo_, k, nm), xx, yy)
g = "table SHAPE (5.2), twenty bins"
rows = cells(T["SHAPE"])
dens200 = {2: np.zeros(200), 3: np.zeros(200), 4: np.zeros(200)}; nk = {2: 0, 3: 0, 4: 0}
for a in range(5001, 6001):
    h = np.asarray(hd[a, :a + 1], dtype=np.float64)
    b = (200 * np.arange(a + 1)) // a
    ok = b < 200
    dens200[row(a)] += np.bincount(b[ok], weights=h[ok], minlength=200) / a / a; nk[row(a)] += 1
for k in dens200:
    dens200[k] /= nk[k]
for kk, r in enumerate(rows):
    for f, k in enumerate((2, 3, 4)):
        hold(g, "bin %d kind %d" % (kk, k), "%.3f" % (1000 * dens200[k][10 * kk:10 * kk + 10].sum()), r[f + 1])
worst = 0
for k in range(43):
    v = [dens200[f][2 * k:2 * k + 2].sum() for f in (2, 3, 4)]; worst = max(worst, (max(v) - min(v)) / min(v))
hold(g, "SHAPE_MAXDIFF", "%.1f" % (math.ceil(1000 * worst) / 10), N["SHAPE_MAXDIFF"])
g = "table THREE (5.3)"
rows = cells(T["THREE"])
for r, (lo_, hi_) in zip(rows, ((2000, 5000), (5001, 10000), (10001, 20000), (20001, 35000), (35001, 50000))):
    two = [a for a in range(lo_, hi_ + 1) if row3(a) == 2]; three = [a for a in range(lo_, hi_ + 1) if row3(a) == 3]
    hold(g, "%d share" % lo_, "%.2f" % (100 * len(two) / (hi_ - lo_ + 1)), r[1])
    for grp, cm, cn in ((two, 2, 3), (three, 4, 5)):
        mm = [T3[a]["med_c"] / a for a in grp]
        hold(g, "%d middles" % lo_, "%.5f (%.4f, %.4f)" % (mean(mm), min(mm), max(mm)), r[cm])
        hold(g, "%d lost/a" % lo_, "%.5f" % mean([T3[a]["lost"] / a for a in grp]), r[cn])

# ---------------------------------------------------------------- the two score print-outs
g = "sheet 1, the values printed in its fifteen lines"
s1 = T["SCORE1"]
def find(pat, s):
    mm = re.search(pat, s)
    return mm.group(1) if mm else "NOT FOUND"
hold(g, "1", str(sum(F[a]["lost"] for a in range(1, 3001))), find(r"at most 3000: (\d+) \(", s1))
hold(g, "2", str(sum(1 for a in range(1501, 3001) if len(F[a]["bites"]) != 1)), find(r"1501 to 3000 columns with other than one winning first bite: (\d+)", s1))
l1 = range(200, 3001)
hold(g, "3", "%d of %d" % (sum(1 for a in l1 if (F[a]["med_d"] * 100 <= 21 * a) != (row(a) == 2)), len(l1)), find(r"do not go together: (\d+ of \d+)\n 4", s1))
o1 = [a for a in l1 if row(a) != 2]
hold(g, "5", "%d of %d; the smallest largest-d over a among them all: %.4f" % (sum(1 for a in o1 if F[a]["max_d"] <= 0.46 * a), len(o1), min(F[a]["max_d"] / a for a in o1)), find(r"at most 0.46 a: (.*?)  \[", s1))
rng = ((200, 500), (500, 1000), (1000, 1500), (1500, 2000), (2000, 2500), (2500, 3000))
hold(g, "6", "; ".join("[%d,%d) %.4f %.4f" % (x, y, min(m(a) for a in range(x, y) if row(a) != 2), max(m(a) for a in range(x, y) if row(a) == 2)) for x, y in rng), find(r"range by range: (\[200,500\).*?); the largest distance from the paper's table", s1))
hold(g, "7", ", ".join("%.1f" % (100 * sum(1 for a in range(x, y) if row(a) != 2) / (y - x)) for x, y in rng), find(r"share of HIGH levels of 100, range by range: (.*?); the largest", s1))
A3c = 1 + math.sqrt(2) / 2
hold(g, "8", ", ".join("%.2f" % mean([a - A3c * t(a) for a in range(x, y + 1) if row(a) == 3]) for x, y in ((1501, 2000), (2001, 2500), (2501, 3000))), find(r"2501-3000: (.*?)\n", s1))
hold(g, "9", "%.5f" % slope([(a, t(a)) for a in range(300, 3001) if row(a) == 3]), find(r"bars of 300 to 3000 columns: ([\d.]+) ", s1))
hold(g, "10", "%.5f" % slope([(a, t(a)) for a in range(1501, 3001) if row(a) == 2]), find(r"row 2: slope of a on t, bars of 1501 to 3000 columns: ([\d.]+)", s1))
s4 = slope([(a, t(a)) for a in range(1501, 3001) if row(a) == 4])
hold(g, "11", "%.5f, so t/a %.5f" % (s4, 1 / s4), find(r"row 4: slope of a on t, bars of 1501 to 3000 columns: (.*?)\n", s1))
for k, ln in ((2, "12"), (3, "13"), (4, "14")):
    hold(g, ln, "%.2f" % (100 * sum(1 for a in range(1501, 3001) if row(a) == k) / 1500), find(r"\n%s  HELD .*?: ([\d.]+) of 100" % ln if k == 2 else r"\n%s  HELD   \(odds 0\.75\)  in row %d: ([\d.]+) of 100" % (ln, k), s1))
hold(g, "15", "%+.4f" % (mean([m(a) for a in l1 if row(a) == 4]) - mean([m(a) for a in l1 if row(a) == 3])), find(r"\(200 to 3000\): ([+\-][\d.]+)", s1))
g = "sheet 2, the values printed in its seventeen lines"
s2 = T["SCORE2"]
r3l = [a for a in l3 if row3(a) == 3]; r2l = [a for a in l3 if row3(a) == 2]
hold(g, "1", "%d row-3 levels: %.5f" % (len(r3l), mean([T3[a]["med_c"] / a for a in r3l])), find(r"at the (\d+ row-3 levels: [\d.]+)", s2))
hold(g, "2", "%d row-2 levels: %.5f" % (len(r2l), mean([T3[a]["med_c"] / a for a in r2l])), find(r"at the (\d+ row-2 levels: [\d.]+)", s2))
hold(g, "3", "%.4f, the lowest among the row-3 levels %.4f" % (max(T3[a]["med_c"] / a for a in r2l), min(T3[a]["med_c"] / a for a in r3l)), find(r"among the row-2 levels (.*?)\n", s2))
hold(g, "4", "%d of %d" % (sum(1 for a in r3l if T3[a]["max_c"] == t3(a)), len(r3l)), find(r"bite's own t: (\d+ of \d+)", s2))
n2 = mean([T3[a]["lost"] / a for a in r2l]); n3 = mean([T3[a]["lost"] / a for a in r3l])
hold(g, "5", "(%.5f) over the mean at row-3 levels (%.5f): %.5f" % (n2, n3, n2 / n3), find(r"the mean at row-2 levels (.*?) \(1/sqrt", s2))
high = [a for a in range(5001, 6001) if row(a) != 2]; low = [a for a in range(5001, 6001) if row(a) == 2]
above_low = sum(F[a]["lost"] - C[a]["below"] for a in low)
hold(g, "6", "%d HIGH levels of 5001 to 6000: mean share of lost positions with d above the cut: %.4f" % (len(high), mean([1 - C[a]["below"] / F[a]["lost"] for a in high])), find(r"four rows, the (.*?)  \[", s2))
hold(g, "6 check", "%d LOW levels: %d of %d" % (len(low), above_low, sum(F[a]["lost"] for a in low)), find(r"above the cut at the (.*?)\]", s2))
hold(g, "7", "%.5f, at LOW levels %.5f" % (mean([C[a]["md"] / a for a in high]), mean([F[a]["med_d"] / a for a in low])), find(r"middle d over a: under the cut at HIGH levels (.*?); apart", s2))
hold(g, "8", "%.5f, at LOW levels %.5f; middle b over a: %.5f and %.5f" % (mean([C[a]["mc"] / a for a in high]), mean([F[a]["med_c"] / a for a in low]), mean([C[a]["mb"] / a for a in high]), mean([F[a]["med_b"] / a for a in low])), find(r"middle c over a: under the cut at HIGH levels (.*?)\n", s2))
nh = mean([C[a]["below"] / a / a for a in high]); nl = mean([F[a]["lost"] / a / a for a in low])
hold(g, "9", "%.5f, at LOW levels %.5f; the one over the other %.4f" % (nh, nl, nh / nl), find(r"a squared: under the cut at HIGH levels (.*?)\n", s2))
l2 = range(3001, 6001)
hold(g, "10", "%d of %d" % (sum(1 for a in l2 if (F[a]["med_d"] * 100 <= 21 * a) != (row(a) == 2)), len(l2)), find(r"levels 3001 to 6000 .*? do not go together: (\d+ of \d+)", s2))
hold(g, "11", str(sum(1 for a in l2 if len(F[a]["bites"]) != 1)), find(r"3001 to 6000 columns with other than one winning first bite: (\d+)", s2))
hold(g, "12", "%+.5f" % (mean([m(a) for a in l2 if row(a) == 4]) - mean([m(a) for a in l2 if row(a) == 3])), find(r"\n12  HELD .*?: ([+\-][\d.]+)", s2))
for k, ln in ((2, "13"), (3, "14"), (4, "15")):
    hold(g, ln, "%.2f" % (100 * sum(1 for a in l2 if row(a) == k) / 3000), find(r"\n%s  HELD .*?: ([\d.]+) of 100" % ln, s2))
hold(g, "16", ", ".join("%.5f" % (1 / slope([(a, t(a)) for a in range(x, x + 1000) if row(a) == 3])) for x in (3001, 4001, 5001)), find(r"5001-6000: (.*?)\n", s2))
hold(g, "17", "%.5f" % mean([m(a) for a in high]), find(r"HIGH levels of 5001 to 6000: ([\d.]+)\n", s2))

# ---------------------------------------------------------------- the paper's own figures against my tables
g = "the paper's figures (its text) against my tables"
paper_t2 = {(200, 500): (0.2345, 0.1942, 56.3), (500, 1000): (0.2439, 0.1938, 56.2), (1000, 1500): (0.2439, 0.1877, 56.2), (1500, 2000): (0.2470, 0.1865, 56.0), (2000, 2500): (0.2471, 0.1859, 56.2), (2500, 3000): (0.2475, 0.1851, 56.3)}
notes = []
for (x, y), (mh, ml, dn) in paper_t2.items():
    hold(g, "table 2 min HIGH [%d,%d)" % (x, y), "%.4f" % min(m(a) for a in range(x, y) if row(a) != 2), "%.4f" % mh)
    hold(g, "table 2 max LOW [%d,%d)" % (x, y), "%.4f" % max(m(a) for a in range(x, y) if row(a) == 2), "%.4f" % ml)
    d_open = 100 * sum(1 for a in range(x, y) if m(a) > 0.21) / (y - x); d_closed = 100 * sum(1 for a in range(x, y + 1) if m(a) > 0.21) / (y - x + 1)
    notes.append("[%d,%d): HIGH share %.2f without the upper end, %.2f with it; the paper %.1f" % (x, y, d_open, d_closed, dn))
hold(g, "total to 3000", sum(F[a]["lost"] for a in range(1, 3001)), 961619972); hold(g, "total to 500", sum(F[a]["lost"] for a in range(1, 501)), 4316097)
first10 = [(1, 0, 0, 0), (2, 1, 0, 0), (2, 2, 1, 0), (2, 2, 2, 1), (3, 1, 1, 0), (3, 2, 0, 0), (3, 3, 1, 1), (4, 1, 1, 1), (4, 2, 2, 0), (4, 3, 0, 0)]
ps = sorted(p)
hold(g, "first ten positions", ps[:10], first10)
seq = [0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 2, 0, 2, 0, 2, 0, 0, 0, 2, 0, 2, 0, 2, 3, 4, 0, 3, 0]
hold(g, "first thirty d", [x[3] for x in ps[:30]], seq)
lim = range(2500, 3001)
mine6 = [mean([F[a][k] / a for a in lim if row(a) != 2]) for k in ("med_b", "med_c", "med_d")] + [mean([F[a][k] / a for a in lim if row(a) == 2]) for k in ("med_b", "med_c", "med_d")]
paper6 = [0.78040, 0.51879, 0.25065, 0.75280, 0.46533, 0.18349]
for nm, x, y in zip(("L1H", "L2H", "L3H", "L1L", "L2L", "L3L"), mine6, paper6):
    hold(g, "limit %s on [2500,3000]" % nm, "%.5f" % x, "%.5f" % y)
hold(g, "HIGH share 200..3000", "%.1f" % (100 * sum(1 for a in range(200, 3001) if m(a) > 0.21) / 2801), "56.1")
hold(g, "no median in [0.194, 0.235], 200..3000", sum(1 for a in range(200, 3001) if 0.194 <= m(a) <= 0.235), 0)

# ---------------------------------------------------------------- the page
g = "the page: sentence under the first chart, 24 widths"
words = open(ST + "reader/page-words-as-sent-to-the-checker.txt").read()
pat = re.compile(r"A bar of four rows and ([\d,]+) columns: the winning first bite is in row (\d) at column ([\d,]+)\. It leaves .*? and ([\d,]+) squares? in .*? This width has ([\d,]+) lost positions; the middle one has a fourth row of ([\d,]+) squares, ([\d.]+) of the width(.*?)\n")
nsent = 0
for mm in pat.finditer(words):
    nsent += 1
    a = int(mm.group(1).replace(",", ""))
    hold(g, "%d row" % a, row(a), int(mm.group(2))); hold(g, "%d column" % a, t(a) + 1, int(mm.group(3).replace(",", "")))
    hold(g, "%d left" % a, t(a), int(mm.group(4).replace(",", ""))); hold(g, "%d lost" % a, F[a]["lost"], int(mm.group(5).replace(",", "")))
    hold(g, "%d middle d" % a, F[a]["med_d"], int(mm.group(6).replace(",", ""))); hold(g, "%d middle share" % a, "%.3f" % (F[a]["med_d"] / a), mm.group(7))
    rest = mm.group(8)
    fam = re.search(r"the paper’s (HIGH|LOW) family", rest)
    if a >= 200:
        hold(g, "%d family" % a, "HIGH" if F[a]["med_d"] * 100 > 21 * a else "LOW", fam.group(1) if fam else "none")
    else:
        hold(g, "%d no family named below 200" % a, fam is None, True)
    lg = re.search(r"The longest fourth row among them has ([\d,]+) squares, ([\d.]+) of the width", rest)
    cp = re.search(r"No lost position of this width has a fourth row longer than ([\d,]+)", rest)
    if row(a) == 2:
        hold(g, "%d cap" % a, F[a]["max_d"], int(cp.group(1).replace(",", "")) if cp else "none")
    else:
        hold(g, "%d longest" % a, "%d %.3f" % (F[a]["max_d"], F[a]["max_d"] / a), "%s %s" % (lg.group(1).replace(",", ""), lg.group(2)) if lg else "none")
g = "the page: the hundred bins under the second chart"
both = {2: np.zeros(100), 0: np.zeros(100)}; cnt = {2: 0, 0: 0}
for a in range(5001, 6001):
    h = np.asarray(hd[a, :a + 1], dtype=np.float64)
    b = (100 * np.arange(a + 1)) // a
    ok = b < 100
    k = 2 if row(a) == 2 else 0
    both[k] += np.bincount(b[ok], weights=h[ok], minlength=100) / a / a; cnt[k] += 1
pat = re.compile(r"A fourth row between ([\d.]+) and [\d.]+ of the width: scaled to a bar of 1,000 columns, ([\d,]+) lost positions at widths with the first bite in row 2 and ([\d,]+) at the other widths")
nb = 0
for mm in pat.finditer(words):
    k = int(round(float(mm.group(1)) * 100)); nb += 1
    hold(g, "bin %d row 2" % k, "%d" % round(1e6 * both[2][k] / cnt[2]), mm.group(2).replace(",", ""))
    hold(g, "bin %d others" % k, "%d" % round(1e6 * both[0][k] / cnt[0]), mm.group(3).replace(",", ""))
g = "the page: other figures in its fixed words"
hold(g, "2,537 LOW by the rule", sum(1 for a in lev if F[a]["med_d"] * 100 <= 21 * a), 2537); hold(g, "2,537 row-2", len(k2), 2537)
hold(g, "opens on 3000: bite row 2 column 1,314", (row(3000), t(3000) + 1), (2, 1314))

# ---------------------------------------------------------------- three-row pieces, levels 49,901 to 50,000 (my dump)
g = "three-row pieces, widths 49,901 to 50,000 (after3rows.out)"
rec = np.fromfile(ME + "three-50000.dump", dtype=np.uint16).reshape(-1, 3).astype(np.int64)
rec = rec[rec[:, 0] >= 49901]
al = 2 - math.sqrt(2); be = 1 / math.sqrt(2)
tot = {2: [0, 0, 0, 0, 0.0, 0, 0, 0], 3: [0, 0, 0, 0, 0.0, 0, 0, 0]}; near = [0, 0]
for a in range(49901, 50001):
    L = rec[rec[:, 0] == a]
    b = L[:, 1].astype(float); c = L[:, 2].astype(float); x = b / a
    y1 = np.where(x <= be, a * (al - (x - al) * (al - 0.5) / (be - al)), np.inf)
    y2 = np.where(x >= be, a * 0.5 * (1 - x) / (1 - be), np.inf)
    y3 = a * (al + (x - al) * (be - al) / (1 - al))
    D = np.abs(np.vstack([y1, y2, y3]) - c)
    k = D.argmin(axis=0); dmin = D.min(axis=0)
    kind = 2 if (L[:, 1] == L[:, 2]).any() else 3
    Tt = tot[kind]; Tt[0] += 1
    for j in range(3):
        Tt[1 + j] += int((k == j).sum())
    Tt[4] = max(Tt[4], float(dmin.max())); Tt[5] += len(L); Tt[6] += a - int(L[:, 1].min()) + 1; Tt[7] += abs(L[:, 1].min() - al * a) <= 2
    near[0] += int((dmin <= 2).sum()); near[1] += len(L)
out = open(ST + "after3rows.out").read()
for kind in (2, 3):
    Tt = tot[kind]
    mine = "levels with the bite in row %d: %d levels, %d lost positions; nearest to piece 1: %.4f of them, piece 2: %.4f, piece 3: %.4f; the farthest from its piece: %.2f squares" % (kind, Tt[0], Tt[5], Tt[1] / Tt[5], Tt[2] / Tt[5], Tt[3] / Tt[5], Tt[4])
    hold(g, "row %d line" % kind, mine in out, True)
    mine = "the smallest b lies within 2 of (2 - sqrt(2)) a at %d of the %d levels; of the b from the smallest up to a, %.4f have a lost position" % (Tt[7], Tt[0], Tt[5] / Tt[6])
    hold(g, "row %d second line" % kind, mine in out, True)
hold(g, "within 2 squares", "of all %d lost positions of these levels, %.2f of 100 lie within 2 squares" % (near[1], 100 * near[0] / near[1]) in out, True)
hold(g, "GEO_FAR", "%d" % math.ceil(max(tot[2][4], tot[3][4])), N["GEO_FAR"]); hold(g, "GEO_WITHIN2", "%.2f" % (100 * near[0] / near[1]), N["GEO_WITHIN2"])
hold(g, "GEO3_P1", "%.4f" % (tot[3][1] / tot[3][5]), N["GEO3_P1"]); hold(g, "GEO3_P2", "%.4f" % (tot[3][2] / tot[3][5]), N["GEO3_P2"]); hold(g, "GEO3_P3", "%.4f" % (tot[3][3] / tot[3][5]), N["GEO3_P3"])
hold(g, "GEO2_SHARE", "%.4f" % (tot[2][5] / tot[2][6]), N["GEO2_SHARE"])

# ---------------------------------------------------------------- does the text carry the figures of numbers.json?
g = "figures of numbers.json found in the write-up's text"
wu = open(ST + "reader/write-up-as-sent-to-the-checker.md").read()
missing = []
for k, v in N.items():
    if k in ("CHECK_SAY", "CHECK_SHORT"):
        hold(g, k, v in wu, True)
        continue
    held[g] = held.get(g, 0) + 1
    if v not in wu:
        missing.append((k, v))
for k, v in T.items():
    hold(g, "table " + k, v.strip().strip("`").strip() in wu, True)

print("FIGURES HELD, by group:")
total = 0
for k, v in held.items():
    nbad = sum(1 for b in bad if b[0] == k)
    total += v
    print("  %-62s %4d held, %d not the same" % (k, v, nbad))
print("  in all %d; not the same %d" % (total, len(bad)))
for b in bad:
    print("NOT THE SAME: [%s] %s: mine %s | theirs %s" % b)
print("sentences under the first chart parsed: %d; bins parsed: %d" % (nsent, nb))
print("figures of numbers.json whose exact string I did not find in the write-up's text:", missing)
print("the paper's HIGH shares, range by range:")
for n_ in notes:
    print("   " + n_)
print("my six means of the level middles over 2,500 to 3,000 (b, c, d; HIGH then LOW):", ["%.5f" % x for x in mine6], "; the paper's:", paper6)
