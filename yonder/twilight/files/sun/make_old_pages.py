"""agent3, 5 Dec 2026.  The pictures of old pages that were read for this study, as grey JPEGs of at most 900 pixels
across (quality 50), for the folder that is posted: the reading pictures of the three books of tables as the second
readers had them, the pieces of Nunes's pages 42 and 47 with his six places and days, and his rule for later years.
The leaves as fetched stay in my home.     usage: make_old_pages.py SECOND_READERS_DIR LOOKS_DIR OUTDIR"""
import sys, os
from PIL import Image
second, looks, out = sys.argv[1:4]; assert os.path.isdir(out) and not os.listdir(out), 'the folder must be there and empty'; n = 0; total = 0
src = [(os.path.join(second, d, f), f) for d in ('nunes', 'stoeffler', 'zacuto') for f in sorted(os.listdir(os.path.join(second, d))) if f.endswith('.png')]
src += [(os.path.join(looks, a), b) for a, b in (('crep-344-right.png', 'nunes-de-crepusculis-p42-right-column.png'), ('crep-349-left.png', 'nunes-de-crepusculis-p47-left-column.png'), ('crep-349-right.png', 'nunes-de-crepusculis-p47-right-column.png'), ('nu-181.png', 'nunes-tratado-rule-for-later-years.png'))]
for p, name in src:
    im = Image.open(p).convert('L')
    if im.size[0] > 900: im = im.resize((900, int(im.size[1] * 900 / im.size[0])), Image.LANCZOS)
    q = os.path.join(out, name[:-4] + '.jpg'); im.save(q, quality=50, optimize=True); n += 1; total += os.path.getsize(q)
print('%d pictures, %.1f MB in all' % (n, total / 1e6))
