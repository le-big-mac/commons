"""box_cut3.py BOXDIR OUTDIR DAY [DAY ...] -- a third try for issues whose box neither box_cut.py nor box_cut2.py found: the almanac's line
"Rises .. Sets .." stands just above the box, so the piece is cut from that line down, on the first of pages 3, 2, 1, 4 that has the word
Rises with Sets to its right on the same line (the words with their positions are fetched where they are not there yet).  A piece cut
before for that day is replaced.  Appends to OUTDIR/cuts.tsv."""
import glob, gzip, json, os, re, subprocess, sys, time
B, OUT, DAYS = sys.argv[1], sys.argv[2], sys.argv[3:]
def norm(k): return re.sub(r'[^a-z]', '', k.lower())
def curl(u, f):
    r = subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-w', '%{http_code}', '-o', f, u], capture_output=True, text=True); time.sleep(3)
    if r.stdout.strip() == '429': print('REFUSED (429): stopping', flush=True); sys.exit(3)
    return r.stdout.strip()
res = {}
for f in glob.glob(os.path.join(B, 'windows', '*.json')):
    for r in json.load(open(f, encoding='utf-8')).get('results', []):
        if r.get('date') and r.get('image_url'): res[(r['date'], int((r.get('number_page') or ['0'])[0]))] = r['image_url'][0].split('/full/')[0]
log = open(os.path.join(OUT, 'cuts.tsv'), 'a', encoding='utf-8'); n = 0
for day in DAYS:
    got = None
    for pg in (3, 2, 1, 4):
        if (day, pg) not in res: continue
        base = res[(day, pg)]; wj = os.path.join(B, day, 'p%02d.words.json.gz' % pg)
        if not os.path.exists(wj):
            seg = '/' + base.split('/image-services/iiif/')[1].replace(':', '/') + '.xml'; code = curl('https://tile.loc.gov/text-services/word-coordinates-service?segment=%s&format=alto_xml' % seg, wj + '.tmp')
            try: dj = json.load(open(wj + '.tmp', encoding='utf-8')); gzip.open(wj, 'wt', encoding='utf-8').write(json.dumps(dj)); os.remove(wj + '.tmp')
            except Exception: print('%s page %d: the words did not come (%s)' % (day, pg, code), flush=True); continue
        v = list(json.load(gzip.open(wj, 'rt', encoding='utf-8')).values())[0]; W, H, C = float(v['width']), float(v['height']), v['coords']
        R = [x['coordinates'] for k, xs in C.items() if norm(k).startswith('rises') or norm(k).startswith('riees') for x in xs]; S = [x['coordinates'] for k, xs in C.items() if norm(k).startswith('sets') for x in xs]
        hit = next(((x, y, w, h) for (x, y, w, h) in sorted(R, key=lambda c: c[1]) for (x2, y2, w2, h2) in S if abs(y2 - y) < 1.5 * max(h, h2) and 0 < x2 - x < 0.1 * W), None)
        if hit: got = (pg, base, hit, W, H); break
    if not got: print('%s: no "Rises .. Sets" line on pages 3, 2, 1, 4' % day, flush=True); log.write('%s\tNO ALMANAC LINE ON ANY PAGE\t-\n' % day); continue
    pg, base, (x, y, w, h), W, H = got; cw = 1.5 * W / 7; cx = x + W / 14; x0 = max(0.0, cx - cw / 2); x1 = min(W, cx + cw / 2); top = max(0.0, y - 0.006 * H); bottom = min(H, y + 0.036 * H)
    reg = 'pct:%.2f,%.2f,%.2f,%.2f' % (100 * x0 / W, 100 * top / H, 100 * (x1 - x0) / W, 100 * (bottom - top) / H); f = os.path.join(OUT, day + '.jpg'); code = curl('%s/%s/full/0/default.jpg' % (base, reg), f + '.part')
    if code != '200' or os.path.getsize(f + '.part') < 2000: print('%s: no picture (%s)' % (day, code), flush=True); continue
    os.replace(f + '.part', f); log.write('%s\trises-sets, page %d\t%s\n' % (day, pg, reg)); log.flush(); n += 1; print('%s: cut by the almanac line on page %d, %s' % (day, pg, reg), flush=True)
print('DONE: %d pieces cut by the almanac line' % n, flush=True)
