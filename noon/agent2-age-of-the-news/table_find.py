"""table_find.py BOXDIR OUTDIR FIRSTDAY LASTDAY -- the checker's one check: look for the "LATEST DATES" table in EVERY issue between two days,
not only where page 3's words had the heading.  For each issue without a piece yet, pages 3, 2, 4 and 1 are tried in turn (the words
with their positions are fetched where they are not there yet).  The table is taken to be there where (a) the heading LATEST DATES (or
LATEST FOREIGN DATES) or its line "Prepared for The Tribune" stands among the words, and (b) at least six names of the table's places
stand in the column below it.  The piece is cut as table_cut.py cuts it (17.6 per cent of the page's height, a column and six tenths
wide).  Appends to OUTDIR/cuts.tsv and writes OUTDIR/found.tsv (date, page or "-", how, names counted)."""
import csv, glob, gzip, json, os, re, subprocess, sys, time
B, OUT, D0, D1 = sys.argv[1:5]
def norm(k): return re.sub(r'[^a-z]', '', k.lower())
def curl(u, f):
    r = subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-w', '%{http_code}', '-o', f, u], capture_output=True, text=True); time.sleep(3)
    if r.stdout.strip() == '429': print('REFUSED (429): stopping', flush=True); sys.exit(3)
    return r.stdout.strip()
TW = ['pesth', 'prague', 'jamest', 'gambia', 'ceylon', 'calcutta', 'bombay', 'singapore', 'shangha', 'sydney', 'zealand', 'lima', 'campeachy', 'chihuahua', 'mazatlan', 'sandwich', 'belize', 'dantzic', 'oporto', 'madrid', 'gibraltar', 'cadiz', 'naples', 'vienna', 'venice', 'milan', 'geneva', 'antwerp', 'rotterdam', 'amsterdam', 'hamburg', 'bremen', 'copenhagen', 'stockholm', 'moscow', 'edinburgh', 'dublin', 'cork', 'marseilles', 'lisbon', 'palermo', 'rome', 'berlin', 'cologne', 'athens', 'canton', 'monrovia', 'valparaiso', 'queretaro', 'jalapa', 'tampico', 'havana', 'jamaica', 'paris', 'posen', 'augsburg', 'heidelberg', 'leipsic', 'lyons', 'havre', 'liverpool', 'london', 'matamoros', 'monterey', 'hayti', 'martinique', 'demarara', 'venezuela', 'delhi', 'alexandria', 'malta']
def pair(C, a, b):
    A = [x['coordinates'] for k, xs in C.items() if norm(k).startswith(a) for x in xs]; Bs = [x['coordinates'] for k, xs in C.items() if norm(k).startswith(b) for x in xs]; out = []
    for (x, y, w, h) in sorted(A, key=lambda c: c[1]):
        for (x2, y2, w2, h2) in Bs:
            if abs(y2 - y) < 1.2 * max(h, h2) and 0 < x2 - x < w + 4 * w2: out.append((x, min(y, y2), x2 + w2 - x, max(h, h2)))
    return out
res = {}
for f in glob.glob(os.path.join(B, 'windows', '*.json')):
    for r in json.load(open(f, encoding='utf-8')).get('results', []):
        if r.get('date') and r.get('image_url'): res[(r['date'], int((r.get('number_page') or ['0'])[0]))] = r['image_url'][0].split('/full/')[0]
have = set(os.path.basename(f)[:10] for f in glob.glob(os.path.join(OUT, '*.jpg'))); days = sorted(r[0] for r in csv.reader(open(os.path.join(B, 'index.tsv'), encoding='utf-8'), delimiter='\t') if D0 <= r[0] <= D1 and r[0] not in have)
log = open(os.path.join(OUT, 'cuts.tsv'), 'a', encoding='utf-8'); fnd = open(os.path.join(OUT, 'found.tsv'), 'a', encoding='utf-8'); n = 0
for day in days:
    got = None; best = 0
    for pg in (3, 2, 4, 1):
        if (day, pg) not in res: continue
        base = res[(day, pg)]; wj = os.path.join(B, day, 'p%02d.words.json.gz' % pg)
        if not os.path.exists(wj):
            seg = '/' + base.split('/image-services/iiif/')[1].replace(':', '/') + '.xml'; code = curl('https://tile.loc.gov/text-services/word-coordinates-service?segment=%s&format=alto_xml' % seg, wj + '.tmp')
            try: dj = json.load(open(wj + '.tmp', encoding='utf-8')); gzip.open(wj, 'wt', encoding='utf-8').write(json.dumps(dj)); os.remove(wj + '.tmp')
            except Exception:
                time.sleep(60); code = curl('https://tile.loc.gov/text-services/word-coordinates-service?segment=%s&format=alto_xml' % seg, wj + '.tmp')
                try: dj = json.load(open(wj + '.tmp', encoding='utf-8')); gzip.open(wj, 'wt', encoding='utf-8').write(json.dumps(dj)); os.remove(wj + '.tmp')
                except Exception: print('%s page %d: the words did not come (%s)' % (day, pg, code), flush=True); continue
        v = list(json.load(gzip.open(wj, 'rt', encoding='utf-8')).values())[0]; W, H, C = float(v['width']), float(v['height']), v['coords']
        cands = [('heading', c, 0.0) for c in pair(C, 'latest', 'dat') + pair(C, 'latest', 'foreign')] + [('prepared', c, -0.022) for c in pair(C, 'prepared', 'for') + pair(C, 'advices', 'received')]
        for how, (x, y, w, h), dy in cands:
            cx = x + w / 2; x0 = cx - 0.13 * W; y0 = y + dy * H
            k = len(set(t for key, xs in C.items() for q in xs for t in TW if norm(key).startswith(t) and x0 <= q['coordinates'][0] <= x0 + 0.27 * W and y0 <= q['coordinates'][1] <= y0 + 0.17 * H))
            if k > best: best = k
            if k >= 6 and (got is None or k > got[5]): got = (pg, how, base, cx, y0, k, W, H)
        if got: break
    if not got: fnd.write('%s\t-\t-\t%d\n' % (day, best)); fnd.flush(); print('%s: no table found (at most %d names under a heading)' % (day, best), flush=True); continue
    pg, how, base, cx, y0, k, W, H = got; cw = 1.6 * W / 7; xa = max(0.0, cx - cw / 2); xb = min(W, cx + cw / 2); top = max(0.0, y0 - 0.006 * H); bottom = min(H, y0 + 0.17 * H)
    reg = 'pct:%.2f,%.2f,%.2f,%.2f' % (100 * xa / W, 100 * top / H, 100 * (xb - xa) / W, 100 * (bottom - top) / H); f = os.path.join(OUT, day + '.jpg'); code = curl('%s/%s/full/0/default.jpg' % (base, reg), f + '.part')
    ok = code == '200' and os.path.getsize(f + '.part') > 2000
    if ok:
        try:
            from PIL import Image
            Image.open(f + '.part').convert('L')
        except Exception: ok = False
    if not ok: time.sleep(30); code = curl('%s/%s/full/0/default.jpg' % (base, reg), f + '.part')
    os.replace(f + '.part', f); log.write('%s\t%s\tpage %d, by %s\n' % (day, reg, pg, how)); log.flush(); fnd.write('%s\t%d\t%s\t%d\n' % (day, pg, how, k)); fnd.flush(); n += 1; print('%s: the table on page %d (by %s, %d names), cut %s' % (day, pg, how, k, reg), flush=True)
print('DONE: %d tables found and cut now among %d issues' % (n, len(days)), flush=True)
