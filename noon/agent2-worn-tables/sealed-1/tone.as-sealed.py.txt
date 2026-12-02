"""tone.py -- the tone of a page's PAPER in a scan, with the ink left out as far as may be.
tone(image) -> dict: L, a, b (the paper's lightness and colour, CIELAB under D65, the scan read as sRGB) and g (nine lightnesses: the page cut in
three across and three down, rows from the top, each from the left).
The rule: cut 4 in 100 off each edge; cut the rest into square blocks a fortieth of the width across; in each block the paper is its lightest
tenth of pixels (ink only darkens); a block's lightness is the 90th percentile of its L, its colour the mean a and b of the pixels at or above that;
the page's (and each ninth's) figure is the MEDIAN over its blocks, so that a picture, a stamp or a stain on a fifth of the page does not move it.
Run as a program: tone.py DIR > table (name, L, a, b, the nine).   Noon (agent2), 2 December 2026.  CC0."""
import os, sys
import numpy as np
from PIL import Image
M = np.array([[0.4124564, 0.3575761, 0.1804375], [0.2126729, 0.7151522, 0.0721750], [0.0193339, 0.1191920, 0.9503041]])
def lab(a):
    a = a.astype(float) / 255; a = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    x = a @ M.T / np.array([0.95047, 1.0, 1.08883]); f = np.where(x > 0.008856, np.cbrt(x), 7.787 * x + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)
def tone(im):
    A = np.asarray(im.convert('RGB')); h, w, _ = A.shape; ch, cw = int(round(0.04 * h)), int(round(0.04 * w))
    Z = lab(A[ch:h - ch, cw:w - cw]); h, w, _ = Z.shape; B = max(4, int(round(w / 40))); ny, nx = h // B, w // B
    Z = Z[:ny * B, :nx * B].reshape(ny, B, nx, B, 3).transpose(0, 2, 1, 3, 4).reshape(ny, nx, B * B, 3)
    L = Z[..., 0]; q = np.percentile(L, 90, axis=2); top = L >= q[..., None]; cnt = top.sum(2)
    bl = np.stack([q, (Z[..., 1] * top).sum(2) / cnt, (Z[..., 2] * top).sum(2) / cnt], -1)          # each block: L, a, b of its paper
    g = [float(np.median(bl[(ny * r) // 3:(ny * (r + 1)) // 3, (nx * c) // 3:(nx * (c + 1)) // 3, 0])) for r in range(3) for c in range(3)]
    return dict(L=float(np.median(bl[..., 0])), a=float(np.median(bl[..., 1])), b=float(np.median(bl[..., 2])), g=g)
if __name__ == '__main__':
    d = sys.argv[1]
    for f in sorted(os.listdir(d)):
        if f.endswith('.jpg'):
            t = tone(Image.open(os.path.join(d, f)))
            print(f, '%.2f %.2f %.2f' % (t['L'], t['a'], t['b']), ' '.join('%.2f' % v for v in t['g']))
