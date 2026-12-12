# brute.py : Chomp in a box of R rows and B columns by plain search of the game, to hold the fast program against.
# A position is a tuple of row lengths, never rising, first row at least 1.  The player who must take the poison
# (row 1, column 1) loses; so the position that is the poison alone is lost for the player to move ("P").
# usage: brute.py R B   -> the same lines as solve's:  "a b count : i,j ..." for every bar, then "P x c0 c1 ..." lines
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)
R, B = int(sys.argv[1]), int(sys.argv[2])

@lru_cache(maxsize=None)
def is_P(pos):
    # pos: tuple of R row lengths
    for i in range(R):
        for j in range(pos[i]):          # bite at row i, column j (from 0): rows i.. are cut to j
            if i == 0 and j == 0:
                continue                 # the poison
            new = pos[:i] + tuple(min(v, j) for v in pos[i:])
            if is_P(new):
                return False
    return True

def staircases(k, maxv):
    if k == 0:
        yield ()
        return
    for v in range(maxv + 1):
        for rest in staircases(k - 1, v):
            yield (v,) + rest

out = []
rect_P = 0
for a in range(2, R + 1):
    for b in range(1, B + 1):
        bites = []
        for p in range(1, a):
            for t in range(0, b):
                pos = (b,) * p + (t,) * (a - p) + (0,) * (R - a)
                if is_P(pos):
                    bites.append('%d,%d' % (p + 1, t + 1))
        for t in range(1, b):
            if is_P((t,) * a + (0,) * (R - a)):
                rect_P += 1
        out.append('%d %d %d :%s' % (a, b, len(bites), ''.join(' ' + x for x in bites)))
print('\n'.join(out))
print('# rectangles of two or more rows found to be P (must be 0): %d' % rect_P)
for lower in staircases(R - 1, B):
    for x in range(max(lower[0], 1), B + 1):
        if is_P((x,) + lower):
            print('P %d %s' % (x, ' '.join(map(str, lower))))
