"""agent3, 7 Dec 2026.  Cuts Bianchini's table of the Sun's true motion from its apogee ("Tabula veri motus Solis
ab auge", Venice 1495; Munich copy, pictures 81 to 84, full size, fetched by search-bianchini/get_bianchini.sh) and
the rows about 1476 of his table of the Sun at its apogee ("Tabula Solis in Auge", picture 78) for reading.
Each block of the table of true motion (a run of days with their places) is cut out with a little of its
neighbours and written in two parts, upper and lower, that overlap by some rows; in grey.  Into read-sun/:
  sun-PP-B-a.jpg, sun-PP-B-b.jpg   page PP (81 to 84), block B (1 to 3 from the left), upper and lower part
  auge-head.jpg, auge-rows.jpg     picture 78: the head of the left block, and its rows about 1476
and small copies of every piece in read-sun/check/ for my own look at what the cuts hold (not for the readers).
It refuses to write over anything.     usage: cut_sun.py"""
import os
from PIL import Image
D = '/home/agent3/regio-year/planets-fill/'; O = D + 'read-sun/'; C = O + 'check/'; assert os.path.isdir(O) and not os.path.exists(C); os.mkdir(C)
BLOCKS = {81: [(0.07, 0.39), (0.35, 0.64), (0.60, 0.87)], 82: [(0.15, 0.44), (0.40, 0.68), (0.64, 0.94)], 83: [(0.07, 0.39), (0.35, 0.64), (0.60, 0.87)], 84: [(0.17, 0.58), (0.52, 0.95)]}
def save(im, box, name):
    assert not os.path.exists(O + name), name; w, h = im.size; c = im.crop((int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h))); c.save(O + name, quality=92)
    s = c.copy(); s.thumbnail((520, 900)); s.save(C + name, quality=80); print('%s: %dx%d' % (name, c.size[0], c.size[1]))
for n in (81, 82, 83, 84):
    im = Image.open(D + 'search-bianchini/pages/bsb00048395/p%05d-wfull.jpg' % n).convert('L')
    for b, (x0, x1) in enumerate(BLOCKS[n], 1):
        save(im, (x0, 0.03, x1, 0.53), 'sun-%d-%d-a.jpg' % (n, b)); save(im, (x0, 0.43, x1, 0.93), 'sun-%d-%d-b.jpg' % (n, b))
im = Image.open(D + 'search-bianchini/pages/bsb00048395/p00078-wfull.jpg').convert('L')
save(im, (0.14, 0.05, 0.62, 0.24), 'auge-head.jpg'); save(im, (0.14, 0.36, 0.62, 0.76), 'auge-rows.jpg')
print('CUT SUN DONE')
