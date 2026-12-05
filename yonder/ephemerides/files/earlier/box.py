"""agent3, 5 Dec 2026.  Finds the table on a page picture of the 1484 printing by its ink: in the middle half of
the picture's width, the rows of the picture that carry ink (and are not the black ground beyond the paper) form
one long block from the head's top rule to the rule under day 31; inside that block the columns that carry ink
give the table's left and right ends.  Returns the block and the step from row to row (the block's height less the
head, by 31 rows).     usage: box.py LEAF.jpg [LEAF.jpg ...]   (prints)"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage
def block(flag, gap):
    """the longest run of True in flag, runs joined across gaps shorter than gap"""
    idx = np.where(flag)[0]
    if len(idx) == 0: return None
    runs = []; s = p = idx[0]
    for i in idx[1:]:
        if i - p > gap: runs.append((s, p)); s = i
        p = i
    runs.append((s, p)); return max(runs, key=lambda r: r[1] - r[0])
def box(path, thr=115):
    a = np.asarray(Image.open(path).convert('L'), dtype=np.uint8); H, W = a.shape; dark = a < thr
    mid = dark[:, int(0.30 * W):int(0.70 * W)].mean(axis=1); sm = ndimage.uniform_filter1d(mid, 9); rowflag = (sm > 0.035) & (ndimage.uniform_filter1d(mid, 41) < 0.75)
    yb = block(rowflag, 75)
    if yb is None: return None
    y0, y1 = int(yb[0]), int(yb[1]); col = dark[y0:y1].mean(axis=0); cs = ndimage.uniform_filter1d(col, 9); colflag = (cs > 0.03) & (ndimage.uniform_filter1d(col, 41) < 0.75); xb = block(colflag, 60)
    if xb is None: return None
    return {'H': H, 'W': W, 'y0': y0, 'y1': y1, 'x0': int(xb[0]), 'x1': int(xb[1])}
if __name__ == '__main__':
    for p in sys.argv[1:]:
        b = box(p); print(p.split('/')[-1], b and 'page %dx%d; table rows %d to %d (%d high); columns %d to %d (%d wide)' % (b['W'], b['H'], b['y0'], b['y1'], b['y1'] - b['y0'], b['x0'], b['x1'], b['x1'] - b['x0']))
