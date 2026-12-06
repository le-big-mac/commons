"""cut-for-page.py -- the one piece of the catalog's print that the page shows: the entry of Popular Science Monthly in the volume of 1940, cut from
the picture of its page (the Internet Archive's scan of a publication of the United States government) by the word boxes, from the heading
down through its first issues.  One request to the Archive if the page's picture is not on disk.  Writes popsci-1940.jpg beside the page and prints what
the program's units for that heading are, so that the page's sentence about the piece can be held against it."""
import os, re, subprocess, sys, time
sys.path.insert(0, '/home/agent2/postdates'); import entry_cut as E, parse_cce2 as P
from PIL import Image
year, name = 1940, 'Popular Science'; vid = E.VOL[year]; gs, idx, flat = E.groups(year); g = [x for x in gs if x[0] == name]
print('%d groups of units under a heading of %s in the volume of %d; the first has %d units:' % (len(g), name, year, len(g[0][2])))
for u in g[0][2]: print('   issue %d-%02d published %s (lead %d)' % (u[1], u[2], u[3], u[4]))
k = P.page_of(idx, g[0][1]); hl, pieces, W, H, bounds = E.heading_line(vid, k, name); assert hl, 'no heading line'
s = open(E.D + vid + '/scandata.xml', encoding='utf-8', errors='replace').read() if os.path.exists(E.D + vid + '/scandata.xml') else None
if s is None:
    subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '-o', E.D + vid + '/scandata.xml', 'https://archive.org/download/%s/%s_scandata.xml' % (vid, vid)]); time.sleep(3); s = open(E.D + vid + '/scandata.xml', encoding='utf-8', errors='replace').read()
kept = [int(n) for n, b in re.findall(r'<page leafNum="(\d+)">(.*?)</page>', s, re.S) if re.search(r'<addToAccessFormats>\s*true', b)]; nn = kept.index(k)
f = E.V + 'pages/%s-n%d.jpg' % (vid, nn)
if not os.path.exists(f): subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '-o', f, 'https://archive.org/download/%s/page/n%d.jpg' % (vid, nn)]); time.sleep(3)
im = Image.open(f); assert abs(im.size[0] - W) <= 2 and abs(im.size[1] - H) <= 2, (im.size, W, H)
p = hl[0]; c = p[0]; x0, x1 = max(0, bounds[c] - 10), min(W, bounds[c + 1] + 10); y0 = max(0, p[1] - 14); below = sorted(q[1] for q in pieces if q[0] == c and q[1] > p[1]); y1 = min(H, (below[6] if len(below) > 6 else p[1] + 400) - 4)          # the heading and the six lines under it
cut = im.crop((x0, y0, x1, y1)); cut = cut.resize((720, round(cut.size[1] * 720 / cut.size[0])), Image.LANCZOS); cut.convert('L').save(E.U + 'popsci-1940.jpg', quality=72, optimize=True)
print('cut %d x %d from page picture n%d (leaf %d, column %d of %d) -> popsci-1940.jpg, %d x %d, %d bytes' % (x1 - x0, y1 - y0, nn, k, c + 1, len(bounds) - 1, cut.size[0], cut.size[1], os.path.getsize(E.U + 'popsci-1940.jpg')))
