#!/usr/bin/env python3
"""Sentence 11: do the lost positions of a three-row level lie on the straight
pieces named there?  From my own dump of whole levels.

usage: geometry3.py THREE.tsv DUMP(16-bit a,b,c)
"""
import sys
import numpy as np

R = 0.5 ** 0.5          # 1/sqrt(2)
S = 2 - 2 ** 0.5        # 2 - sqrt(2)


def seg_dist(x, y, p, q):
    px, py = p
    qx, qy = q
    dx, dy = qx - px, qy - py
    t = ((x - px) * dx + (y - py) * dy) / (dx * dx + dy * dy)
    t = np.clip(t, 0, 1)
    return np.hypot(x - (px + t * dx), y - (py + t * dy))


def main():
    kinds = {}
    tcol = {}
    for line in open(sys.argv[1]).read().split("\n")[1:]:
        if line:
            f = line.split("\t")
            if f[2]:
                i, j = f[2].split(",")
                kinds[int(f[0])] = int(i)
                tcol[int(f[0])] = int(j) - 1
    rec = np.fromfile(sys.argv[2], dtype=np.uint16).reshape(-1, 3).astype(np.int64)
    a, b, c = rec[:, 0], rec[:, 1], rec[:, 2]
    levels = np.unique(a)
    print("levels in the dump: %d to %d (%d levels, %d lost positions)" % (levels.min(), levels.max(), len(levels), len(a)))
    x = b / a
    y = c / a
    d1 = seg_dist(x, y, (1.0, 0.0), (R, 0.5))
    d2 = seg_dist(x, y, (R, 0.5), (S, S))
    d3 = seg_dist(x, y, (S, S), (1.0, R))
    k = np.array([kinds[int(v)] for v in levels])
    kind_of = np.zeros(levels.max() + 1, dtype=np.int64)
    kind_of[levels] = k
    kk = kind_of[a]
    for row in (2, 3):
        sel = kk == row
        if row == 2:
            dist = np.minimum(d1[sel], d2[sel])
        else:
            dist = np.minimum(np.minimum(d1[sel], d2[sel]), d3[sel])
        sq = dist * a[sel]
        near = np.argmin(np.vstack([d1[sel], d2[sel], d3[sel]]), axis=0)
        print("bite in row %d: %d levels, %d positions; distance from the nearest piece, in squares: mean %.2f, 99.9%% below %.2f, largest %.2f (that is %.5f of a)"
              % (row, int((k == row).sum()), int(sel.sum()), sq.mean(), np.quantile(sq, 0.999), sq.max(), dist.max()))
        tot = sel.sum()
        print("   share of the positions nearest to piece 1 (1,0)-(1/sqrt2,1/2): %.5f ; piece 2 to (2-sqrt2,2-sqrt2): %.5f ; piece 3 up to (1,1/sqrt2): %.5f"
              % ((near == 0).sum() / tot, (near == 1).sum() / tot, (near == 2).sum() / tot))
        if row == 2:
            above = (c[sel] > np.array([tcol[int(v)] for v in a[sel]])).sum()
            print("   positions above the bite's t at row-2 levels: %d" % above)
    # b coverage, level by level
    miss3, low3, frac2, minb = [], [], [], []
    order = np.argsort(a, kind="stable")
    a_s, b_s, c_s = a[order], b[order], c[order]
    starts = np.searchsorted(a_s, levels)
    ends = np.append(starts[1:], len(a_s))
    dup = 0
    halves3, halves2 = [], []
    for lv, s, e in zip(levels, starts, ends):
        bs = b_s[s:e]
        cs = c_s[s:e]
        if len(np.unique(bs)) != len(bs) or len(np.unique(cs)) != len(cs):
            dup += 1
        first = int(np.ceil(S * lv))
        have = np.zeros(lv + 1, dtype=bool)
        have[bs] = True
        minb.append((bs.min() - S * lv))
        if kinds[int(lv)] == 3:
            miss3.append(int((~have[first:]).sum()))
            low3.append(int(have[:first].sum()))
            halves3.append((cs < lv / 2).sum() / len(cs))
        else:
            frac2.append(have[first:].sum() / (lv + 1 - first))
            halves2.append((cs < lv * 2 ** 0.5 / 4).sum() / len(cs))
    print("levels where two lost positions share a b or share a c: %d" % dup)
    print("row-3 levels: b from ceil((2-sqrt2)a) to a WITHOUT a lost position: total %d over %d levels (largest in one level %d) ; lost positions with b below (2-sqrt2)a: total %d (largest in one level %d)"
          % (sum(miss3), len(miss3), max(miss3), sum(low3), max(low3)))
    print("row-2 levels: share of the b from (2-sqrt2)a up that have a lost position: mean %.5f, from %.5f to %.5f (1/sqrt2 = %.5f)"
          % (np.mean(frac2), min(frac2), max(frac2), R))
    print("smallest b of a level minus (2-sqrt2)a, in squares: from %.1f to %.1f" % (min(minb), max(minb)))
    print("row-3 levels: share of the lost positions with c < a/2: mean %.5f (from %.5f to %.5f) ; row-2 levels: share with c < sqrt(2)/4 a: mean %.5f (from %.5f to %.5f)"
          % (np.mean(halves3), min(halves3), max(halves3), np.mean(halves2), min(halves2), max(halves2)))
    # spacing along the pieces: is every c present on pieces 2 and 3, and what share of the c on piece 1?
    for row in (2, 3):
        sh1, sh2, sh3 = [], [], []
        for lv, s, e in zip(levels, starts, ends):
            if kinds[int(lv)] != row:
                continue
            cs = c_s[s:e]
            have = np.zeros(lv + 1, dtype=bool)
            have[cs] = True
            h = int(np.floor(lv / 2)); t2 = int(np.floor(S * lv)); t3 = int(np.floor(R * lv))
            sh1.append(have[:h].mean())
            sh2.append(have[h + 2:t2 - 2].mean())
            if row == 3:
                sh3.append(have[t2 + 3:t3 - 2].mean())
        print("bite in row %d: share of the c that have a lost position: below a/2: %.5f (sqrt2 - 1 = %.5f) ; from a/2 to (2-sqrt2)a: %.5f%s"
              % (row, np.mean(sh1), 2 ** 0.5 - 1, np.mean(sh2), (" ; from (2-sqrt2)a to a/sqrt2: %.5f" % np.mean(sh3)) if row == 3 else ""))


if __name__ == "__main__":
    main()
