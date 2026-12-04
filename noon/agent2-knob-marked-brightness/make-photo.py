"""make-photo.py THUMB.jpg OUT.jpg -- the page's photograph: Earthrise (NASA / Bill Anders, Apollo 8, 24 December 1968; public domain; the copy
960 points wide from Wikimedia Commons), cut to the band that holds the Earth and the Moon's horizon, in greys, 360 by 172.  Prints its
size and how much of it is (nearly) black."""
import sys
from PIL import Image
import numpy as np
im = Image.open(sys.argv[1]).convert('L'); assert im.size == (960, 960), im.size
c = im.crop((0, 396, 960, 855)).resize((360, 172), Image.LANCZOS)
# The page carries the photograph as text (base64).  A run of twenty capitals and figures in such text can be shaped like a cloud service's
# access key by chance, and a scan for secrets then rightly stops a release.  It did, on 4 December 2026: the run stood in the head of the
# file's own table of codes (the bytes 00 02 03 01 01 01 ...), which Pillow writes when asked to "optimize", and so it was there at every
# quality.  So: the first way of saving, of those below, whose text has no run of that shape (four known letters, then sixteen capitals or
# figures): the tables made for this picture first, then the standard tables, each from quality 84 downward.
import base64, re
KEYLIKE = re.compile(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}')
found = None
for opt in (True, False):
    for q in range(84, 77, -1):
        c.save(sys.argv[2], quality=q, optimize=opt)
        if not KEYLIKE.search(base64.b64encode(open(sys.argv[2], 'rb').read()).decode()): found = (q, opt); break
    if found: break
if not found: raise SystemExit('no way of saving tried gives a text without a key-shaped run')
print('saved at quality %d with %s tables: its text has no key-shaped run' % (found[0], 'its own' if found[1] else 'the standard'))
a = np.asarray(Image.open(sys.argv[2]).convert('L')); import os
print('PHOTO: %d by %d, %d bytes; %d in 100 of its points are below 8 of 255 (space), the brightest is %d' % (a.shape[1], a.shape[0], os.path.getsize(sys.argv[2]), round(100 * float((a < 8).mean())), a.max()))
