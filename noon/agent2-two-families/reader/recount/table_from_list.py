#!/usr/bin/env python3
"""Rebuild the level table from a plain list of lost positions (as written by
the plain searches), independently of chomp.c, and compare with a table file.

usage: table_from_list.py ROWS AMAX LOSTFILE TABLEFILE
The winning first bites of the bar are found by trying every bite (i,j) on the
bar and looking the result up in the list.
"""
import sys
from collections import defaultdict


def lower_median(vals):
    s = sorted(vals)
    n = len(s)
    return s[(n + 1) // 2 - 1]


def main():
    rows = int(sys.argv[1])
    amax = int(sys.argv[2])
    lost = set()
    levels = defaultdict(list)
    for line in open(sys.argv[3]):
        t = tuple(int(x) for x in line.split())
        if t[0] <= amax:
            lost.add(t)
            levels[t[0]].append(t)
    table = {}
    lines = open(sys.argv[4]).read().split("\n")
    header = lines[0]
    for line in lines[1:]:
        if line:
            f = line.split("\t")
            table[int(f[0])] = f
    bad = 0
    for a in range(1, amax + 1):
        L = levels[a]
        bites = []
        if a >= 2:
            bar = [a] * rows
            for i in range(1, rows + 1):
                for j in range(1, a + 1):
                    if i == 1 and j == 1:
                        continue
                    new = list(bar)
                    for r in range(i, rows + 1):
                        new[r - 1] = min(new[r - 1], j - 1)
                    if tuple(new) in lost:
                        bites.append("%d,%d" % (i, j))
        want = [str(a), str(len(L)), " ".join(bites), str(max(t[-1] for t in L))]
        for col in range(rows - 1, 0, -1):
            want.append(str(lower_median([t[col] for t in L])))
        if table.get(a) != want:
            bad += 1
            if bad <= 10:
                print("MISMATCH level", a, "rebuilt", want, "table", table.get(a))
    print("rows", rows, "header:", header.replace("\t", " | "))
    print("levels compared 1..%d, mismatches %d" % (amax, bad))


if __name__ == "__main__":
    main()
