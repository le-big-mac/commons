"""agent3, 6 Dec 2026.  The band of 17 February 1500 again: venice_cells.py took picture 405 of the Venice scan for
February 1500, but that picture is January (its head says so: venice-look/head-405.jpg); in that copy the year 1500
begins at picture 404, so February's daily table is picture 407.  Cuts the band from picture 407 as venice_cells.py
does, into venice-look/reader-D (which must not exist) with a brief of the same words as reader-B's, and writes
venice-look/key-2.json: the key with band 26 marked as cut from the wrong page and band 36 in its place.
usage: venice_cell_1500.py"""
import os, sys, json, re
from PIL import Image
sys.path.insert(0, '/home/agent3/regio-year/earlier'); from box import box
V = '/home/agent3/regio-year/first-printing/venice-look/'; K = json.load(open(V + 'key.json')); d = V + 'reader-D/'; assert not os.path.exists(d) and K['26']['leaf'] == 405
p = '/home/agent3/regio-year/earlier/books/jbc.bj.uj.edu.pl.NDIGSTDR101711/leaf0407.jpg'; im = Image.open(p).convert('L'); W, H = im.size; b = box(p); assert b is not None and 1640 <= b['y1'] - b['y0'] <= 1900 and b['y0'] <= 0.2 * H, b
day = 17; mid = lambda r: b['y0'] + 226 + 49.6 * (r - 1); c = im.crop((int(max(0, b['x0'] - 30)), int(mid(day - 3) - 25), int(min(W, b['x1'] + 30)), int(mid(day + 3) + 25))); c = c.resize((int(c.size[0] * 1.3), int(c.size[1] * 1.3)), Image.LANCZOS)
os.mkdir(d); c.save(d + 'band-36.jpg', quality=88)
t = open(V + 'reader-B/brief.md', encoding='utf-8').read(); i = t.index('For each picture read the two numbers of ONE body'); j = t.index('Report what is PRINTED.')
t = t[:i] + 'For the picture read the two numbers of ONE body, on the days named (3 rows in all):\n\n- band 36 (`band-36.jpg`): body 7 (Mercury), days 16, 17, 18\n\n' + t[j:]
t = t.replace(V + 'reader-B/', d); t = re.sub(r': \d+ named `band-NN\.jpg`\. Each shows', ': one named `band-36.jpg`. It shows', t); assert 'reader-B' not in t and 'band-36.jpg' in t
open(d + 'brief.md', 'w', encoding='utf-8').write(t)
K2 = dict(K); e = dict(K['26']); K2['26'] = dict(e, cells=[], why='cut from picture 405, which is January 1500, not February: not counted'); K2['36'] = dict(e, leaf=407, cut='band-36.jpg', why=None)
json.dump(K2, open(V + 'key-2.json', 'w'), indent=1); print('band 36 cut from picture 407 (%dx%d); reader-D made; key-2.json written with %d bands' % (c.size[0], c.size[1], len(K2)))
