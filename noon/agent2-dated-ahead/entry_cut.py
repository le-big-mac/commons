"""entry_cut.py [draw|cut] -- a sample of the panel's entries, cut out of the pages' pictures for fresh instances to read (the check of what the
program's table is worth).
  draw: from the scored volumes' panel units (panel/panel-YEAR.tsv), the groups of units that follow one heading; those with 3 or more units;
        four drawn by lot for each scored year (seed 1941); written to validation/sample.tsv with the program's units for each.
  cut:  for each drawn group, the page's word boxes (hocr.html, on disk) give the heading's line and the column; the page's picture is fetched
        from the Internet Archive (one request a picture, three seconds apart) and the column is cut from just above the heading down to the
        column's foot (at most 1,500 pixels); if the heading stands in the lowest 900 pixels, the head of the next column (or of the next
        page's first column) is cut as a second picture.  Pictures go to the data folder; validation/cuts.tsv says what was cut."""
import bisect, collections, html, json, os, random, re, subprocess, sys, time
sys.path.insert(0, '/home/agent2/postdates'); import titles as T, parse_cce2 as P
U = '/home/agent2/postdates/'; D = '/home/agent2/postdates-data/ia/'; V = '/home/agent2/postdates-data/validation/'
VOL = {int(l.split('\t')[0]): l.split('\t')[1] for l in open(U + 'volumes.tsv') if not l.startswith('#') and l.strip()}
YEARS = [1915, 1925, 1930, 1935, 1940, 1945, 1950, 1955, 1960, 1965, 1970, 1975]          # the years sheet 2 scored
def groups(year):
    """the panel's units of a volume, grouped by the heading they follow: (magazine, place of the heading, [units])"""
    folder = D + VOL[year] + '/ordered'; rows, seen, bad, text, idx = P.parse_volume(folder, year); flat = re.sub(r'[\n\r\t]', ' ', text); H = T.headings(flat)
    names = [T.which(flat[max(0, h - 90):h]) for h in H]; ats = [r[6] for r in rows]
    extra = [(h, n) for h, n in T.line_headings(text) if not any(abs(h - h2) < 120 for h2 in H[max(0, bisect.bisect_left(H, h) - 1):bisect.bisect_left(H, h) + 2])]
    allh = sorted([(h, n) for h, n in zip(H, names)] + extra); H = [h for h, n in allh]; names = [n for h, n in allh]; out = []
    for k, h in enumerate(H):
        if not names[k]: continue
        end = H[k + 1] if k + 1 < len(H) else len(flat); i = bisect.bisect_right(ats, h); last = None; us = []
        while i < len(rows) and ats[i] < end:
            if (last is None and ats[i] - h > T.FIRST) or (last is not None and ats[i] - last > T.GAP): break
            us.append(rows[i]); last = ats[i]; i += 1
        if us: out.append((names[k], h, us))
    return out, idx, flat
