"""table_recut.py BOXDIR OUTDIR -- cut again the tables that table_find.py and table_cluster.py found (OUTDIR/found.tsv), this time around the
table's own place names: on the page where the table was found, the window a quarter of the page wide that holds the most of the
table's place names near the place found is taken, and the piece is the table's own column from a little above the highest of them to a
little below the lowest (the reader's picture of such a piece is the piece whole).  A table that runs to the foot of the page is marked "to the foot": it may go on at the head of the next column."""
import csv, glob, gzip, json, os, re, subprocess, sys, time
B, OUT = sys.argv[1], sys.argv[2]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'table_find.py'), encoding='utf-8').read(); ns = {}; exec(src[src.index('TW = ['):src.index('def pair')], ns); TW = ns['TW']
def norm(k): return re.sub(r'[^a-z]', '', k.lower())
res = {}
for f in glob.glob(os.path.join(B, 'windows', '*.json')):
    for r in json.load(open(f, encoding='utf-8')).get('results', []):
        if r.get('date') and r.get('image_url'): res[(r['date'], int((r.get('number_page') or ['0'])[0]))] = r['image_url'][0].split('/full/')[0]
old = {}
for l in open(os.path.join(OUT, 'cuts.tsv'), encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) >= 2 and f[1].startswith('pct:'): old[f[0]] = [float(x) for x in f[1][4:].split(',')]
log = open(os.path.join(OUT, 'cuts.tsv'), 'a', encoding='utf-8')
for day, pg, how, k in [l.rstrip('\n').split('\t') for l in open(os.path.join(OUT, 'found.tsv'), encoding='utf-8')]:
    if pg == '-': continue
    pg = int(pg); v = list(json.load(gzip.open(os.path.join(B, day, 'p%02d.words.json.gz' % pg), 'rt', encoding='utf-8')).values())[0]; W, H, C = float(v['width']), float(v['height']), v['coords']
    ox, oy, ow, oh = old[day]; ax, ay = ox / 100 * W, oy / 100 * H
    names = [(t, q['coordinates']) for key, xs in C.items() for q in xs for t in TW if norm(key).startswith(t) and ax - 0.15 * W <= q['coordinates'][0] <= ax + 0.45 * W and ay - 0.02 * H <= q['coordinates'][1] <= ay + 0.22 * H]
    best = None
    for t, (x, y, w, h) in names:
        inwin = [(t2, c) for t2, c in names if x <= c[0] <= x + 0.12 * W]; cnt = len(set(t2 for t2, c in inwin))
        if best is None or cnt > best[0]: best = (cnt, x, inwin)
    cnt, x0, inwin = best; ys = sorted(c[1] for t, c in inwin); top = ys[0] - 0.035 * H; bot = ys[-1] + 0.055 * H; left = x0 - 0.05 * W; tw = 0.215 * W; foot = bot > 0.985 * H
    xa = max(0.0, left); xb = min(W, left + tw); ya = max(0.0, top); yb = min(H, bot)
    reg = 'pct:%.2f,%.2f,%.2f,%.2f' % (100 * xa / W, 100 * ya / H, 100 * (xb - xa) / W, 100 * (yb - ya) / H); f = os.path.join(OUT, day + '.jpg')
    r = subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '180', '-w', '%{http_code}', '-o', f + '.part', '%s/%s/full/0/default.jpg' % (res[(day, pg)], reg)], capture_output=True, text=True); time.sleep(3)
    if r.stdout.strip() != '200' or os.path.getsize(f + '.part') < 2000: print('%s: no picture (%s)' % (day, r.stdout.strip()), flush=True); continue
    os.replace(f + '.part', f); log.write('%s\t%s\tpage %d, cut again around %d names%s\n' % (day, reg, pg, cnt, ', to the foot of the page' if foot else '')); log.flush(); print('%s: page %d, %d names in the window, %s%s' % (day, pg, cnt, reg, '  TO THE FOOT' if foot else ''), flush=True)
