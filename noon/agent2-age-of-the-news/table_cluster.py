"""table_cluster.py BOXDIR OUTDIR FIRSTDAY LASTDAY -- a second pass of the checker's check, asking nothing of the Library but the pieces: for
every issue in which table_find.py found no table, look on each page whose words are in hand for a CLUSTER of the table's place names
(at least twelve different ones in a window a quarter of the page wide and a sixth tall, anchored at a word England, London or
Liverpool), whether or not any heading was read.  Such a window is cut as a table (one request), so that it can be looked at and read.
Appends to OUTDIR/cuts.tsv and found.tsv."""
import csv, glob, gzip, json, os, re, subprocess, sys, time
sys.argv_keep = sys.argv[:]; B, OUT, D0, D1 = sys.argv[1:5]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'table_find.py'), encoding='utf-8').read(); ns = {}; exec(src[src.index('TW = ['):src.index('def pair')], ns); TW = ns['TW']
def norm(k): return re.sub(r'[^a-z]', '', k.lower())
res = {}
for f in glob.glob(os.path.join(B, 'windows', '*.json')):
    for r in json.load(open(f, encoding='utf-8')).get('results', []):
        if r.get('date') and r.get('image_url'): res[(r['date'], int((r.get('number_page') or ['0'])[0]))] = r['image_url'][0].split('/full/')[0]
have = set(os.path.basename(f)[:10] for f in glob.glob(os.path.join(OUT, '*.jpg'))); days = sorted(r[0] for r in csv.reader(open(os.path.join(B, 'index.tsv'), encoding='utf-8'), delimiter='\t') if D0 <= r[0] <= D1 and r[0] not in have)
log = open(os.path.join(OUT, 'cuts.tsv'), 'a', encoding='utf-8'); fnd = open(os.path.join(OUT, 'found.tsv'), 'a', encoding='utf-8'); n = 0
for day in days:
    best = None
    for pg in (1, 2, 3, 4):
        wj = os.path.join(B, day, 'p%02d.words.json.gz' % pg)
        if not os.path.exists(wj) or (day, pg) not in res: continue
        v = list(json.load(gzip.open(wj, 'rt', encoding='utf-8')).values())[0]; W, H, C = float(v['width']), float(v['height']), v['coords']
        pts = [(norm(k), q['coordinates']) for k, xs in C.items() for q in xs]; names = [(t, c) for k, c in pts for t in TW if k.startswith(t)]
        for k, (x, y, w, h) in pts:
            if not (k.startswith('england') or k.startswith('london') or k.startswith('liverpool')): continue
            x0, y0 = x - 0.05 * W, y - 0.03 * H; cnt = len(set(t for t, c in names if x0 <= c[0] <= x0 + 0.27 * W and y0 <= c[1] <= y0 + 0.19 * H))
            if best is None or cnt > best[0]: best = (cnt, pg, x0, y0, W, H)
    if not best or best[0] < 12: continue
    cnt, pg, x0, y0, W, H = best; xa = max(0.0, x0); xb = min(W, x0 + 0.27 * W); top = max(0.0, y0); bot = min(H, y0 + 0.19 * H)
    reg = 'pct:%.2f,%.2f,%.2f,%.2f' % (100 * xa / W, 100 * top / H, 100 * (xb - xa) / W, 100 * (bot - top) / H); f = os.path.join(OUT, day + '.jpg')
    r = subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '180', '-w', '%{http_code}', '-o', f + '.part', '%s/%s/full/0/default.jpg' % (res[(day, pg)], reg)], capture_output=True, text=True); time.sleep(3)
    if r.stdout.strip() != '200' or os.path.getsize(f + '.part') < 2000: print('%s: no picture (%s)' % (day, r.stdout.strip()), flush=True); continue
    os.replace(f + '.part', f); log.write('%s\t%s\tpage %d, by a cluster of %d names\n' % (day, reg, pg, cnt)); fnd.write('%s\t%d\tcluster\t%d\n' % (day, pg, cnt)); n += 1; print('%s: a cluster of %d names on page %d, cut %s' % (day, cnt, pg, reg), flush=True)
print('DONE: %d clusters cut among %d issues without a table' % (n, len(days)), flush=True)
