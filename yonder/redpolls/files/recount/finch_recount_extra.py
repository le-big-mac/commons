"""Second pass over the same stored answers: (1) the rulers written again by
another route (numpy, if it is there) as a check of finch_recount.py;
(2) the close calls, with the numbers I mean to quote.

Reads only /home/agent3/finches/recount-pack/data/*.json (as data).
"""
import json
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"

try:
    import numpy as np
    HAVE_NP = True
except Exception as ex:           # noqa: BLE001
    HAVE_NP = False
    print("numpy not there:", ex)

DATA = "/home/agent3/finches/recount-pack/data"
EIGHT = ["redpoll", "pine siskin", "evening grosbeak", "purple finch",
         "pine grosbeak", "red crossbill", "white-winged crossbill",
         "red-breasted nuthatch"]
PREFIX = {"main": "", "north": "box-north-", "west": "box-west-"}


def table(box, name):
    """dict (year, month) -> count, straight from the three files"""
    t = {}
    for mth in (12, 1, 2):
        fn = os.path.join(DATA, "%scounts-%s-month%02d.json" % (PREFIX[box], name.replace(" ", "-"), mth))
        with open(fn) as f:
            for c in json.load(f)["facets"][0]["counts"]:
                t[(int(c["name"]), mth)] = c["count"]
    return t


CACHE = {}


def W(box, name, y):
    if (box, name) not in CACHE:
        CACHE[(box, name)] = table(box, name)
    t = CACHE[(box, name)]
    return t.get((y, 12), 0) + t.get((y + 1, 1), 0) + t.get((y + 1, 2), 0)


def sh(box, name, y, denom="all birds"):
    return (W(box, name, y) + 0.5) / (W(box, denom, y) + 0.5)


