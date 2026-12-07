"""unit_cut2.py -- unit_cut.py MENDED after sheet 2 was sealed with it, for the units it gave up.  One fault: for many catalogs the Archive
answers the request for one page's span of ID_hocr.html with the WHOLE file (the request for a span is not honoured there), and the sealed
cutter then held the whole file's words against one page's text and gave the unit up ("not word for word").  Here, where what came is
longer than the span asked for, the page's span of bytes is taken out of it.  Nothing else is changed.  It cuts only the units that
validation/cuts.tsv (the sealed cutter's) marks as not cut, and writes validation/cuts-2.tsv.  What follows is the sealed cutter's own
description.

unit_cut.py -- the units drawn for the class check (check/class-check-units.tsv), cut from the pictures of their pages for readers.

A unit is a place in a catalog's machine-read text (ID_djvu.txt).  To find it on its page: the same catalog's page-wise text
(ID_hocr_searchtext.txt.gz) and its index of pages (ID_hocr_pageindex.json.gz: for each page the span of its characters and the span of
its bytes in ID_hocr.html) are fetched; the forty characters before the unit and the thirty after it, blanks left out, are looked for in
that text, blanks left out; the page's part of ID_hocr.html (the words with their boxes) is fetched alone, by a request for that span of
bytes; the page's words must be the page's text word for word, or the unit is given up.  The word that names the packet is underlined
in red on the page's picture (the picture's number is the leaf's place among the leaves that ID_scandata.xml keeps for reading), an
arrow is set in the margin, and the picture is cut from five lines above to five below, a thousand dots to each side.
One request in three seconds; at most five requests a unit.  Pictures go to the data folder (units/pNN.png); validation/cuts.tsv says
what was cut or why not.  The pictures show nothing of the program's reading."""
import gzip, html, json, os, re, subprocess, sys, time
U = '/home/agent2/pansy/'; D = '/home/agent2/pansy-data/'
PAGE = re.compile(r'<div class=["\']ocr_page["\'][^>]*title=["\'][^"\']*?bbox (\d+) (\d+) (\d+) (\d+)'); WORD = re.compile(r'<span class=["\']ocrx_word["\'][^>]*title=["\']bbox (\d+) (\d+) (\d+) (\d+)[^"\']*["\'][^>]*>(.*?)</span>', re.S)
def get(url, out, rng=None):
    if os.path.exists(out) and os.path.getsize(out) > 0: return '200'
    for k in (0, 1):
        r = subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '180', '--max-filesize', '90000000', '-o', out, '-w', '%{http_code}'] + (['-r', rng] if rng else []) + [url], capture_output=True, text=True); time.sleep(3); code = r.stdout.strip()
        if code in ('200', '206'): return '200'
        if os.path.exists(out): os.remove(out)
        if code not in ('500', '502', '503', '404'): break
    return code
def nospace(s):
    idx = [k for k, ch in enumerate(s) if not ch.isspace()]; return ''.join(s[k] for k in idx), idx
