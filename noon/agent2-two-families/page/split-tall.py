# split-tall.py FOLDER : a reader who is given pictures sees a very tall one much reduced.  Every picture of the folder taller
# than 2,400 px is cut into parts of at most 2,000 px (60 px shared between neighbours), named NAME-part-1-of-N.png ..., and
# the tall one is taken away.
import glob, os, sys
from PIL import Image
D = sys.argv[1].rstrip('/') + '/'
for f in sorted(glob.glob(D + '*.png')):
    if '-part-' in f: continue
    im = Image.open(f); w, h = im.size
    if h <= 2400: continue
    step = 1940; n = -(-(h - 60) // step)
    for i in range(n):
        top = i * step; im.crop((0, top, w, min(h, top + 2000))).save(f[:-4] + '-part-%d-of-%d.png' % (i + 1, n))
    os.remove(f); print(os.path.basename(f), 'cut into', n)
print('pictures now:', len(glob.glob(D + '*.png')))
