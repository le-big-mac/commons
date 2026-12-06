"""agent3, 6 Dec 2026.  A search of the Munich copy's daily tables for the altered figure (a ring on the 5's stem)
by its SHAPE, so that the cells do not depend on where a reader stumbled.  The red channel of each page (in which the
owner's red signs fade) is matched against a template of the figure cut from the page of April 1492 (19 April, the
Moon's degrees) by normalised cross-correlation; peaks above THR are listed with the scores of the page's plain 5
and plain 4 at the same place (templates cut from the same page), for my look.
usage: find_odd.py THR OUT.json PAGE [PAGE ...]      (PAGE = picture number)"""
import sys, json
import numpy as np
from PIL import Image
from scipy.signal import fftconvolve
from scipy.ndimage import maximum_filter
F = '/home/agent3/regio-year/first-printing/'
def red(p): return np.asarray(Image.open(F + 'pages/bsb00031043/p%05d.jpg' % p).convert('RGB'), dtype=np.float32)[:, :, 0]
base = red(497); TPL = {'odd': base[1880:1932, 1368:1400]}
def ncc(img, t):
    t0 = t - t.mean(); tn = np.sqrt((t0 ** 2).sum()); h, w = t.shape
    num = fftconvolve(img, t0[::-1, ::-1], mode='valid')
    i64 = np.pad(img.astype(np.float64), ((1, 0), (1, 0))); c1 = np.cumsum(np.cumsum(i64, 0), 1); c2 = np.cumsum(np.cumsum(i64 ** 2, 0), 1)
    s1 = c1[h:, w:] - c1[:-h, w:] - c1[h:, :-w] + c1[:-h, :-w]; s2 = c2[h:, w:] - c2[:-h, w:] - c2[h:, :-w] + c2[:-h, :-w]
    var = s2 - s1 ** 2 / (h * w); flat = var < (25.0 ** 2) * h * w; out = num / (tn * np.sqrt(np.maximum(var, 1.0))); out[flat] = 0.0; return out          # a window whose grey values spread less than 25 holds no figure
if __name__ == '__main__':
    thr = float(sys.argv[1]); out = {}
    for p in [int(x) for x in sys.argv[3:]]:
        img = red(p); m = ncc(img, TPL['odd']); pk = (m == maximum_filter(m, size=25)) & (m > thr); ys, xs = np.nonzero(pk); hits = sorted(((float(m[y, x]), int(x), int(y)) for y, x in zip(ys, xs)), reverse=True)
        out[p] = [{'score': round(s, 3), 'x': x, 'y': y} for s, x, y in hits]; print('page %d: %d peaks above %.2f: %s' % (p, len(hits), thr, ' '.join('%.2f@(%d,%d)' % h for h in hits[:14])))
    json.dump(out, open(sys.argv[2], 'w'))
