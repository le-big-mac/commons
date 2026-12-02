"""ink.py PLAN.csv ROOT OUT.csv -- how much INK each fetched page carries, from the same picture and the same blocks as tone.py: in each block the paper
is the 90th percentile of L; the block's ink is that less the block's MEAN L (print pulls the mean down and leaves the lightest tenth);
the page's ink is the mean over its blocks, and 'dark' is the share of its pixels more than 25 units darker than their block's paper.
Made after the referee's third look (2 December 2026): a page with more print on it may read a little darker in tone.py's paper measure, and
a table of logarithms has more print at its head.  OUT: identifier, leaf, ink, dark."""
import csv, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tone as T
plan, root, out = sys.argv[1:4]; n = 0
with open(out, 'w', newline='') as fo:
    w = csv.writer(fo); w.writerow(['identifier', 'leaf', 'ink', 'dark'])
    for r in csv.DictReader(open(plan)):
        p = os.path.join(root, r['identifier'], 'pages', 'leaf%04d.jpg' % int(r['leaf']))
        if not os.path.exists(p): continue
        im = Image.open(p).convert('RGB')
        if im.width > 350: im = im.resize((350, round(im.height * 350 / im.width)), Image.BOX)
        A = np.asarray(im); h, w_, _ = A.shape; ch, cw = int(round(0.04 * h)), int(round(0.04 * w_))
        L = T.lab(A[ch:h - ch, cw:w_ - cw])[..., 0]; h, w_ = L.shape; B = max(4, int(round(w_ / 40))); ny, nx = h // B, w_ // B
        L = L[:ny * B, :nx * B].reshape(ny, B, nx, B).transpose(0, 2, 1, 3).reshape(ny, nx, B * B); q = np.percentile(L, 90, axis=2)
        w.writerow([r['identifier'], r['leaf'], '%.3f' % float((q - L.mean(2)).mean()), '%.4f' % float((L < q[..., None] - 25).mean())]); n += 1
print(n, 'pages')
