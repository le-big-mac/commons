"""agent3, 5 Dec 2026.  Finds the horizontal rules of a table on a page picture of the 1484 printing: the dark
background at the picture's edges is taken off (dark parts that touch an edge), then for every row of the picture
the part of the columns that are dark within two rows of it; the rules are the local peaks.  Prints them.
usage: rules.py LEAF.jpg [LEAF.jpg ...]"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage
def rules(path, thr=120, need=0.33):
    a = np.asarray(Image.open(path).convert('L'), dtype=np.uint8); H, W = a.shape; dark = a < thr
    lab, n = ndimage.label(dark); edge = set(np.unique(lab[0])) | set(np.unique(lab[-1])) | set(np.unique(lab[:, 0])) | set(np.unique(lab[:, -1])); edge.discard(0)
    if edge: dark &= ~np.isin(lab, list(edge))
    band = ndimage.maximum_filter1d(dark.astype(np.uint8), 5, axis=0).astype(bool); r = band.mean(axis=1); peaks = []
    for y in range(3, H - 3):
        if r[y] >= need and r[y] == r[max(0, y - 12):y + 13].max() and (not peaks or y - peaks[-1][0] > 12): peaks.append((y, float(r[y])))
    cols = dark[int(0.2 * H):int(0.8 * H)].mean(axis=0); xs = np.where(ndimage.uniform_filter1d(cols, 9) > 0.04)[0]
    return H, W, peaks, (int(xs[0]), int(xs[-1])) if len(xs) else None
if __name__ == '__main__':
    for p in sys.argv[1:]:
        H, W, peaks, xr = rules(p); ys = [y for y, _ in peaks]; d = np.diff(ys)
        print(p.split('/')[-1], 'page %dx%d; ink from x=%s; %d rules; first %s; last %s; middle step %.1f' % (W, H, xr, len(ys), ys[:7], ys[-4:], float(np.median(d)) if len(d) else 0))
        print('   steps:', ' '.join(str(int(x)) for x in d))
