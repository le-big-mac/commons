#!/usr/bin/env python3
"""Figures for the twelve sentences, from my own tables only.

usage: sentences.py FOUR.tsv FOUR-cut.tsv THREE.tsv
Every range is clipped to what the tables hold; the reach is printed first.
"""
import sys
import numpy as np


def load(path):
    rows = []
    lines = open(path).read().split("\n")
    for line in lines[1:]:
        if not line:
            continue
        f = line.split("\t")
        bites = [tuple(int(x) for x in b.split(",")) for b in f[2].split()] if f[2] else []
        rows.append((int(f[0]), int(f[1]), bites, [int(x) for x in f[3:]]))
    return rows


def main():
    four = load(sys.argv[1])
    cut = [[int(x) for x in l.split("\t")] for l in open(sys.argv[2]).read().split("\n")[1:] if l]
    three = load(sys.argv[3])
    A4 = four[-1][0]
    A3 = three[-1][0]
    print("REACH: four rows to", A4, "; three rows to", A3)
    F = {r[0]: r for r in four}
    C = {r[0]: r for r in cut}
    T = {r[0]: r for r in three}

    def kind(a):
        return F[a][2][0][0]

    print("\n== S1")
    lo, hi = 200, min(6000, A4)
    lv = list(range(lo, hi + 1))
    dis = [a for a in lv if ((F[a][3][1] * 100 <= 21 * a) != (kind(a) == 2))]
    m2 = [(F[a][3][1] / a, a) for a in lv if kind(a) == 2]
    mo = [(F[a][3][1] / a, a) for a in lv if kind(a) != 2]
    print("levels %d..%d: %d ; disagreements with the 0.21 rule: %d" % (lo, hi, len(lv), len(dis)))
    print("highest m at a row-2 level: %.4f (a=%d) ; lowest m at another level: %.4f (a=%d)" % (max(m2) + min(mo)))
    low = [a for a in range(2, 200) if ((F[a][3][1] * 100 <= 21 * a) != (kind(a) == 2))]
    print("below 200 the 0.21 rule fails at %d levels; the last failures: %s" % (len(low), low[-8:]))

    print("\n== S2 / S3")
    r2 = [a for a in range(2, hi + 1) if kind(a) == 2]
    ok = sum(1 for a in r2 if F[a][3][0] == F[a][2][0][1] - 1)
    ts = sorted(F[a][2][0][1] - 1 for a in r2)
    print("row-2 levels up to %d: %d ; largest d equal to t at %d of them" % (hi, len(r2), ok))
    print("their t: smallest %d, largest %d, all different: %s, every t from 1 to %d present: %s" % (ts[0], ts[-1], len(set(ts)) == len(ts), ts[-1], ts == list(range(1, ts[-1] + 1))))
    back = sum(1 for x, y in zip(r2, r2[1:]) if F[y][2][0][1] < F[x][2][0][1])
    print("t falls from one row-2 level to the next %d times (so f(t,t,t) is not increasing in t)" % back)

    print("\n== S4")
    for start in (2, 4):
        bars = list(range(start, hi + 1))
        other = [a for a in bars if len(F[a][2]) != 1]
        sh = [sum(1 for a in bars if len(F[a][2]) == 1 and kind(a) == k) for k in (1, 2, 3, 4)]
        print("bars %d..%d: %d ; with other than exactly one winning first bite: %d ; rows 1,2,3,4: %s ; per 100: %s" % (start, hi, len(bars), len(other), sh, ["%.2f" % (100.0 * x / len(bars)) for x in sh]))

    print("\n== S5 (the cut, q = floor(0.4379 a))")
    worst = [0, 0, 0, 0]
    shares = []
    for k in range(1, 6):
        lo5, hi5 = 1000 * k + 1, 1000 * (k + 1)
        if lo5 > A4:
            print("thousand %d..%d: beyond my table" % (lo5, hi5))
            continue
        hi5 = min(hi5, A4)
        w = [a for a in range(lo5, hi5 + 1) if kind(a) == 2]
        o = [a for a in range(lo5, hi5 + 1) if kind(a) != 2]
        # levels WITH a row-2 bite: all their lost positions (columns of the main table)
        wd = np.mean([F[a][3][1] / a for a in w]); wc = np.mean([F[a][3][2] / a for a in w]); wb = np.mean([F[a][3][3] / a for a in w])
        wn = np.mean([F[a][1] / a ** 2 for a in w])
        # levels WITHOUT: their lost positions with d <= q
        od = np.mean([C[a][6] / a for a in o]); oc = np.mean([C[a][7] / a for a in o]); ob = np.mean([C[a][8] / a for a in o])
        on = np.mean([C[a][5] / a ** 2 for a in o])
        above_o = [100.0 * (1 - C[a][5] / C[a][1]) for a in o]
        above_w = [100.0 * (1 - C[a][5] / C[a][1]) for a in w]
        d = [abs(wd - od), abs(wc - oc), abs(wb - ob), abs(wn - on) / ((wn + on) / 2) * 1e4]
        worst = [max(x, y) for x, y in zip(worst, d)]
        shares.append(np.mean(above_o))
        print("thousand %d..%d: with row 2 (%d levels) d %.5f c %.5f b %.5f n/a^2 %.6f | without (%d), d<=q: d %.5f c %.5f b %.5f n/a^2 %.6f | diff %.5f %.5f %.5f, count %.2f parts in 10,000"
              % (lo5, hi5, len(w), wd, wc, wb, wn, len(o), od, oc, ob, on, d[0], d[1], d[2], d[3]))
        print("     above the cut: without row 2: mean %.2f%% (levels from %.2f to %.2f) ; with row 2: mean %.4f%% (largest %.3f%%)"
              % (np.mean(above_o), min(above_o), max(above_o), np.mean(above_w), max(above_w)))
    print("largest differences over the thousands: d %.5f c %.5f b %.5f ; count %.2f parts in 10,000 ; share above the cut (means of the thousands) %.2f to %.2f" % (worst[0], worst[1], worst[2], worst[3], min(shares), max(shares)))
    # the same comparison level by level against the nearest level of the other kind
    for name, col in (("d", 6), ("c", 7), ("b", 8)):
        diffs = []
        for a in range(1001, hi + 1):
            if kind(a) == 2:
                nb = [x for x in (a - 1, a + 1, a - 2, a + 2, a - 3, a + 3) if 1001 <= x <= hi and kind(x) != 2]
                if nb:
                    idx = {"d": 1, "c": 2, "b": 3}[name]
                    diffs.append(F[a][3][idx] / a - C[nb[0]][col] / nb[0])
        diffs = np.array(diffs)
        print("   level by level, row-2 level minus its nearest other level (under q), middle of %s/a: mean %.5f sd %.5f largest |.| %.5f (n=%d)" % (name, diffs.mean(), diffs.std(), np.abs(diffs).max(), len(diffs)))

    print("\n== S6")
    o = [a for a in lv if kind(a) != 2]
    r = [(F[a][3][0] / a, a) for a in o]
    print("levels %d..%d without a row-2 bite: largest d over a from %.4f (a=%d) to %.4f (a=%d)" % (lo, hi, min(r)[0], min(r)[1], max(r)[0], max(r)[1]))
    for k in range(0, 6):
        lo5, hi5 = max(200, 1000 * k + 1), min(1000 * (k + 1), A4)
        if lo5 > hi5:
            continue
        rr = [F[a][3][0] / a for a in range(lo5, hi5 + 1) if kind(a) != 2]
        print("   %d..%d: %.4f to %.4f, mean %.4f" % (lo5, hi5, min(rr), max(rr), np.mean(rr)))

    print("\n== S7")
    for k in (2, 3, 4):
        v = np.array([F[a][3][1] / a for a in lv if kind(a) == k])
        print("bite row %d: %d levels, mean m %.5f, sd %.5f, standard error if independent %.5f" % (k, len(v), v.mean(), v.std(), v.std() / np.sqrt(len(v))))
    for k in range(1, 6):
        lo5, hi5 = 1000 * k + 1, min(1000 * (k + 1), A4)
        if lo5 > hi5:
            continue
        v3 = np.mean([F[a][3][1] / a for a in range(lo5, hi5 + 1) if kind(a) == 3])
        v4 = np.mean([F[a][3][1] / a for a in range(lo5, hi5 + 1) if kind(a) == 4])
        print("   %d..%d: row 3 %.5f row 4 %.5f difference %.5f" % (lo5, hi5, v3, v4, v4 - v3))

    print("\n== S8")
    for k in range(0, 6):
        lo5, hi5 = max(200, 1000 * k + 1), min(1000 * (k + 1), A4)
        if lo5 > hi5:
            continue
        v = np.array([F[a][3][1] / a for a in range(lo5, hi5 + 1) if kind(a) != 2])
        v2 = np.array([F[a][3][1] / a for a in range(lo5, hi5 + 1) if kind(a) == 2])
        # exact-rank version: (median d + 1/2)/a, to see what the rounding down is worth
        print("   %d..%d: levels without row 2: mean m %.5f (sd %.5f, n=%d, s.e. if independent %.5f) ; with row 2: %.5f" % (lo5, hi5, v.mean(), v.std(), len(v), v.std() / np.sqrt(len(v)), v2.mean()))

    print("\n== S9 (slope of t against a within stretches of 500 columns)")
    for k in (2, 3, 4):
        out = []
        for s in range(500, 6000, 500):
            if s >= A4:
                continue
            pts = [(a, F[a][2][0][1] - 1) for a in range(s, min(s + 500, A4) + 1) if a >= 2 and kind(a) == k]
            x = np.array([p[0] for p in pts], float); y = np.array([p[1] for p in pts], float)
            sl, ic = np.polyfit(x, y, 1)
            res = y - (sl * x + ic)
            se = res.std(ddof=2) / (x.std() * np.sqrt(len(x)))
            out.append((s, sl, se, res.std()))
        print("row %d: " % k + " ".join("%d:%.4f(+-%.4f)" % (s, sl, se) for s, sl, se, r in out))
        print("        slopes from %.4f to %.4f ; scatter about the local lines %.2f to %.2f squares" % (min(o[1] for o in out), max(o[1] for o in out), min(o[3] for o in out), max(o[3] for o in out)))
        pts = [(a, F[a][2][0][1] - 1) for a in range(500, hi + 1) if kind(a) == k]
        x = np.array([p[0] for p in pts], float); y = np.array([p[1] for p in pts], float)
        sl, ic = np.polyfit(x, y, 1)
        res = y - (sl * x + ic)
        print("        one line through 500..%d: slope %.5f intercept %.2f ; residuals sd %.2f, from %.1f to %.1f squares ; t/a itself from %.4f to %.4f" % (hi, sl, ic, res.std(), res.min(), res.max(), (y / x).min(), (y / x).max()))

    print("\n== S10 (three rows)")
    lo3, hi3 = 2000, min(50000, A3)

    def k3(a):
        return T[a][2][0][0]
    l3 = list(range(lo3, hi3 + 1))
    multi = [a for a in range(2, A3 + 1) if len(T[a][2]) != 1]
    print("three-row bars 2..%d with other than exactly one winning first bite: %d" % (A3, len(multi)))
    m2 = [T[a][3][1] / a for a in l3 if k3(a) == 2]
    m3 = [T[a][3][1] / a for a in l3 if k3(a) == 3]
    print("levels %d..%d: row-2 levels %d, largest m %.5f ; row-3 levels %d, smallest m %.5f, largest %.5f" % (lo3, hi3, len(m2), max(m2), len(m3), min(m3), max(m3)))
    r3 = [a for a in l3 if k3(a) == 3]
    print("row-3 levels with largest c equal to the bite's t: %d of %d ; row-2 levels likewise: %d of %d" % (
        sum(1 for a in r3 if T[a][3][0] == T[a][2][0][1] - 1), len(r3),
        sum(1 for a in l3 if k3(a) == 2 and T[a][3][0] == T[a][2][0][1] - 1), len(m2)))
    lo5, hi5 = 35001, 50000
    if A3 >= hi5:
        s = list(range(lo5, hi5 + 1))
    else:
        lo5, hi5 = max(2000, A3 - 14999), A3
        s = list(range(lo5, hi5 + 1))
    print("levels %d..%d: mean m row 2 %.5f, row 3 %.5f ; lost/a row 2 %.5f, row 3 %.5f ; share of row-2 levels %.5f" % (
        lo5, hi5, np.mean([T[a][3][1] / a for a in s if k3(a) == 2]), np.mean([T[a][3][1] / a for a in s if k3(a) == 3]),
        np.mean([T[a][1] / a for a in s if k3(a) == 2]), np.mean([T[a][1] / a for a in s if k3(a) == 3]),
        np.mean([k3(a) == 2 for a in s])))
    print("for reference: sqrt(2)/4 %.5f, 1 - 1/sqrt(2) %.5f, sqrt(2) - 1 %.5f, 2 - sqrt(2) %.5f, 1/sqrt(2) %.5f" % (2 ** 0.5 / 4, 1 - 0.5 ** 0.5, 2 ** 0.5 - 1, 2 - 2 ** 0.5, 0.5 ** 0.5))

    print("\n== four-row kind against three-row kind of the same level (the slice d = 0 is three-row Chomp)")
    hi43 = min(A4, A3)
    tab = {}
    for a in range(200, hi43 + 1):
        key = ("4-row bite in row 2" if kind(a) == 2 else "4-row bite in row 3/4", "3-row bite in row %d" % k3(a))
        tab[key] = tab.get(key, 0) + 1
    for key in sorted(tab):
        print("   %s , %s : %d" % (key[0], key[1], tab[key]))


if __name__ == "__main__":
    main()
