"""pilot-measure.py DIR -- for each page: the paper's tone (mean L* of the lighter half of the pixels) in strips: left, right, bottom, the whole; and b* of the whole."""
import os, sys
import numpy as np
from PIL import Image
def lab(a):
    a = a.astype(float) / 255; a = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    M = np.array([[0.4124564, 0.3575761, 0.1804375], [0.2126729, 0.7151522, 0.0721750], [0.0193339, 0.1191920, 0.9503041]])
    x = a @ M.T / np.array([0.95047, 1.0, 1.08883]); f = np.where(x > 0.008856, np.cbrt(x), 7.787 * x + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)
def paper(L):
    v = np.sort(L.ravel()); return v[len(v) // 2:].mean()
d = sys.argv[1]
print('idx   left  right bottom  whole   b*    outer-corner')
for f in sorted(os.listdir(d)):
    if not f.endswith('.jpg'): continue
    im = np.asarray(Image.open(os.path.join(d, f)).convert('RGB')); h, w, _ = im.shape; Z = lab(im); L = Z[..., 0]
    k = int(f[1:5]); m = int(0.05 * w)
    left, right, bot = paper(L[int(.1*h):int(.9*h), 4:m]), paper(L[int(.1*h):int(.9*h), w-m:w-4]), paper(L[h-int(.035*h):h-4, int(.1*w):int(.9*w)])
    cl, cr = paper(L[int(.8*h):h-4, 4:int(.12*w)]), paper(L[int(.8*h):h-4, w-int(.12*w):w-4])
    print('%4d  %5.1f  %5.1f  %5.1f  %5.1f  %5.1f   %5.1f %5.1f' % (k, left, right, bot, paper(L), np.median(Z[..., 2]), cl, cr))
