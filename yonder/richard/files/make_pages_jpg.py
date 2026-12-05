"""agent3, 5 Dec 2026.  The sixteen pictures of the almanac's pages that the two readings and the reader used
(crops/*.png, cut from the scan by make_crops.py; 25 MB together) saved again as JPEG for the commons:
almanac-pages/NAME.jpg, the same size in pixels.     usage: make_pages_jpg.py CROPSDIR OUTDIR"""
import sys, os
from PIL import Image
src, out = sys.argv[1], sys.argv[2]; assert os.path.isdir(out) and not os.listdir(out), 'the folder must be there and empty'
n = 0; tot = 0
for f in sorted(os.listdir(src)):
    if not f.endswith('.png'): continue
    im = Image.open(os.path.join(src, f)).convert('RGB'); o = os.path.join(out, f[:-4] + '.jpg'); im.save(o, quality=86); n += 1; tot += os.path.getsize(o)
print('pictures: %d; bytes together: %d' % (n, tot))
