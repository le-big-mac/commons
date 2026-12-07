"""lines_of.py PICTURE Y0 Y1 [X0 X1] : the printed lines of a page picture between two heights, found by the ink in each row, and in each
line the gaps between words (runs of columns without ink), so that a cutter can be told where to cut.  Prints; writes nothing."""
import sys
from PIL import Image
import numpy as np
f, y0, y1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); im = np.asarray(Image.open(f).convert('L')).astype(int); H, W = im.shape
x0, x1 = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, W)
ink = im < 110; rows = ink[y0:y1, x0:x1].sum(axis=1); on = rows > 0.18 * np.percentile(rows, 90); lines = []; a = None          # a row of a line of print has ink; between two lines there are only tails of letters
for k, v in enumerate(on):
    if v and a is None: a = k
    if not v and a is not None:
        if k - a >= 12: lines.append((y0 + a, y0 + k))
        a = None
for n, (a, b) in enumerate(lines):
    cols = ink[a:b, x0:x1].sum(axis=0) > 0; xs = np.nonzero(cols)[0]; left, right = x0 + xs[0], x0 + xs[-1]; gaps = []; g = None
    for k in range(xs[0], xs[-1] + 1):
        if not cols[k] and g is None: g = k
        if cols[k] and g is not None:
            if k - g >= 9: gaps.append((x0 + g, x0 + k))
            g = None
    print('line %d: y %d-%d, ink x %d-%d; gaps of 9 or more (middle x, and width): %s' % (n, a, b, left, right, ' '.join('%d(%d)' % ((p + q) // 2, q - p) for p, q in gaps)))
