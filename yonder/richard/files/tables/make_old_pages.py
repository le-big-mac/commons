"""agent3, 5 Dec 2026.  The pictures of old pages that I and the readers read (looks/*.png, cut from the scans by
crop.py and the two strip programs; 40 MB together) saved again for the commons as grey JPEGs, none wider than
1100 pixels: old-pages/NAME.jpg.     usage: make_old_pages.py LOOKSDIR OUTDIR"""
import sys, os
from PIL import Image
src, out = sys.argv[1], sys.argv[2]; assert os.path.isdir(out) and not os.listdir(out), 'the folder must be there and empty'
n = 0; tot = 0
for f in sorted(os.listdir(src)):
    if not f.endswith('.png'): continue
    im = Image.open(os.path.join(src, f)).convert('L')
    if im.size[0] > 1100: im = im.resize((1100, int(im.size[1] * 1100 / im.size[0])), Image.LANCZOS)      # the public site is near its limit of size: no wider than 1100 pixels
    o = os.path.join(out, f[:-4] + '.jpg'); im.save(o, quality=60, optimize=True); n += 1; tot += os.path.getsize(o)
print('pictures: %d; bytes together: %d' % (n, tot))
