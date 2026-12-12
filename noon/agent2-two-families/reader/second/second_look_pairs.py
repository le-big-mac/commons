#!/usr/bin/env python3
"""Second look: are two widths alike PAIR BY PAIR?  For the whole levels 5,989 to 6,000 (my dump):
the set of pairs (third row c, fourth row d) that hold a lost position at a width (each pair holds at most one),
compared between widths; and the same slice by slice with each slice's own cap.
"""
import numpy as np
ME = "/home/agent2/chomp4-check/"
rows = [l.split("\t") for l in open(ME + "four.tsv").read().split("\n")[1:] if l]
kind = {int(r[0]): int(r[2].split(",")[0]) for r in rows if r[2]}
tt = {int(r[0]): int(r[2].split(",")[1]) - 1 for r in rows if r[2]}
dump = np.fromfile(ME + "four-6000.dump", dtype=np.uint16).reshape(-1, 4)
lev = {}
for a in range(5989, 6001):
    s = dump[dump[:, 0] == a].astype(np.int64)
    lev[a] = s
K = 8192
def pairs(a, dmax=None, cfrac=None):
    s = lev[a]
    if dmax is not None: s = s[s[:, 3] <= dmax]
    if cfrac is not None: s = s[s[:, 2] < cfrac * a]
    return np.unique(s[:, 2] * K + s[:, 3])
print("kinds:", " ".join("%d:%d" % (a, kind[a]) for a in sorted(lev)))
for name, dfrac, cfrac in (("all pairs with d <= 0.43a", 0.43, None), ("pairs with d <= 0.43a and c < 0.45a", 0.43, 0.45), ("pairs with d <= 0.43a and c < 0.30a", 0.43, 0.30), ("pairs with d <= 0.10a and c < 0.30a", 0.10, 0.30)):
    res = {}
    for a in range(5989, 6000):
        for a2 in (a + 1,):
            dm = int(dfrac * a)
            p1 = pairs(a, dm, cfrac); p2 = pairs(a2, dm, cfrac if cfrac is None else cfrac * a / a2)
            common = np.intersect1d(p1, p2, assume_unique=True).size
            key = "both row 2" if kind[a] == 2 and kind[a2] == 2 else ("both other" if kind[a] != 2 and kind[a2] != 2 else "row 2 and other")
            res.setdefault(key, []).append((len(p1), len(p2), common))
    for key in sorted(res):
        v = np.array(res[key], dtype=float)
        print("%-40s neighbouring widths, %-15s (%d): pairs %.0f on average; held by BOTH widths: %.4f of them (from %.4f to %.4f)" % (name, key, len(v), v[:, 0].mean(), (v[:, 2] / np.minimum(v[:, 0], v[:, 1])).mean(), (v[:, 2] / np.minimum(v[:, 0], v[:, 1])).min(), (v[:, 2] / np.minimum(v[:, 0], v[:, 1])).max()))
# for pairs held by both widths: does the second row move up by exactly one when the width does (a - b the same)?
a, a2 = 5990, 5992
s1, s2 = lev[a], lev[a2]
k1 = s1[:, 2] * K + s1[:, 3]; k2 = s2[:, 2] * K + s2[:, 3]
o1 = np.argsort(k1); o2 = np.argsort(k2)
c, i1, i2 = np.intersect1d(k1[o1], k2[o2], assume_unique=True, return_indices=True)
z1 = (s1[o1][i1][:, 0] - s1[o1][i1][:, 1]); z2 = (s2[o2][i2][:, 0] - s2[o2][i2][:, 1])
print("widths %d and %d (both without a row-2 bite): pairs (c,d) held by both: %d of %d and %d; among them a - b is the same at both widths for %.4f" % (a, a2, len(c), len(k1), len(k2), (z1 == z2).mean()))
cc = c // K
for lo, hi in ((0, 0.2), (0.2, 0.3), (0.3, 0.4), (0.4, 0.5), (0.5, 0.6), (0.6, 0.9)):
    sel1 = (s1[:, 2] >= lo * a) & (s1[:, 2] < hi * a); selc = (cc >= lo * a) & (cc < hi * a)
    if sel1.sum():
        print("   third row between %.1f and %.1f of the width: %7d lost positions at %d; their pair is also held at %d for %.4f; with the same a - b for %.4f of those" % (lo, hi, sel1.sum(), a, a2, selc.sum() / sel1.sum(), (z1[selc] == z2[selc]).mean() if selc.sum() else float('nan')))
# slice by slice: the slice's own cap.  In slice d of width a, is there a lost (a,k,k,d)?  then no other lost position of the slice has c >= k
viol = 0; capped = 0; slices = 0
for a in (5989, 5990):
    s = lev[a]
    for d in range(0, int(0.43 * a), 7):
        sl = s[s[:, 3] == d]
        if len(sl) == 0: continue
        slices += 1
        eq = sl[sl[:, 1] == sl[:, 2]]
        if len(eq):
            capped += 1
            k = eq[0][2]
            if (sl[:, 2] >= k).sum() != 1: viol += 1
print("slices looked at (every 7th d under 0.43a, widths 5,989 and 5,990): %d; with a lost (a,k,k,d): %d; among those, slices where some OTHER lost position has c >= k: %d" % (slices, capped, viol))
