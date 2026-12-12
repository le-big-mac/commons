#!/usr/bin/env python3
"""plain.py R B  -- plain exhaustive search of Chomp, as simple as I can make it.

A position is the tuple of its row lengths (top row first, empty rows dropped).
mover_wins(pos) tries every bite except the poisoned square (1,1).
Prints one line per bar a x b (2 <= a <= R, 1 <= b <= B):  a b count : i,j i,j ...
"""
import sys
from functools import lru_cache

sys.setrecursionlimit(1000000)


def bite(pos, i, j):
    """take square (i, j) (counted from 0) and all squares below-right of it"""
    new = pos[:i] + tuple(min(x, j) for x in pos[i:])
    return tuple(x for x in new if x > 0)


@lru_cache(maxsize=None)
def mover_wins(pos):
    for i in range(len(pos)):
        for j in range(pos[i]):
            if i == 0 and j == 0:
                continue  # the poison: taking it loses
            if not mover_wins(bite(pos, i, j)):
                return True
    return False


def main():
    R, B = int(sys.argv[1]), int(sys.argv[2])
    for a in range(2, R + 1):
        for b in range(1, B + 1):
            bar = (b,) * a
            wins = []
            for i in range(a):
                for j in range(b):
                    if i == 0 and j == 0:
                        continue
                    if not mover_wins(bite(bar, i, j)):
                        wins.append((i + 1, j + 1))
            print(f"{a} {b} {len(wins)} :" + "".join(f" {i},{j}" for i, j in wins))


main()