print("=" * 78)
print("1. THE RULERS AGAIN, BY NUMPY")
print("=" * 78)
if HAVE_NP:
    def ser(box, name, a, b, denom="all birds"):
        return np.log(np.array([sh(box, name, y, denom) for y in range(a, b + 1)]))

    def resid(x):
        t = np.arange(len(x), dtype=float)
        co = np.polyfit(t, x, 1)
        return x - np.polyval(co, t)

    def rA(x):
        e = resid(x)
        return float(np.corrcoef(e[:-1], e[1:])[0, 1])

    def rB(x):
        e = resid(x)
        return float(np.sum(e[:-1] * e[1:]) / np.sum(e * e))

    def zig(x):
        d = np.sign(np.diff(x))
        return int(np.sum(d[:-1] * d[1:] < 0)), len(d) - 1

    for label, box, name, a, b, den in (
            ("redpoll early", "main", "redpoll", 1997, 2011, "all birds"),
            ("redpoll late", "main", "redpoll", 2012, 2024, "all birds"),
            ("pine siskin whole", "main", "pine siskin", 1989, 2024, "all birds"),
            ("redpoll early / chickadee", "main", "redpoll", 1997, 2011, "black-capped chickadee"),
            ("redpoll main 1989..2003", "main", "redpoll", 1989, 2003, "all birds"),
            ("redpoll north 1989..2003", "north", "redpoll", 1989, 2003, "all birds"),
            ("redpoll west 1989..2003", "west", "redpoll", 1989, 2003, "all birds")):
        x = ser(box, name, a, b, den)
        z = zig(x)
        print("  %-28s zigzag %d of %d = %.4f | r1 A %.4f | r1 B %.4f" % (label, z[0], z[1], z[0] / z[1], rA(x), rB(x)))

    # more readings of r1, for whoever compares digits
    def more(box, name, a, b, den="all birds"):
        xw = ser(box, name, 1989, 2024, den)
        ew = resid(xw)
        w = ew[a - 1989:b - 1989 + 1]
        f1 = float(np.sum(w[:-1] * w[1:]) / np.sum(w * w))                      # whole-span line, no recentring
        wc = w - w.mean()
        f2 = float(np.sum(wc[:-1] * wc[1:]) / np.sum(wc * wc))                  # whole-span line, recentred
        x = ser(box, name, a, b, den)
        xc = x - x.mean()
        f3 = float(np.sum(xc[:-1] * xc[1:]) / np.sum(xc * xc))                  # no line, textbook
        e = resid(x)
        n = len(e)
        f4 = float((np.sum(e[:-1] * e[1:]) / (n - 1)) / (np.sum(e * e) / n))    # B with n-1 and n divisors
        return f1, f2, f3, f4

    print("  further readings: F1 whole-span line then sum e e'/sum e^2 in the window; F2 the same recentred;")
    print("                    F3 no line, textbook; F4 reading B with divisors n-1 and n")
    for label, box, name, a, b, den in (
            ("redpoll early", "main", "redpoll", 1997, 2011, "all birds"),
            ("redpoll late", "main", "redpoll", 2012, 2024, "all birds"),
            ("pine siskin whole", "main", "pine siskin", 1989, 2024, "all birds"),
            ("redpoll early / chickadee", "main", "redpoll", 1997, 2011, "black-capped chickadee"),
            ("redpoll main 1989..2003", "main", "redpoll", 1989, 2003, "all birds")):
        f = more(box, name, a, b, den)
        print("  %-28s F1 %.4f | F2 %.4f | F3 %.4f | F4 %.4f" % ((label,) + f))

    R = np.array([resid(ser("main", s, 1989, 2024)) for s in EIGHT])
    C = np.corrcoef(R)
    iu = np.triu_indices(8, 1)
    print("  line 8 again: %d pairs, mean %.4f" % (len(iu[0]), float(C[iu].mean())))

    # line 8 with one species left out, and with one winter left out (how much hangs on one member)
    for i, s in enumerate(EIGHT):
        keep = [j for j in range(8) if j != i]
        Ck = C[np.ix_(keep, keep)]
        print("     without %-24s: mean of 21 pairs %.4f" % (s, float(Ck[np.triu_indices(7, 1)].mean())))
    lows = []
    for y in range(1989, 2025):
        yrs = [u for u in range(1989, 2025) if u != y]
        Rk = []
        for s in EIGHT:
            x = np.log(np.array([sh("main", s, u) for u in yrs]))
            t = np.array(yrs, dtype=float)
            co = np.polyfit(t, x, 1)
            Rk.append(x - np.polyval(co, t))
        Ck = np.corrcoef(np.array(Rk))
        lows.append((float(Ck[iu].mean()), y))
    lows.sort()
    print("     with one winter left out: lowest mean %.4f (without %d), highest %.4f (without %d)" % (
        lows[0][0], lows[0][1], lows[-1][0], lows[-1][1]))

print()
print("=" * 78)
print("2. CLOSE CALLS AND NUMBERS TO QUOTE")
print("=" * 78)

print("2a. S1-1: the early zigzag and the one small change in it")
for y in (2003, 2004, 2005, 2006):
    print("    main redpoll %d: %d records of %d; share %.6e; over chickadee %.5f" % (
        y, W("main", "redpoll", y), W("main", "all birds", y), sh("main", "redpoll", y),
        sh("main", "redpoll", y, "black-capped chickadee")))
print("    share 2005 / share 2004 = %.4f" % (sh("main", "redpoll", 2005) / sh("main", "redpoll", 2004)))
# zigzag of the early window if 2005 stood just above 2004
import math
x = [math.log(sh("main", "redpoll", y)) for y in range(1997, 2012)]
x2 = list(x)
x2[2005 - 1997] = x2[2004 - 1997] + 1e-6


def zigl(v):
    d = [v[i + 1] - v[i] for i in range(len(v) - 1)]
    return sum(1 for i in range(len(d) - 1) if d[i] * d[i + 1] < 0), len(d) - 1