if __name__ == '__main__':
    from PIL import Image, ImageDraw
    cuts = ['#unit\tyear\tcatalog\tpicture\twhat']; already = {l.split('\t')[0] for l in open(U + 'validation/cuts.tsv', encoding='utf-8') if not l.startswith('#') and l.split('\t')[3] != '-'}
    for l in open(U + 'check/class-check-units.tsv', encoding='utf-8'):
        if l.startswith('#') or l.split('\t')[0] in already: continue
        n, year, i, p, cents, kind = l.rstrip('\n').split('\t'); p = int(p); d = D + 'ia/' + i + '/'; os.makedirs(d, exist_ok=True); base = 'https://archive.org/download/%s/%s_' % (i, i)
        def give_up(why): cuts.append('%s\t%s\t%s\t-\t%s' % (n, year, i, why)); print(n, year, why, flush=True)
        if get(base + 'hocr_searchtext.txt.gz', d + 'searchtext.gz') != '200' or get(base + 'hocr_pageindex.json.gz', d + 'pageindex.gz') != '200' or get(base + 'scandata.xml', d + 'scandata.xml') != '200': give_up('THE CATALOG\'S PAGE-WISE TEXT, INDEX OR SCAN DATA DID NOT COME'); continue
        flat = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()); st = gzip.open(d + 'searchtext.gz', 'rt', encoding='utf-8', errors='replace').read(); idx = json.load(gzip.open(d + 'pageindex.gz'))
        a, ai = nospace(flat[max(0, p - 40):p]); b, bi = nospace(flat[p:p + 30]); s, si = nospace(st); hits = [m.start() for m in re.finditer(re.escape(a + b), s)]
        if len(hits) != 1: give_up('THE UNIT\'S WORDS STAND %d TIMES IN THE PAGE-WISE TEXT' % len(hits)); continue
        at = si[hits[0] + len(a)]; k = next((j for j, pg in enumerate(idx) if pg[0] <= at < pg[1]), None)
        if k is None: give_up('NO PAGE FOR THE UNIT\'S PLACE'); continue
        hf = d + 'hocr-page-%d.html' % k
        if get(base + 'hocr.html', hf, '%d-%d' % (idx[k][2], idx[k][3] - 1)) != '200': give_up('THE PAGE\'S WORD BOXES DID NOT COME'); continue
        raw = open(hf, 'rb').read()
        if len(raw) > (idx[k][3] - idx[k][2]) + 16: raw = raw[idx[k][2]:idx[k][3]]          # the whole file came: take the page's span out of it
        pg = raw.decode('utf-8', errors='replace'); m = PAGE.search(pg)
        if not m: give_up('NO PAGE BOX IN THE WORD BOXES'); continue
        W, H = int(m.group(3)), int(m.group(4)); words = [(int(x0), int(y0), int(x1), int(y1), html.unescape(re.sub(r'<[^>]+>', '', t)).strip()) for x0, y0, x1, y1, t in WORD.findall(pg)]; words = [w for w in words if w[4]]
        toks = [(mm.start() + idx[k][0], mm.group(0)) for mm in re.finditer(r'\S+', st[idx[k][0]:idx[k][1]])]
        if [w[4] for w in words] != [w for s_, w in toks]: give_up('THE PAGE\'S WORDS ARE NOT THE PAGE\'S TEXT WORD FOR WORD'); continue
        ti = max(j for j, (s_, w) in enumerate(toks) if s_ <= at); x0, y0, x1, y1, word = words[ti]
        sc = open(d + 'scandata.xml', encoding='utf-8', errors='replace').read(); kept = [int(a_) for a_, b_ in re.findall(r'<page leafNum="(\d+)">(.*?)</page>', sc, re.S) if re.search(r'<addToAccessFormats>\s*true', b_)]
        if k not in kept: give_up('THE LEAF IS NOT AMONG THOSE KEPT FOR READING'); continue
        nn = kept.index(k); pf = D + 'pages/%s-n%d.jpg' % (i, nn)
        if get('https://archive.org/download/%s/page/n%d.jpg' % (i, nn), pf) != '200': give_up('THE PAGE\'S PICTURE DID NOT COME'); continue
        im = Image.open(pf).convert('RGB')
        if abs(im.size[0] - W) > 3 or abs(im.size[1] - H) > 3: give_up('THE PICTURE IS NOT OF THE PAGE\'S SIZE (%dx%d against %dx%d)' % (im.size + (W, H))); continue
        lh = max(18, y1 - y0); cx0, cx1 = max(0, x0 - 1000), min(W, x1 + 1000); cy0, cy1 = max(0, int(y0 - 5.5 * lh)), min(H, int(y1 + 5.5 * lh)); piece = im.crop((cx0, cy0, cx1, cy1)); M = 70
        out = Image.new('RGB', (piece.size[0] + M, piece.size[1]), 'white'); out.paste(piece, (M, 0)); dr = ImageDraw.Draw(out); ym = (y0 + y1) // 2 - cy0
        dr.line((x0 - cx0 + M, y1 - cy0 + 3, x1 - cx0 + M, y1 - cy0 + 3), fill=(220, 30, 30), width=4); dr.polygon([(12, ym - 16), (12, ym + 16), (56, ym)], fill=(220, 30, 30))
        out.save(D + 'units/p%s.png' % n); cuts.append('%s\t%s\t%s\tp%s.png\tthe word %s, underlined, with five lines above and below (page picture n%d)' % (n, year, i, n, word, nn)); print(n, year, 'cut', flush=True)
    open(U + 'validation/cuts-2.tsv', 'w', encoding='utf-8').write('\n'.join(cuts) + '\n'); print(len(cuts) - 1, 'units;', sum(1 for c in cuts[1:] if c.split('\t')[3] != '-'), 'pictures')
