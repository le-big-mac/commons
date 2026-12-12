#!/usr/bin/env python3
"""Plain search of Chomp, straight from the definition in the brief.

usage: plain.py ROWS AMAX OUTFILE
Writes every lost position with first row <= AMAX, one per line, tab-separated.

A position is a tuple of ROWS row lengths, non-increasing, first row >= 1.
A bite (i, j): 1 <= i <= ROWS, 1 <= j <= length of row i, not (1, 1);
it cuts rows i..ROWS to at most j-1 squares each.
(1,0,...,0) is lost; any other position is lost exactly when no bite from it
leaves a lost position.  Positions are visited in lexicographic order; every
bite leaves a lexicographically smaller tuple, so its status is already known.
"""
import sys
from itertools import combinations_with_replacement


def bites(pos):
    rows = len(pos)
    for i in range(1, rows + 1):
        for j in range(1, pos[i - 1] + 1):
            if i == 1 and j == 1:
                continue
            new = list(pos)
            for r in range(i, rows + 1):
                if new[r - 1] > j - 1:
                    new[r - 1] = j - 1
            yield (i, j), tuple(new)


def main():
    rows = int(sys.argv[1])
    amax = int(sys.argv[2])
    out = sys.argv[3]
    lost = set()
    # non-increasing tuples with first entry in 1..amax, in lexicographic order
    allpos = []
    for comb in combinations_with_replacement(range(amax, -1, -1), rows):
        if comb[0] >= 1:
            allpos.append(comb)
    allpos.sort()
    n = 0
    for pos in allpos:
        n += 1
        if pos == (1,) + (0,) * (rows - 1):
            lost.add(pos)
            continue
        is_lost = True
        for _, new in bites(pos):
            if new in lost:
                is_lost = False
                break
        if is_lost:
            lost.add(pos)
    with open(out, "w") as fh:
        for pos in sorted(lost):
            fh.write("\t".join(str(x) for x in pos) + "\n")
    print("rows", rows, "amax", amax, "positions", n, "lost", len(lost))


if __name__ == "__main__":
    main()