print("    zigzag as it is: %d of %d; if 2005 stood a hair above 2004: %d of %d" % (zigl(x) + zigl(x2)))
print("    signs of the 14 changes 1997..2011:", "".join("U" if x[i + 1] > x[i] else "D" for i in range(14)))
xl = [math.log(sh("main", "redpoll", y)) for y in range(2012, 2025)]
print("    signs of the 12 changes 2012..2024:", "".join("U" if xl[i + 1] > xl[i] else "D" for i in range(12)))
print("    change into the window (1996 to 1997): %s; change out of it (2011 to 2012): %s" % (
    "U" if sh("main", "redpoll", 1997) > sh("main", "redpoll", 1996) else "D",
    "U" if sh("main", "redpoll", 2012) > sh("main", "redpoll", 2011) else "D"))

print()
print("2b. S1-9: the shares of the top winters, species by species (2015..2024)")
for s in EIGHT:
    v = sorted(((sh("main", s, y), y) for y in range(2015, 2025)), reverse=True)
    me = sh("main", s, 2020)
    print("    %-24s 1st %d %.4e | 2nd %d %.4e | 3rd %d %.4e | 2020 %.4e = %.3f of the 2nd" % (
        s, v[0][1], v[0][0], v[1][1], v[1][0], v[2][1], v[2][0], me, me / v[1][0]))
for box in ("main", "north", "west"):
    print("    all-bird records %s: winter 2019 %d, winter 2020 %d, ratio %.3f" % (
        box, W(box, "all birds", 2019), W(box, "all birds", 2020), W(box, "all birds", 2020) / W(box, "all birds", 2019)))

print()
print("2c. S2-3: the west dips, raw")
for y in (2006, 2009, 2013, 2016, 2019, 2022):
    print("    west %d: records %d, %d, %d (before, itself, after); shares %.4e, %.4e, %.4e; itself/before %.3f, itself/after %.3f" % (
        y, W("west", "redpoll", y - 1), W("west", "redpoll", y), W("west", "redpoll", y + 1),
        sh("west", "redpoll", y - 1), sh("west", "redpoll", y), sh("west", "redpoll", y + 1),
        sh("west", "redpoll", y) / sh("west", "redpoll", y - 1), sh("west", "redpoll", y) / sh("west", "redpoll", y + 1)))
print("    north, the same:")
for y in (2006, 2009, 2013, 2016, 2019, 2022):
    print("    north %d: records %d, %d, %d; itself/before %.3f, itself/after %.3f" % (
        y, W("north", "redpoll", y - 1), W("north", "redpoll", y), W("north", "redpoll", y + 1),
        sh("north", "redpoll", y) / sh("north", "redpoll", y - 1), sh("north", "redpoll", y) / sh("north", "redpoll", y + 1)))

print()
print("2d. S2-4: the median of 18 by three conventions")
v = sorted((sh("north", "redpoll", y), y) for y in range(2004, 2022))
lo, hi = v[8], v[9]
mid = (lo[0] + hi[0]) / 2
print("    9th lowest: winter %d %.6e; 10th lowest: winter %d %.6e; their mean %.6e" % (lo[1], lo[0], hi[1], hi[0], mid))
for y in (2022, 2023, 2024):
    s = sh("north", "redpoll", y)
    below = sum(1 for u in v if u[0] < s)
    print("    north %d: share %.6e (%d records of %d); below mean-of-middle: %s; below the 9th: %s; below the 10th: %s; winters of the 18 below it: %d, above it: %d" % (
        y, s, W("north", "redpoll", y), W("north", "all birds", y), s < mid, s < lo[0], s < hi[0], below, 18 - below))
print("    2023 share / 9th-lowest share = %.5f" % (sh("north", "redpoll", 2023) / lo[0]))

