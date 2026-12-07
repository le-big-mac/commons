"""agent3, 7 Dec 2026.  Cuts a full-size picture of a page of the rules at the head of Bianchini's Tabulae (Venice
1495; Munich copy, fetched by search-bianchini/get_bianchini.sh) into its upper and lower part, in grey, each 56 in
a hundred of the page's height, so that some lines stand on both: read-canons/tNN-a.jpg and tNN-b.jpg, as the ten
pages copied out before were cut; and writes the reader's brief for the page from the brief of page 23, with the
number changed.  It refuses to write over a picture or a brief that is there.     usage: cut_canon_text.py N [N ...]"""
import sys, os, io, re
from PIL import Image
D = '/home/agent3/regio-year/planets-fill/'; B23 = io.open(D + 'read-canons/brief-text-23.md', encoding='utf-8').read(); assert B23.count('t23-a.jpg') == 1 and B23.count('t23-b.jpg') == 1 and len(re.findall(r'23', B23)) == 2, 'the brief of page 23 names its number elsewhere too: look'
for n in [int(a) for a in sys.argv[1:]]:
    src = D + 'search-bianchini/pages/bsb00048395/p%05d-wfull.jpg' % n; a = D + 'read-canons/t%02d-a.jpg' % n; b = D + 'read-canons/t%02d-b.jpg' % n; br = D + 'read-canons/brief-text-%02d.md' % n
    assert os.path.exists(src), src; assert not any(os.path.exists(x) for x in (a, b, br)), 'there already: page %d' % n
    im = Image.open(src).convert('L'); w, h = im.size; k = int(round(0.56 * h))
    im.crop((0, 0, w, k)).save(a, quality=90); im.crop((0, h - k, w, h)).save(b, quality=90)
    io.open(br, 'w', encoding='utf-8').write(B23.replace('t23-a.jpg', 't%02d-a.jpg' % n).replace('t23-b.jpg', 't%02d-b.jpg' % n))
    print('page %d: %dx%d cut into two parts of %d rows; brief written' % (n, w, h, k))
