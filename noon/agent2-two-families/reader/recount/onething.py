#!/usr/bin/env python3
"""The one thing: "under the cap all widths look alike" rests on three medians and a
count, averaged over a thousand levels at a time.  Here the part of a level under
the cut q = floor(0.4379 a) is compared LEVEL BY LEVEL and as a WHOLE SHAPE:
  A. the whole distributions of d/a, c/a, b/a under the cut (largest gap between the
     running shares of two levels), for neighbouring levels of the same kind and of
     different kinds;
  B. the joint picture (b/a, c/a, d/a) in boxes, from whole levels written out;
  C. the slices: positions (a,k,k,d), which cap c inside the slice d, and the
     smallest b of a level.

usage: onething.py PREFIX LO HI DUMPLO DUMPHI
  PREFIX.tsv, PREFIX-cut.tsv, PREFIX.hd.u16, PREFIX.hclo.u16, PREFIX.hblo.u16,
  PREFIX.hchi.u16, PREFIX.hbhi.u16, PREFIX.dump (16-bit a,b,c,d), PREFIX.bceq.u16
"""
import sys
import numpy as np


def main():
    prefix = sys.argv[1]
    lo, hi = int(sys.argv[2]), int(sys.argv[3])
    dlo, dhi = int(sys.argv[4]), int(sys.argv[5])
    rows = [l.split("\t") for l in open(prefix + ".tsv").read().split("\n")[1:] if l]
    A = int(rows[-1][0])
    N = A + 1
    kind = np.zeros(N, dtype=int)
    tcol = np.zeros(N, dtype=int)
    cnt = np.zeros(N, dtype=np.int64)
    for r in rows:
        a = int(r[0])
        cnt[a] = int(r[1])
        if r[2]:
            i, j = r[2].split(",")
            kind[a] = int(i)
            tcol[a] = int(j) - 1
    q = (4379 * np.arange(N)) // 10000
    H = {k: np.memmap("%s.%s.u16" % (prefix, k), dtype=np.uint16, mode="r", shape=(N, N)) for k in ("hd", "hclo", "hblo", "hchi", "hbhi")}

    print("== A. whole distributions under the cut, levels %d..%d" % (lo, hi))
    grid = np.linspace(0, 1, 4001)
    cdf = {}
    nlo = np.zeros(N)
    for a in range(lo, hi + 1):
        hd = np.array(H["hd"][a, :a + 1], dtype=np.float64)
        hd[q[a] + 1:] = 0
        n = hd.sum()
        nlo[a] = n
        idx = np.minimum((grid * a).astype(int), a)
        out = []
        for h in (hd, np.array(H["hclo"][a, :a + 1], dtype=np.float64), np.array(H["hblo"][a, :a + 1], dtype=np.float64)):
            assert abs(h.sum() - n) < 0.5
            out.append((np.cumsum(h) / n)[idx])
        cdf[a] = out
    for gap in (1, 2):
        res = {}
        for a in range(lo, hi + 1 - gap):
            a2 = a + gap
            t = "both row 2" if kind[a] == 2 and kind[a2] == 2 else ("both other" if kind[a] != 2 and kind[a2] != 2 else "row 2 against other")
            ks = [np.abs(cdf[a][v] - cdf[a2][v]).max() for v in range(3)]
            dn = abs(nlo[a] / a ** 2 - nlo[a2] / a2 ** 2) / (nlo[a] / a ** 2)
            res.setdefault(t, []).append(ks + [dn])
        for t in sorted(res):
            v = np.array(res[t])
            print("   levels %d apart, %-20s (%4d pairs): largest gap of the running shares: d/a mean %.5f (max %.5f) ; c/a mean %.5f (max %.5f) ; b/a mean %.5f (max %.5f) ; count/a^2 differs by %.2f parts in 10,000 on average (max %.2f)"
                  % (gap, t, len(v), v[:, 0].mean(), v[:, 0].max(), v[:, 1].mean(), v[:, 1].max(), v[:, 2].mean(), v[:, 2].max(), 1e4 * v[:, 3].mean(), 1e4 * v[:, 3].max()))
    # the same against the pooled picture of the OTHER levels of the stretch
    pool = [np.mean([cdf[a][v] for a in range(lo, hi + 1) if kind[a] != 2], axis=0) for v in range(3)]
    for t, sel in (("row 2", [a for a in range(lo, hi + 1) if kind[a] == 2]), ("other", [a for a in range(lo, hi + 1) if kind[a] != 2])):
        v = np.array([[np.abs(cdf[a][x] - pool[x]).max() for x in range(3)] for a in sel])
        print("   %-5s levels against the pooled picture of the other levels: d/a mean %.5f max %.5f ; c/a mean %.5f max %.5f ; b/a mean %.5f max %.5f" % (t, v[:, 0].mean(), v[:, 0].max(), v[:, 1].mean(), v[:, 1].max(), v[:, 2].mean(), v[:, 2].max()))
    # signed difference of the pooled pictures: is there any place where row-2 levels differ systematically?
    pool2 = [np.mean([cdf[a][v] for a in range(lo, hi + 1) if kind[a] == 2], axis=0) for v in range(3)]
    sd = [np.std([cdf[a][v] for a in range(lo, hi + 1) if kind[a] != 2], axis=0) for v in range(3)]
    for v, name in enumerate(("d/a", "c/a", "b/a")):
        diff = pool2[v] - pool[v]
        i = np.abs(diff).argmax()
        print("   pooled row-2 picture minus pooled other picture, %s: largest |difference| %.6f at %s = %.4f (the other levels scatter by %.6f there)" % (name, abs(diff[i]), name, grid[i], sd[v][i]))
    # just under the cut and at the bottom
    for name, f in (("d in (q-0.02a, q]", lambda a: np.array(H["hd"][a, int(q[a] - 0.02 * a) + 1:q[a] + 1], dtype=np.int64).sum() / a ** 2),
                    ("d = 0", lambda a: int(H["hd"][a, 0]) / a),
                    ("d in [1, 0.02a]", lambda a: np.array(H["hd"][a, 1:int(0.02 * a) + 1], dtype=np.int64).sum() / a ** 2)):
        v2 = [f(a) for a in range(lo, hi + 1) if kind[a] == 2]
        vo = [f(a) for a in range(lo, hi + 1) if kind[a] != 2]
        print("   lost positions with %s (over a^2; d = 0 over a): row-2 levels mean %.6f sd %.6f ; other levels mean %.6f sd %.6f" % (name, np.mean(v2), np.std(v2), np.mean(vo), np.std(vo)))

    print("== C. slices and smallest b")
    hb = lambda a: np.array(H["hblo"][a, :a + 1], dtype=np.int64) + np.array(H["hbhi"][a, :a + 1], dtype=np.int64)
    minb = np.zeros(N, dtype=int)
    for a in range(200, A + 1):
        minb[a] = np.flatnonzero(hb(a))[0]
    r2 = [a for a in range(200, A + 1) if kind[a] == 2]
    ro = [a for a in range(200, A + 1) if kind[a] != 2]
    print("   row-2 levels 200..%d: smallest b of the level equals t at %d of %d ; smallest b over a: mean %.4f" % (A, sum(1 for a in r2 if minb[a] == tcol[a]), len(r2), np.mean([minb[a] / a for a in r2])))
    v = np.array([minb[a] / a for a in ro])
    print("   other levels: smallest b over a: mean %.4f, from %.4f to %.4f" % (v.mean(), v.min(), v.max()))
    rec = np.fromfile(prefix + ".bceq.u16", dtype=np.uint16).reshape(-1, 3).astype(np.int64)
    ra, rk, rd = rec[:, 0], rec[:, 1], rec[:, 2]
    print("   lost positions (a,k,k,d) in all levels: %d" % len(ra))
    under = rd <= q[ra]
    ncap = np.bincount(ra[under], minlength=N)
    ncap_all = np.bincount(ra, minlength=N)
    for t, sel in (("row 2", r2), ("other", ro)):
        s = [a for a in sel if lo <= a <= hi]
        print("   %-5s levels %d..%d: slices d <= q that hold a position (a,k,k,d): mean %.5f of a (sd %.5f) ; in the whole level %.5f of a" % (t, lo, hi, np.mean([ncap[a] / a for a in s]), np.std([ncap[a] / a for a in s]), np.mean([ncap_all[a] / a for a in s])))
    # the smallest b of a level: is it always a position (a,k,k,d)?
    # (a,b,c,d) lost with the smallest b of its level: take it from the b = c records
    mink = np.full(N, 10 ** 9)
    np.minimum.at(mink, ra, rk)
    print("   levels 200..%d where the smallest b belongs to a position (a,k,k,d): %d of %d" % (A, sum(1 for a in range(200, A + 1) if mink[a] == minb[a]), A - 199))

    print("== B. joint picture in boxes, whole levels %d..%d, positions with d <= q" % (dlo, dhi))
    try:
        dump = np.fromfile(prefix + ".dump", dtype=np.uint16).reshape(-1, 4)
    except FileNotFoundError:
        print("   no dump")
        return
    da = dump[:, 0]
    per_level = {}
    for a in range(dlo, dhi + 1):
        sub = dump[da == a].astype(np.int64)
        assert len(sub) == cnt[a], "the dump of level %d has %d positions, the table %d" % (a, len(sub), cnt[a])
        per_level[a] = sub[sub[:, 3] <= q[a]]
    for width in (0.05, 0.02):
        nb = int(round(1 / width))
        hist = {}
        for a in range(dlo, dhi + 1):
            sub = per_level[a]
            b, c, d = sub[:, 1], sub[:, 2], sub[:, 3]
            ib = np.minimum((b * nb) // a, nb - 1); ic = np.minimum((c * nb) // a, nb - 1); idd = np.minimum((d * nb) // a, nb - 1)
            h = np.bincount((ib * nb + ic) * nb + idd, minlength=nb ** 3).astype(np.float64)
            hist[a] = h / h.sum()
        res = {}
        for a in range(dlo, dhi + 1):
            for a2 in range(a + 1, dhi + 1):
                t = "both row 2" if kind[a] == 2 and kind[a2] == 2 else ("both other" if kind[a] != 2 and kind[a2] != 2 else "row 2 against other")
                res.setdefault(t, []).append(0.5 * np.abs(hist[a] - hist[a2]).sum())
        for t in sorted(res):
            v = np.array(res[t])
            print("   boxes of %.2f: %-20s (%2d pairs): share of the positions that would have to move: mean %.5f, from %.5f to %.5f" % (width, t, len(v), v.mean(), v.min(), v.max()))
    print("   kinds in the window: " + " ".join("%d:%d" % (a, kind[a]) for a in range(dlo, dhi + 1)))


if __name__ == "__main__":
    main()
