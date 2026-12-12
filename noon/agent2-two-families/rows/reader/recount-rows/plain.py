#!/usr/bin/env python3
"""plain.py -- a plain search of Chomp by the words of the rules, small bars only.

Written apart from tails.c and direct.c: no ranking, no tails, a dictionary of
tuples.  A position is a tuple of R row lengths, first row >= 1, non-increasing.
A bite at row i (from 1), column j (from 1), on a square that is there
(j <= length of row i), cuts row i and every row below it to at most j-1.
The bite at row 1, column 1 takes the poison and is not a move.
LOST = every bite leads to a position that is not lost ((1,0,...,0) has no bite).

usage: plain.py R A out.tsv
"""
import sys
from itertools import combinations_with_replacement


def bites(p):
    """yield (row, t, child) for every bite; t = squares left in the bitten row"""
    R = len(p)
    for i in range(R):  # row i+1
        for j in range(1, p[i] + 1):  # column j
            if i == 0 and j == 1:
                continue  # the poisoned square
            child = p[:i] + tuple(min(x, j - 1) for x in p[i:])
            yield i + 1, j - 1, child


def main():
    R, A, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    lost = {}
    # all positions in the R x A box, smallest first (sorted tuples: every bite
    # leads to a tuple that sorts earlier)
    allpos = sorted(
        tuple(sorted(q, reverse=True))
        for q in combinations_with_replacement(range(A + 1), R)
    )
    assert len(set(allpos)) == len(allpos)
    for p in allpos:
        if p[0] == 0:
            continue
        is_lost = True
        for _, _, ch in bites(p):
            if lost[ch]:
                is_lost = False
                break
        lost[p] = is_lost
    with open(out, "w") as f:
        f.write("a\tlost\tbites\tmax_last\tmed_last\twith_last0\n")
        for a in range(1, A + 1):
            lasts = sorted(p[-1] for p, v in lost.items() if v and p[0] == a)
            n = len(lasts)
            bar = (a,) * R
            win = [(i, t) for i, t, ch in bites(bar) if lost[ch]]
            win.sort()
            f.write(
                "%d\t%d\t%s\t%d\t%d\t%d\n"
                % (
                    a,
                    n,
                    " ".join("%d:%d" % it for it in win),
                    lasts[-1],
                    lasts[(n + 1) // 2 - 1],
                    sum(1 for x in lasts if x == 0),
                )
            )


main()
