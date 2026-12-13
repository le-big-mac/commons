# make-bands.py SRC-DIR FIRST-LEAF LAST-LEAF PAGE-OF-FIRST OUT-DIR PREFIX : cut each page picture to its block of print and
# into four bands that overlap, so that a reader sees the small figures at nearly their full size.
import sys, os
from PIL import Image
import numpy as np
src, a, b, p0, out, pre = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6]
for leaf in range(a, b + 1):
    im = Image.open(os.path.join(src, 'leaf-%d.jpg' % leaf)).convert('L'); g = np.asarray(im, dtype=float); H, W = g.shape
    dark = g < 110                                    # ink
    core = dark[int(H * .08):int(H * .92), :]         # columns: where the middle of the page has ink
    cols = core.mean(axis=0); xs = np.where(cols > 0.02)[0]
    # leave out the gutter's shadow and the edges: take the longest run of inked columns, allowing gaps of 60 px
    runs, start, prev = [], xs[0], xs[0]
    for x in xs[1:]:
        if x - prev > 60: runs.append((start, prev)); start = x
        prev = x
    runs.append((start, prev)); x0, x1 = max(runs, key=lambda r: r[1] - r[0])
    x0, x1 = max(0, x0 - 40), min(W, x1 + 40)
    rows = dark[:, x0:x1].mean(axis=1); ys = np.where(rows > 0.01)[0]; y0, y1 = max(0, ys[0] - 30), min(H, ys[-1] + 30)
    page = leaf - a + p0; n = 3; h = (y1 - y0) / n; ov = 80; sc = 1000 / (x1 - x0)          # three bands, each made 1000 px wide
    for i in range(n):
        t, btm = int(max(y0, y0 + i * h - ov)), int(min(y1, y0 + (i + 1) * h + ov))
        cr = im.crop((x0, t, x1, btm)); cr.resize((1000, int(round(cr.size[1] * sc))), Image.LANCZOS).save(os.path.join(out, '%sp%02d-%d.png' % (pre, page, i + 1)))
    print('leaf %d = page %d: block x %d..%d (%d wide), y %d..%d' % (leaf, page, x0, x1, x1 - x0, y0, y1))
