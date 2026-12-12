#!/usr/bin/env python3
"""transpose_check.py -- two checks that use the mirror of the game.

Chomp is the same game with rows and columns exchanged.  So:
 (1) the winning first bites of the bar of R rows and a columns are the mirror
     of those of the bar of a rows and R columns: a bite at (row i, column j)
     becomes the bite at (row j, column i).  In the tables a bite is i:t with
     j = t+1, so i:t in table R at width a  <->  (t+1):(i-1) in table a at width R.
 (2) the number of lost positions inside the box of R rows and a columns
     (the sum of `lost` over widths 1..a in table R) equals the number inside
     the box of a rows and R columns (sum over widths 1..R in table a).

usage: transpose_check.py FILE_FOR_R=2 FILE_FOR_R=3 ...   as  R=path
"""
import sys


def read(path):
    rows = {}
    with open(path) as f:
        head = f.readline().rstrip("\n").split("\t")
        assert head == ["a", "lost", "bites", "max_last", "med_last", "with_last0"], head
        for line in f:
            p = line.rstrip("\n").split("\t")
            assert len(p) == 6, line
            a = int(p[0])
            bites = [tuple(int(x) for x in b.split(":")) for b in p[2].split()]
            rows[a] = (int(p[1]), bites)
    return rows


tables = {}
for arg in sys.argv[1:]:
    R, path = arg.split("=")
    tables[int(R)] = read(path)

nb = nc = 0
bad = 0
for R in sorted(tables):
    for a in sorted(tables):
        if a not in tables[R] or R not in tables[a]:
            continue
        if a < 2:
            continue
        # (1) bites
        here = sorted(tables[R][a][1])
        there = sorted((t + 1, i - 1) for i, t in tables[a][R][1])
        nb += 1
        if here != there:
            bad += 1
            print("BITES DIFFER  R=%d a=%d: %s  mirror of (R=%d a=%d): %s" % (R, a, here, a, R, there))
        # (2) box counts
        s1 = sum(tables[R][w][0] for w in range(1, a + 1))
        s2 = sum(tables[a][w][0] for w in range(1, R + 1))
        nc += 1
        if s1 != s2:
            bad += 1
            print("BOX COUNTS DIFFER  R=%d a=%d: %d against %d" % (R, a, s1, s2))
print("pairs (R,a) checked: bites %d, box counts %d; failures %d" % (nb, nc, bad))
