"""eye-make.py OUTDIR -- the eye check: for a list of pairs of days (comparison T, 1792 against 1816), a strip of each scan's page
picture at the day, with a thin red frame round the number (the frame stands off the ink), put on sheets of six items for a reader
who is told nothing of what the program read.  The text file's page k is the picture of the k-th leaf that the scan's own list
(scandata.xml) keeps for reading, which is not always leaf k.  Writes OUTDIR/sheet-NN.png, OUTDIR/key.csv (item, kind, group, the program's two readings: NOT for
the reader) and OUTDIR/items.txt (the items' numbers only).  Items: every pair one day later or earlier, and as many pairs that the
program calls the same, drawn at random from the great old days (seed 1), in one shuffled order."""
import sys, os, re, csv, random, json, xml.etree.ElementTree as ET
sys.path.insert(0, '/home/agent2/fairs'); sys.path.insert(0, '/home/agent2/wear'); import fairlib as F, feasts, ia
from PIL import Image, ImageDraw
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
TX = '/home/agent2/fairs-data/texts/'; PX = '/home/agent2/fairs-data/pictures/'
ED = {'A': 'bim_eighteenth-century_owens-new-book-of-fairs_owen-w-william_1792', 'B': 'newbookoffairs00owen'}
def squash(s): return re.sub(r'[^a-z0-9]', '', s.replace('ſ', 's').lower())
def leaves(ident):
    """[(width, height, [(word, l, b, r, t)])] and, for searching, each leaf's squashed text with the word index of every character"""
    L = []
    for ev, el in ET.iterparse(TX + ident + '/djvu.xml', events=('end',)):
        if el.tag == 'OBJECT':
            ws = []
            for w in el.iter('WORD'):
                c = [int(x) for x in w.get('coords').split(',')[:4]]; ws.append((w.text or '', c[0], c[1], c[2], c[3]))
            s = []; idx = []
            for n, w in enumerate(ws):
                q = squash(w[0]); s.append(q); idx += [n] * len(q)
            L.append((int(el.get('width')), int(el.get('height')), ws, ''.join(s), idx)); el.clear()
    return L
def locate(L, toks, i):
    """the leaf and the word box of token i (a day): by the words before it, three, then two, then with the word after"""
    day = toks[i][3]
    for nb, na in ((3, 0), (2, 1), (2, 0), (1, 2), (4, 1)):
        key_b = squash(' '.join(t[3] for t in toks[max(0, i - nb):i])); key = key_b + squash(day) + squash(' '.join(t[3] for t in toks[i + 1:i + 1 + na]))
        hits = [(n, m.start()) for n, lf in enumerate(L) for m in re.finditer(re.escape(key), lf[3])]
        if len(hits) == 1:
            n, pos = hits[0]; w = L[n][4][pos + len(key_b)]; return n, L[n][2][w], L[n][0], L[n][1]
    return None
def kept_leaves(ident):
    t = open(TX + ident + '/scandata.xml', encoding='utf-8', errors='replace').read(); out = []
    for n, b in re.findall(r'<page leafNum="(\d+)">(.*?)</page>', t, re.S):
        m = re.search(r'<addToAccessFormats>(\w+)<', b)
        if not m or m.group(1) == 'true': out.append(int(n))
    return out
KEPT = {k: kept_leaves(v) for k, v in ED.items()}
def picture(ident, leaf, width=1400):
    p = '%s%s/leaf%04d_w%d.jpg' % (PX, ident, leaf, width)
    if not os.path.exists(p):
        code = ia.get('https://archive.org/download/%s/page/leaf%d_w%d.jpg' % (ident, leaf, width), p); assert code == 200, (ident, leaf, code)
    return Image.open(p).convert('RGB')
def strip(ident, loc, W=1400, H=170):
    k, (word, l, b, r, t), pw, ph = loc; leaf = KEPT[[e for e in ED if ED[e] == ident][0]][k]; im = picture(ident, leaf, W); s = im.width / pw
    f = W / im.width                                   # the picture comes in the width the Archive chooses: bring the strip to W
    cy = (t + b) / 2 * s; hh = H / f; top = int(max(0, cy - hh / 2)); cut = im.crop((0, top, im.width, int(min(im.height, top + hh))))
    canvas = Image.new('RGB', (W, H + 26), 'white'); canvas.paste(cut.resize((W, max(1, int(cut.height * f)))), (0, 26))
    d = ImageDraw.Draw(canvas); z = s * f
    d.rectangle([l * z - 7, 26 + (t * s - top) * f - 7, r * z + 7, 26 + (b * s - top) * f + 7], outline=(214, 40, 40), width=2)
    return canvas
RA, RB = F.read(TX + ED['A'] + '/text.txt'), F.read(TX + ED['B'] + '/text.txt'); rows, stats = F.compare_read(RA, RB)
moved = [r for r in rows if F.kind(r) in ('plus1', 'minus1')]
same = [r for r in rows if F.kind(r) == 'same' and feasts.group(r[0], r[1]) == 'great']
rng = random.Random(1); rng.shuffle(same); items = moved + same[:len(moved)]; rng.shuffle(items)
LA, LB = leaves(ED['A']), leaves(ED['B']); key = []; sheets = []; cur = []; lost = 0
for r in items:
    la, lb = locate(LA, RA[0], r[5]), locate(LB, RB[0], r[6])
    if not la or not lb: lost += 1; continue
    n = len(key) + 1; key.append((n, F.kind(r), feasts.group(r[0], r[1]), r[0], r[1], r[3], r[4], la[0], lb[0]))
    block = Image.new('RGB', (1400, 2 * 196 + 34), 'white'); d = ImageDraw.Draw(block)
    d.text((6, 6), 'ITEM %d   upper strip: the earlier edition; lower strip: the later edition. Read the number in each red frame, and the month it belongs to.' % n, fill='black')
    block.paste(strip(ED['A'], la), (0, 30)); block.paste(strip(ED['B'], lb), (0, 30 + 198)); cur.append(block)
    if len(cur) == 6: sheets.append(cur); cur = []
if cur: sheets.append(cur)
for k, sh in enumerate(sheets):
    im = Image.new('RGB', (1400, sum(b.height for b in sh) + 8 * len(sh)), (200, 200, 200)); y = 0
    for b in sh: im.paste(b, (0, y)); y += b.height + 8
    im.save('%s/sheet-%02d.png' % (out, k + 1))
with open(out + '/key.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['item', 'kind', 'group', 'month_a', 'day_a', 'month_b', 'day_b', 'leaf_a', 'leaf_b']); w.writerows(key)
open(out + '/items.txt', 'w').write('\n'.join(str(k[0]) for k in key) + '\n')
print('%d pairs one day apart, %d the same drawn; %d items made on %d sheets; %d not found on a page' % (len(moved), len(moved), len(key), len(sheets), lost))
