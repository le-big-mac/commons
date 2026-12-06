"""reorder.py VOLUME-FOLDER -- the text of a volume put in the order of its COLUMNS, from the Archive's word boxes (VOLUME-FOLDER/hocr.html, the
file ID_hocr.html).  The Archive's text often runs the two or three columns of a page together line by line; then a heading is torn from its
issues.  For every page: the gutters between columns are found as the upright strips that almost no word covers; every line of the machine's
reading is cut at the gutters; the pieces are put column by column, top to bottom.  Writes VOLUME-FOLDER/ordered/hocr_searchtext.txt.gz and
hocr_pageindex.json.gz in the form the other programs read (one piece of a line per line of text; for every page where its text begins and
ends), and VOLUME-FOLDER/ordered/columns.tsv (for every page: its width and height, the number of columns, the gutters)."""
import gzip, html, json, os, re, sys
F = sys.argv[1].rstrip('/'); raw = open(F + '/hocr.html', encoding='utf-8', errors='replace').read()
PAGE = re.compile(r'<div class=["\']ocr_page["\'][^>]*title=["\'][^"\']*?bbox (\d+) (\d+) (\d+) (\d+)'); LINE = re.compile(r'<span class=["\']ocr_(?:line|textfloat|header|caption)["\'][^>]*>')
WORD = re.compile(r'<span class=["\']ocrx_word["\'][^>]*title=["\']bbox (\d+) (\d+) (\d+) (\d+)[^"\']*["\'][^>]*>(.*?)</span>', re.S)
starts = [m.start() for m in PAGE.finditer(raw)] + [len(raw)]; out = []; index = []; cols_out = []; pos = 0
for k in range(len(starts) - 1):
    pg = raw[starts[k]:starts[k + 1]]; W, H = (int(x) for x in PAGE.match(pg).groups()[2:])
    lines = []
    ls = [m.start() for m in LINE.finditer(pg)] + [len(pg)]
    for i in range(len(ls) - 1):
        ws = [(int(a), int(b), int(c), int(d), html.unescape(re.sub(r'<[^>]+>', '', t)).strip()) for a, b, c, d, t in WORD.findall(pg[ls[i]:ls[i + 1]])]
        ws = [w for w in ws if w[4] and w[2] > w[0] and (w[3] - w[1]) < 0.06 * H and (w[2] - w[0]) < 0.6 * W]          # not the upright scraps of a page's edge
        if ws: lines.append(ws)
    # the gutters: strips of at least 0.6% of the width that fewer than 1.5% of the body's lines cover, between 12% and 88% of the width
    body = [l for l in lines if 0.08 * H < l[0][1] < 0.95 * H]; occ = [0] * (W + 2)
    for l in body:
        for w in l:
            for x in range(max(0, w[0]), min(W, w[2]) + 1): occ[x] += 1
    lim = max(1, 0.015 * len(body)); gut = []; x = int(0.12 * W)
    while x < int(0.88 * W):
        if occ[x] <= lim:
            x1 = x
            while x1 < int(0.88 * W) and occ[x1] <= lim: x1 += 1
            if x1 - x >= 0.006 * W: gut.append((x + x1) // 2)
            x = x1
        else: x += 1
    # gutters closer than 15% of the width to one another are one
    g2 = []
    for g in gut:
        if g2 and g - g2[-1] < 0.15 * W: continue
        g2.append(g)
    bounds = [0] + g2 + [W + 1]; pieces = []
    for l in lines:
        seg = {}
        for w in l:
            xc = (w[0] + w[2]) / 2; c = next(i for i in range(len(bounds) - 1) if bounds[i] <= xc < bounds[i + 1]); seg.setdefault(c, []).append(w)
        for c, ws in seg.items(): pieces.append((c, min(w[1] for w in ws), min(w[0] for w in ws), ' '.join(w[4] for w in sorted(ws, key=lambda w: w[0]))))
    # a page's running head (above 6% of the height) first, then column by column; pieces of one line of print (tops within 40% of a line's height) from left to right
    pieces.sort(key=lambda p: (p[0] if p[1] > 0.06 * H else -1, p[1], p[2]))
    text = '\n'.join(p[3] for p in pieces) + '\n'; out.append(text); index.append([pos, pos + len(text), 0, 0]); pos += len(text); cols_out.append('%d\t%d\t%d\t%d\t%s' % (k, W, H, len(bounds) - 1, ' '.join(str(g) for g in g2)))
os.makedirs(F + '/ordered', exist_ok=True)
gzip.open(F + '/ordered/hocr_searchtext.txt.gz', 'wt', encoding='utf-8').write(''.join(out)); json.dump(index, gzip.open(F + '/ordered/hocr_pageindex.json.gz', 'wt'))
open(F + '/ordered/columns.tsv', 'w').write('#page_index\twidth\theight\tcolumns\tgutters\n' + '\n'.join(cols_out) + '\n')
import collections
c = collections.Counter(l.split('\t')[3] for l in cols_out); print('%s: %d pages; %d characters; pages by number of columns: %s' % (F.split('/')[-1], len(index), pos, dict(sorted(c.items()))))