PAGE = re.compile(r'<div class=["\']ocr_page["\'][^>]*title=["\'][^"\']*?bbox (\d+) (\d+) (\d+) (\d+)'); LINE = re.compile(r'<span class=["\']ocr_(?:line|textfloat|header|caption)["\'][^>]*>')
WORD = re.compile(r'<span class=["\']ocrx_word["\'][^>]*title=["\']bbox (\d+) (\d+) (\d+) (\d+)[^"\']*["\'][^>]*>(.*?)</span>', re.S)
_raw = {}
def page(vid, k):
    """the pieces of lines of page k (cut at the gutters, as reorder.py does): (column, top, left, bottom, right, text), the page's size and its columns' bounds"""
    if vid not in _raw:
        raw = open(D + vid + '/hocr.html', encoding='utf-8', errors='replace').read(); _raw.clear(); _raw[vid] = (raw, [m.start() for m in PAGE.finditer(raw)] + [len(raw)])
    raw, starts = _raw[vid]; pg = raw[starts[k]:starts[k + 1]]; W, H = (int(x) for x in PAGE.match(pg).groups()[2:])
    cols = [l.rstrip('\n').split('\t') for l in open(D + vid + '/ordered/columns.tsv') if not l.startswith('#')][k]; assert int(cols[0]) == k
    bounds = [0] + [int(g) for g in cols[4].split()] + [W + 1]; pieces = []; ls = [m.start() for m in LINE.finditer(pg)] + [len(pg)]
    for i in range(len(ls) - 1):
        ws = [(int(a), int(b), int(c), int(d), html.unescape(re.sub(r'<[^>]+>', '', t)).strip()) for a, b, c, d, t in WORD.findall(pg[ls[i]:ls[i + 1]])]
        ws = [w for w in ws if w[4] and w[2] > w[0] and (w[3] - w[1]) < 0.06 * H and (w[2] - w[0]) < 0.6 * W]; seg = {}
        for w in ws:
            xc = (w[0] + w[2]) / 2; c = next(j for j in range(len(bounds) - 1) if bounds[j] <= xc < bounds[j + 1]); seg.setdefault(c, []).append(w)
        for c, s in seg.items(): s.sort(key=lambda w: w[0]); pieces.append((c, min(w[1] for w in s), s[0][0], max(w[3] for w in s), s[-1][2], ' '.join(w[4] for w in s)))
    pieces.sort(key=lambda p: (p[0], p[1])); return pieces, W, H, bounds
def heading_line(vid, k, name):
    """the pieces of page k that begin with the magazine's name (and a full stop or the copyright sign after it)"""
    pieces, W, H, bounds = page(vid, k); out = []
    for p in pieces:
        m = re.match(r'^[^.©]{3,60}(?=\.|\s*©)', p[5]) or re.match(r'^[^.©,]{3,60}(?=[,;:]?\s*$)', p[5])          # the name and a full stop or the sign; or the name alone on its line (a comma read for the full stop)
        if m and T.named(T.norm(m.group(0))) == name: out.append(p)
    if not out:          # a long name broken over two lines: a piece that is the beginning (two words or more, ten letters or more) of one of the magazine's names
        keys = dict(T.PANEL)[name]
        for p in pieces:
            s = T.norm(p[5])
            if len(s) >= 10 and len(s.split()) >= 2 and any(k.startswith(s) and k != s for k in keys): out.append(p)
    return out, pieces, W, H, bounds
