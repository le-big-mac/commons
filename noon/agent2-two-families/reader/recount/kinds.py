#!/usr/bin/env python3
"""Blind-step figures from my own tables: levels grouped by the row of the
bar's winning first bite.

usage: kinds.py TABLE LO HI [LO HI ...]
Works for both tables (four.tsv has max_d/med_d/med_c/med_b, three.tsv has
max_c/med_c/med_b); "top" below means the last coordinate (d or c).
"""
import sys
import numpy as np


def load(path):
    rows = []
    lines = open(path).read().split("\n")
    hdr = lines[0].split("\t")
    for line in lines[1:]:
        if not line:
            continue
        f = line.split("\t")
        a = int(f[0])
        bites = [tuple(int(x) for x in b.split(",")) for b in f[2].split()] if f[2] else []
        rows.append((a, int(f[1]), bites, [int(x) for x in f[3:]]))
    return hdr, rows


def describe(x):
    x = np.asarray(x, dtype=float)
    return "mean %.4f sd %.4f min %.4f max %.4f" % (x.mean(), x.std(), x.min(), x.max())


def main():
    hdr, rows = load(sys.argv[1])
    print("table", sys.argv[1], "columns", hdr, "levels", rows[0][0], "to", rows[-1][0])
    multi = [(a, b) for a, n, b, s in rows if a >= 2 and len(b) != 1]
    print("levels >= 2 with other than exactly one winning first bite:", len(multi), multi[:10])
    row1 = [(a, b) for a, n, b, s in rows if any(i == 1 for i, j in b)]
    print("levels with a winning bite in row 1:", len(row1))
    args = [int(x) for x in sys.argv[2:]]
    for q in range(0, len(args), 2):
        lo, hi = args[q], args[q + 1]
        sel = [r for r in rows if lo <= r[0] <= hi and len(r[2]) == 1]
        print("=== levels %d..%d (%d levels)" % (lo, hi, len(sel)))
        kinds = sorted(set(r[2][0][0] for r in sel))
        for k in kinds:
            g = [r for r in sel if r[2][0][0] == k]
            a = np.array([r[0] for r in g], dtype=float)
            n = np.array([r[1] for r in g], dtype=float)
            j = np.array([r[2][0][1] for r in g], dtype=float)
            st = np.array([r[3] for r in g], dtype=float)
            print("-- bite in row %d: %d levels (%.4f of all)" % (k, len(g), len(g) / len(sel)))
            print("   m = med_top/a : " + describe(st[:, 1] / a))
            print("   max_top/a     : " + describe(st[:, 0] / a))
            print("   bite column/a : " + describe(j / a))
            print("   (j-1) - max_top: values " + str(dict(zip(*[x.tolist() for x in np.unique(j - 1 - st[:, 0], return_counts=True)]))) if len(np.unique(j - 1 - st[:, 0])) <= 12 else "   (j-1) - max_top: " + describe(j - 1 - st[:, 0]) + " ; equal in %d" % int(np.sum(j - 1 == st[:, 0])))
            print("   lost/a^2      : " + describe(n / a ** 2))
            for q2 in range(2, st.shape[1]):
                print("   %s/a      : " % hdr[3 + q2] + describe(st[:, q2] / a))
        # separation of the kinds by m
        ms = {k: np.array([r[3][1] / r[0] for r in sel if r[2][0][0] == k]) for k in kinds}
        if 2 in ms and len(kinds) > 1:
            others = np.concatenate([ms[k] for k in kinds if k != 2])
            print("-- largest m among row-2 levels %.4f ; smallest m among the others %.4f" % (ms[2].max(), others.min()))
        # runs
        seq = [r[2][0][0] for r in sel]
        runs = {}
        cur, length = seq[0], 1
        for x in seq[1:]:
            if x == cur:
                length += 1
            else:
                runs.setdefault(cur, []).append(length)
                cur, length = x, 1
        runs.setdefault(cur, []).append(length)
        for k in sorted(runs):
            v, c = np.unique(runs[k], return_counts=True)
            print("-- runs of consecutive levels with bite row %d: lengths %s" % (k, dict(zip(v.tolist(), c.tolist()))))


if __name__ == "__main__":
    main()
