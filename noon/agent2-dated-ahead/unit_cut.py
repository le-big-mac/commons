"""unit_cut.py [draw|cut] -- the check the checker named at its second look: units of the count of ALL issues held against the print.
  draw: five units by lot (seed 1909) from each of the fourteen volumes' units as the mended parser has them (rows2/rows-YEAR.tsv); written to
        validation/sample-units.tsv with the program's reading of each.
  cut:  a unit's place in the machine's text is a word of its page (the page's text and its word boxes are the same words in the same order:
        the program stops if they are not); the page's picture is fetched from the Internet Archive (one request a picture, three seconds
        apart, unless it is already on the disk); the column is cut from four lines above the word's line to four below it, the word is
        underlined in red and an arrow is set in the margin beside its line.  Pictures go to the data folder (units/uNN.png);
        validation/cuts-units.tsv says what was cut.  The pictures show nothing of the program's reading."""
import html, os, random, re, subprocess, sys, time
sys.path.insert(0, '/home/agent2/postdates'); import parse_cce2 as P
U = '/home/agent2/postdates/'; D = '/home/agent2/postdates-data/ia/'; V = '/home/agent2/postdates-data/validation/'; O = '/home/agent2/postdates-data/units/'
VOL = {int(l.split('\t')[0]): l.split('\t')[1] for l in open(U + 'volumes.tsv') if not l.startswith('#') and l.strip() and l.rstrip('\n').split('\t')[2] == 'scored'}
PAGE = re.compile(r'<div class=["\']ocr_page["\'][^>]*title=["\'][^"\']*?bbox (\d+) (\d+) (\d+) (\d+)'); LINE = re.compile(r'<span class=["\']ocr_(?:line|textfloat|header|caption)["\'][^>]*>')
WORD = re.compile(r'<span class=["\']ocrx_word["\'][^>]*title=["\']bbox (\d+) (\d+) (\d+) (\d+)[^"\']*["\'][^>]*>(.*?)</span>', re.S)
if sys.argv[1] == 'draw':
    rng = random.Random(1909); out = ['#unit\tyear\tvolume\tpage_index\tat\tissue (year-month)\tpublished\tlead_days']; n = 0
    for y in sorted(VOL):
        rows = [l.rstrip('\n').split('\t') for l in open(U + 'rows2/rows-%d.tsv' % y) if not l.startswith('#')]
        for r in sorted(rng.sample(rows, 5), key=lambda r: int(r[6])): n += 1; out.append('u%02d\t%d\t%s\t%s\t%s\t%s-%02d\t%s\t%s' % (n, y, VOL[y], r[7], r[6], r[1], int(r[2]), r[3], r[4]))
    open(U + 'validation/sample-units.tsv', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(n, 'units drawn from', len(VOL), 'volumes')
if sys.argv[1] == 'cut':
    from PIL import Image, ImageDraw
    os.makedirs(O, exist_ok=True); os.makedirs(V + 'pages', exist_ok=True); cuts = ['#unit\tyear\tpage_index\tpicture\twhat']; raws = {}
    def nindex(vid, k):          # the number under which the Archive serves leaf k's picture: its place among the leaves kept for reading
        f = D + vid + '/scandata.xml'
        if not os.path.exists(f): subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '-o', f, 'https://archive.org/download/%s/%s_scandata.xml' % (vid, vid)]); time.sleep(3)
        s = open(f, encoding='utf-8', errors='replace').read(); kept = [int(n) for n, b in re.findall(r'<page leafNum="(\d+)">(.*?)</page>', s, re.S) if re.search(r'<addToAccessFormats>\s*true', b)]
        return kept.index(k) if k in kept else None
    for l in open(U + 'validation/sample-units.tsv', encoding='utf-8'):
        if l.startswith('#'): continue
        code, year, vid, k, at = l.rstrip('\n').split('\t')[:5]; k, at = int(k), int(at)
        if vid not in raws:
            raws.clear(); text, idx = P.load(D + vid); raw = open(D + vid + '/hocr.html', encoding='utf-8', errors='replace').read(); raws[vid] = (text, idx, raw, [m.start() for m in PAGE.finditer(raw)] + [len(raw)])
        text, idx, raw, starts = raws[vid]; assert idx[k][0] <= at < idx[k][1], (code, 'the unit is not on its page')
        toks = [(m.start() + idx[k][0], m.group(0)) for m in re.finditer(r'\S+', text[idx[k][0]:idx[k][1]])]; ti = max(i for i, (s, w) in enumerate(toks) if s <= at)
        pg = raw[starts[k]:starts[k + 1]]; W, H = (int(x) for x in PAGE.match(pg).groups()[2:]); words = []; ls = [m.start() for m in LINE.finditer(pg)] + [len(pg)]
        for i in range(len(ls) - 1):
            for a, b, c, d, t in WORD.findall(pg[ls[i]:ls[i + 1]]):
                t = html.unescape(re.sub(r'<[^>]+>', '', t)).strip()
                if t: words.append((int(a), int(b), int(c), int(d), t, i))
        assert [w[4] for w in words] == [w for s, w in toks], (code, 'the page\'s text and its word boxes are not the same words')
        x0, y0, x1, y1, word, line = words[ti]; cols = [c.rstrip('\n').split('\t') for c in open(D + vid + '/ordered/columns.tsv') if not c.startswith('#')][k]; bounds = [0] + [int(g) for g in cols[4].split()] + [W + 1]
        xc = (x0 + x1) / 2; c = next(j for j in range(len(bounds) - 1) if bounds[j] <= xc < bounds[j + 1]); lh = max(18, y1 - y0); nn = nindex(vid, k)
        if nn is None: cuts.append('%s\t%s\t%d\t-\tNO PICTURE NUMBER FOR THE LEAF' % (code, year, k)); continue
        f = V + 'pages/%s-n%d.jpg' % (vid, nn)
        if not os.path.exists(f):
            r = subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '-o', f, '-w', '%{http_code}', 'https://archive.org/download/%s/page/n%d.jpg' % (vid, nn)], capture_output=True, text=True); time.sleep(3)
            if r.stdout.strip() != '200':
                time.sleep(3); r = subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '-o', f, '-w', '%{http_code}', 'https://archive.org/download/%s/page/n%d.jpg' % (vid, nn)], capture_output=True, text=True); time.sleep(3)          # the Archive sometimes answers at a second asking
            if r.stdout.strip() != '200': os.remove(f); cuts.append('%s\t%s\t%d\t-\tTHE PICTURE DID NOT COME (%s)' % (code, year, k, r.stdout.strip())); continue
        im = Image.open(f).convert('RGB')
        if abs(im.size[0] - W) > 2 or abs(im.size[1] - H) > 2: cuts.append('%s\t%s\t%d\t-\tTHE PICTURE IS NOT OF THE PAGE\'S SIZE' % (code, year, k)); continue
        cx0, cx1 = max(0, bounds[c] - 14), min(W, bounds[c + 1] + 14); cy0, cy1 = max(0, int(y0 - 5.5 * lh)), min(H, int(y1 + 5.5 * lh)); piece = im.crop((cx0, cy0, cx1, cy1)); M = 70
        out = Image.new('RGB', (piece.size[0] + M, piece.size[1]), 'white'); out.paste(piece, (M, 0)); d = ImageDraw.Draw(out); ym = (y0 + y1) // 2 - cy0
        d.line((x0 - cx0 + M, y1 - cy0 + 3, x1 - cx0 + M, y1 - cy0 + 3), fill=(220, 30, 30), width=4); d.polygon([(12, ym - 16), (12, ym + 16), (56, ym)], fill=(220, 30, 30))
        out.save(O + code + '.png'); cuts.append('%s\t%s\t%d\t%s.png\tthe word %s, underlined, with five lines above and below (page picture n%d, column %d of %d)' % (code, year, k, code, word, nn, c + 1, len(bounds) - 1)); print(code, year, 'cut', flush=True)
    open(U + 'validation/cuts-units.tsv', 'w', encoding='utf-8').write('\n'.join(cuts) + '\n'); print(len(cuts) - 1, 'lines in cuts-units.tsv;', sum(1 for c in cuts[1:] if c.split('\t')[3] != '-'), 'pictures')