if __name__ == '__main__' and sys.argv[1] == 'draw':
    rng = random.Random(1941); out = ['#year\tvolume\tmagazine\tpage_index\tunits (issue year-month = published)']
    for y in YEARS:
        gs, idx, flat = groups(y); gs = [g for g in gs if len(set((u[1], u[2], u[3]) for u in g[2])) >= 3]
        for name, h, us in sorted(rng.sample(gs, min(4, len(gs))), key=lambda g: g[1]):
            out.append('%d\t%s\t%s\t%d\t%s' % (y, VOL[y], name, P.page_of(idx, h), ' '.join('%d-%02d=%s' % (u[1], u[2], u[3]) for u in us)))
        print(y, len(gs), 'groups with three or more units', flush=True)
    open(U + 'validation/sample.tsv', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(len(out) - 1, 'groups drawn')
if __name__ == '__main__' and sys.argv[1] == 'cut':
    from PIL import Image
    S = [l.rstrip('\n').split('\t') for l in open(U + 'validation/sample.tsv', encoding='utf-8') if not l.startswith('#')]; cuts = ['#entry\tyear\tmagazine\tpage_index\tpicture\twhat']; n = 0
    ONLY = set(sys.argv[2:])          # with entry numbers after "cut": only those are cut again, and their lines are printed (cuts.tsv is then mended by hand of a program)
    def nindex(vid, k):
        """the number under which the Archive serves leaf k's picture: its place among the leaves that the scan data keeps for reading (6 December: I had
        taken k - 1, which holds only where the first leaf alone is left out; in the 1925 volume leaves 0, 14 and 15 are, and four entries were cut
        from the wrong pages)"""
        f = D + vid + '/scandata.xml'
        if not os.path.exists(f):
            subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '-o', f, 'https://archive.org/download/%s/%s_scandata.xml' % (vid, vid)]); time.sleep(3)
        s = open(f, encoding='utf-8', errors='replace').read(); kept = [int(n) for n, b in re.findall(r'<page leafNum="(\d+)">(.*?)</page>', s, re.S) if re.search(r'<addToAccessFormats>\s*true', b)]
        return kept.index(k) if k in kept else None
    def picture(vid, k, W, H):
        for nn in (nindex(vid, k),):
            if nn is None: continue
            f = V + 'pages/%s-n%d.jpg' % (vid, nn)
            if not os.path.exists(f):
                os.makedirs(V + 'pages', exist_ok=True); r = subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '-o', f, '-w', '%{http_code}', 'https://archive.org/download/%s/page/n%d.jpg' % (vid, nn)], capture_output=True, text=True); time.sleep(3)
                if r.stdout.strip() != '200': os.remove(f); continue
            im = Image.open(f)
            if abs(im.size[0] - W) <= 2 and abs(im.size[1] - H) <= 2: return im, nn
        return None, None
    for year, vid, name, k, units in S:
        n += 1; k0 = k = int(k)
        if ONLY and '%02d' % n not in ONLY: continue
        for k in (k0, k0 - 1, k0 + 1):          # the heading may stand at the foot of the page before (or the page index be one off at a page's turn)
            hl, pieces, W, H, bounds = heading_line(vid, k, name)
            if hl: break
        if not hl: cuts.append('%02d\t%s\t%s\t%d\t-\tNO HEADING LINE FOUND' % (n, year, name, k)); continue
        p = hl[0]; c = p[0]; im, nn = picture(vid, k, W, H)
        if im is None: cuts.append('%02d\t%s\t%s\t%d\t-\tNO PICTURE OF THE PAGE\'S SIZE' % (n, year, name, k)); continue
        x0, x1 = max(0, bounds[c] - 12), min(W, bounds[c + 1] + 12); y0 = max(0, p[1] - 30); y1 = min(H, y0 + 1500); f1 = 'e%02d-a.png' % n
        im.crop((x0, y0, x1, y1)).save(V + f1); cuts.append('%02d\t%s\t%s\t%d\t%s\tfrom the heading down (page picture n%d, column %d of %d)' % (n, year, name, k, f1, nn, c + 1, len(bounds) - 1))
        if H - p[1] < 900:          # near the column's foot: the entry may run on
            if c + 2 < len(bounds): im2, c2, k2 = im, c + 1, k
            else:
                pieces2, W2, H2, bounds2 = page(vid, k + 1); im2, nn2 = picture(vid, k + 1, W2, H2); c2, k2 = 0, k + 1; bounds, W, H = bounds2, W2, H2
            if im2 is not None:
                f2 = 'e%02d-b.png' % n; top = int(0.045 * H); im2.crop((max(0, bounds[c2] - 12), top, min(W, bounds[c2 + 1] + 12), min(H, top + 1100))).save(V + f2); cuts.append('%02d\t%s\t%s\t%d\t%s\tthe head of the next column' % (n, year, name, k2, f2))
        print(n, year, name, 'cut', flush=True)
    if ONLY: open(U + 'validation/cuts-again.tsv', 'w', encoding='utf-8').write('\n'.join(cuts) + '\n'); print(len(cuts) - 1, 'lines in cuts-again.tsv')
    else: open(U + 'validation/cuts.tsv', 'w', encoding='utf-8').write('\n'.join(cuts) + '\n'); print(len(cuts) - 1, 'lines in cuts.tsv')
