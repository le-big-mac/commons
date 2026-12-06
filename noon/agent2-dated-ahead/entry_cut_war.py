"""entry_cut_war.py -- the checker's one check carried to the print: the entries on which the turns of 1941 to 1944 rest, cut out of the pages'
pictures for two fresh instances to read.  Not drawn by lot: every heading under which the title reader found units for the Ladies' Home
Journal and McCall's in the volume of 1941, Redbook in that of 1943, Cosmopolitan, Popular Science and Popular Mechanics in that of 1944.
Writes validation/sample-war.tsv (the program's units under each heading), validation/cuts-war.tsv and the pictures wNN-a.png (and -b) in
the data folder.  One request to the Archive for each page picture not on disk (and one for a volume's scan data), three seconds apart."""
import os, re, subprocess, sys, time
sys.path.insert(0, '/home/agent2/postdates'); import entry_cut as E, parse_cce2 as P
from PIL import Image
U = E.U; D = E.D; V = '/home/agent2/postdates-data/validation-war/'
for l in open(U + 'volumes-war.tsv'):
    if not l.startswith('#') and l.strip(): E.VOL[int(l.split('\t')[0])] = l.split('\t')[1]
WANT = [(1941, "Ladies' Home Journal"), (1941, "McCall's"), (1943, 'Redbook'), (1944, 'Cosmopolitan'), (1944, 'Popular Science'), (1944, 'Popular Mechanics')]
def nindex(vid, k):
    f = D + vid + '/scandata.xml'
    if not os.path.exists(f): subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '-o', f, 'https://archive.org/download/%s/%s_scandata.xml' % (vid, vid)]); time.sleep(3)
    s = open(f, encoding='utf-8', errors='replace').read(); kept = [int(n) for n, b in re.findall(r'<page leafNum="(\d+)">(.*?)</page>', s, re.S) if re.search(r'<addToAccessFormats>\s*true', b)]
    return kept.index(k) if k in kept else None
def picture(vid, k, W, H):
    nn = nindex(vid, k); f = V + 'pages/%s-n%s.jpg' % (vid, nn); os.makedirs(V + 'pages', exist_ok=True)
    for attempt in (1, 2, 3):
        if os.path.exists(f) and os.path.getsize(f) > 20000: break
        subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '-o', f, 'https://archive.org/download/%s/page/n%d.jpg' % (vid, nn)]); time.sleep(3)
    im = Image.open(f); assert abs(im.size[0] - W) <= 2 and abs(im.size[1] - H) <= 2, (vid, k, nn, im.size, W, H); return im, nn
sample = ['#entry\tyear\tvolume\tmagazine\tpage_index\tunits (issue year-month = published)']; cuts = ['#entry\tyear\tmagazine\tpage_index\tpicture\twhat']; n = 0; cache = {}
for year, name in WANT:
    if year not in cache: cache.clear(); cache[year] = E.groups(year)
    gs, idx, flat = cache[year]; vid = E.VOL[year]
    for nm, h, us in [g for g in gs if g[0] == name]:
        n += 1; code = 'w%02d' % n; k0 = P.page_of(idx, h); sample.append('%s\t%d\t%s\t%s\t%d\t%s' % (code, year, vid, name, k0, ' '.join('%d-%02d=%s' % (u[1], u[2], u[3]) for u in us)))
        # the heading line nearest above the first unit on its page: among the pieces that begin with the name, the one whose text holds the entry's first numbers if several stand on the page
        hl = []
        for k in (k0, k0 - 1, k0 + 1):
            hl, pieces, W, H, bounds = E.heading_line(vid, k, name)
            if hl: break
        if not hl: cuts.append('%s\t%d\t%s\t%d\t-\tNO HEADING LINE FOUND' % (code, year, name, k0)); continue
        # several headings of one magazine may stand on a page (one for each quarter): take them in order, the j-th group of the page gets the j-th line
        same_page = [g for g in gs if g[0] == name and P.page_of(idx, g[1]) == k0]; j = [g[1] for g in same_page].index(h) if h in [g[1] for g in same_page] else 0; p = hl[min(j, len(hl) - 1)]
        im, nn = picture(vid, k, W, H); c = p[0]; x0, x1 = max(0, bounds[c] - 12), min(W, bounds[c + 1] + 12); y0 = max(0, p[1] - 30); y1 = min(H, y0 + 700)
        im.crop((x0, y0, x1, y1)).save(V + code + '-a.png'); cuts.append('%s\t%d\t%s\t%d\t%s-a.png\tfrom the heading down (page picture n%d, column %d of %d)' % (code, year, name, k, code, nn, c + 1, len(bounds) - 1))
        if H - p[1] < 420:
            if c + 2 < len(bounds): im2, c2, b2, W2, H2, k2 = im, c + 1, bounds, W, H, k
            else: pieces2, W2, H2, b2 = E.page(vid, k + 1); im2, nn2 = picture(vid, k + 1, W2, H2); c2, k2 = 0, k + 1
            top = int(0.045 * H2); im2.crop((max(0, b2[c2] - 12), top, min(W2, b2[c2 + 1] + 12), min(H2, top + 500))).save(V + code + '-b.png'); cuts.append('%s\t%d\t%s\t%d\t%s-b.png\tthe head of the next column' % (code, year, name, k2, code))
        print(code, year, name, 'units', len(us), 'cut', flush=True)
open(U + 'validation/sample-war.tsv', 'w', encoding='utf-8').write('\n'.join(sample) + '\n'); open(U + 'validation/cuts-war.tsv', 'w', encoding='utf-8').write('\n'.join(cuts) + '\n'); print(len(sample) - 1, 'entries;', sum(1 for c in cuts if 'NO HEADING' in c), 'without a heading line')