print()
print("2e. thin winters, counted")
for box, name in (("west", "redpoll"), ("north", "redpoll"), ("main", "redpoll")):
    c = [W(box, name, y) for y in range(1989, 2004)]
    print("    %s %s 1989..2003: lowest %d, highest %d, winters under 15 records: %d, under 100: %d" % (
        box, name, min(c), max(c), sum(1 for u in c if u < 15), sum(1 for u in c if u < 100)))
c = [(W("main", "redpoll", y), y) for y in range(1989, 2025)]
print("    main redpoll 1989..2024: lowest %d (winter %d), highest %d (winter %d); zero winters: %d" % (
    min(c)[0], min(c)[1], max(c)[0], max(c)[1], sum(1 for u in c if u[0] == 0)))
for box in ("north", "west"):
    c = [(W(box, "redpoll", y), y) for y in range(1989, 2025)]
    print("    %s redpoll 1989..2024: lowest %d (winter %d), highest %d (winter %d); zero winters: %d" % (
        box, min(c)[0], min(c)[1], max(c)[0], max(c)[1], sum(1 for u in c if u[0] == 0)))
for s in EIGHT + ["black-capped chickadee"]:
    c = [(W("main", s, y), y) for y in range(1989, 2025)]
    print("    main %-24s 1989..2024: lowest %6d (winter %d); winters under 30: %d; under 100: %d" % (
        s, min(c)[0], min(c)[1], sum(1 for u in c if u[0] < 30), sum(1 for u in c if u[0] < 100)))
for box in ("main", "north", "west"):
    a, b = W(box, "all birds", 1989), W(box, "all birds", 2024)
    print("    all-bird records %s: winter 1989 %d, winter 2024 %d, ratio %.1f" % (box, a, b, b / a))

print()
print("2f. is the last winter whole? all-bird records, month against the same month a year before")
for box in ("main", "north", "west"):
    t = CACHE[(box, "all birds")]
    print("    %s: Dec 2024/Dec 2023 %.3f; Jan 2025/Jan 2024 %.3f; Feb 2025/Feb 2024 %.3f; Dec 2025 present: %s; any 2026: %s" % (
        box, t[(2024, 12)] / t[(2023, 12)], t[(2025, 1)] / t[(2024, 1)], t[(2025, 2)] / t[(2024, 2)],
        (2025, 12) in t, any(k[0] >= 2026 for k in t)))
t = CACHE[("main", "redpoll")]
print("    main redpoll by month: Dec 2023 %d, Jan 2024 %d, Feb 2024 %d | Dec 2024 %d, Jan 2025 %d, Feb 2025 %d" % (
    t.get((2023, 12), 0), t.get((2024, 1), 0), t.get((2024, 2), 0), t.get((2024, 12), 0), t.get((2025, 1), 0), t.get((2025, 2), 0)))

print()
print("2g. S2-6 and the main-box lows")
for box in ("main", "north", "west"):
    v = sorted((sh(box, "redpoll", y), y) for y in range(2004, 2025))
    print("    %s: three lowest %s; three highest %s; highest/lowest %.2f; highest/second lowest %.2f" % (
        box, ", ".join("%d %.3e" % (u[1], u[0]) for u in v[:3]), ", ".join("%d %.3e" % (u[1], u[0]) for u in v[-3:]),
        v[-1][0] / v[0][0], v[-1][0] / v[1][0]))

print()
print("2h. keys.json against the match files")
with open(os.path.join(DATA, "keys.json")) as f:
    keys = json.load(f)
for name, key in keys.items():
    if key is None:
        print("    %-24s key None (no taxon filter)" % name)
        continue
    with open(os.path.join(DATA, "match-%s.json" % name.replace(" ", "-"))) as f:
        m = json.load(f)
    acc = m.get("acceptedUsageKey", m["usageKey"])
    print("    %-24s key %d | match usageKey %d, accepted %d, %s %s %s | key is the accepted one: %s" % (
        name, key, m["usageKey"], acc, m["rank"], m["status"], m["canonicalName"], key == acc))
