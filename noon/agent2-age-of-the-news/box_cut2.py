"""box_cut2.py BOXDIR OUTDIR -- the leftovers of box_cut.py: issues whose box was not found on page 3 by the positions of the words.
For each such issue the pages 2, 4, 1 and 3 are tried in turn (the words with their positions are fetched where they are not there yet):
the heading LATEST DATES, else MARINE JOURNAL or the almanac's heading as in box_cut.py, else the box's own names (the word London with
Havre to its right on the same line and Liverpool just below).  The first page that gives a place is cut.  One request for the words and
one for the piece, 3 s apart.  Appends to OUTDIR/cuts.tsv (date, how found with the page, the piece asked)."""
import csv, glob, gzip, json, os, re, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
B, OUT = sys.argv[1], sys.argv[2]
def norm(k): return re.sub(r'[^a-z]', '', k.lower())
def find_pair(C, a, b, below=False):
    A = [x['coordinates'] for k, xs in C.items() if norm(k).startswith(a) for x in xs]; Bs = [x['coordinates'] for k, xs in C.items() if norm(k).startswith(b) for x in xs]
    for (x, y, w, h) in sorted(A, key=lambda c: c[1]):
        for (x2, y2, w2, h2) in Bs:
            if not below and abs(y2 - y) < 1.2 * max(h, h2) and 0 < x2 - x < w + 3 * w2: return (x, min(y, y2), x2 + w2 - x, max(h, h2))
            if below and 0 < y2 - y < 3 * max(h, h2) and abs(x2 - x) < 1.5 * w: return (x, y, w, h)
    return None
def curl(u, f):
    r = subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-w', '%{http_code}', '-o', f, u], capture_output=True, text=True); time.sleep(3)
    if r.stdout.strip() == '429': print('REFUSED (429): stopping', flush=True); sys.exit(3)
    return r.stdout.strip()
res = {}
for f in glob.glob(os.path.join(B, 'windows', '*.json')):
    for r in json.load(open(f, encoding='utf-8')).get('results', []):
        if r.get('date') and r.get('image_url'): res[(r['date'], int((r.get('number_page') or ['0'])[0]))] = r['image_url'][0].split('/full/')[0]
done = set(os.path.basename(f)[:10] for f in glob.glob(os.path.join(OUT, '*.jpg'))); days = sorted(set(r[0] for r in csv.reader(open(os.path.join(B, 'index.tsv'), encoding='utf-8'), delimiter='\t')) - done)
log = open(os.path.join(OUT, 'cuts.tsv'), 'a', encoding='utf-8'); n = 0
for day in days:
    got = None
    for pg in (2, 4, 1, 3):
        if (day, pg) not in res: continue
        base = res[(day, pg)]; wj = os.path.join(B, day, 'p%02d.words.json.gz' % pg)
        if not os.path.exists(wj):
            seg = '/' + base.split('/image-services/iiif/')[1].replace(':', '/') + '.xml'; code = curl('https://tile.loc.gov/text-services/word-coordinates-service?segment=%s&format=alto_xml' % seg, wj + '.tmp')
            try: dj = json.load(open(wj + '.tmp', encoding='utf-8')); gzip.open(wj, 'wt', encoding='utf-8').write(json.dumps(dj)); os.remove(wj + '.tmp')
            except Exception: print('%s page %d: the words did not come (%s)' % (day, pg, code), flush=True); continue
        v = list(json.load(gzip.open(wj, 'rt', encoding='utf-8')).values())[0]; W, H, C = float(v['width']), float(v['height']), v['coords']
        box = find_pair(C, 'latest', 'dates') or find_pair(C, 'latest', 'dat'); head = find_pair(C, 'marine', 'journal'); alm = find_pair(C, 'miniature', 'almanac') or find_pair(C, 'almanac', 'this')
        names = find_pair(C, 'london', 'havre') if find_pair(C, 'london', 'liverpool', below=True) else None
        if box: how = 'box'; cx = box[0] + box[2] / 2; top = box[1] - 0.004 * H; bottom = box[1] + 0.017 * H
        elif names: how = 'names'; cx = names[0] + 0.5 * W / 7; top = names[1] - 0.012 * H; bottom = names[1] + 0.014 * H
        elif head: how = 'marine journal'; cx = head[0] + head[2] / 2; top = head[1] - 0.004 * H; bottom = head[1] + 0.070 * H
        elif alm: how = 'almanac'; cx = alm[0] + alm[2] / 2; top = alm[1] - 0.02 * H; bottom = alm[1] + 0.055 * H
        else: continue
        got = (pg, how, base, cx, top, bottom, W, H); break
    if not got: print('%s: no place found on pages 2, 4, 1, 3' % day, flush=True); log.write('%s\tNOT FOUND ON ANY PAGE\t-\n' % day); continue
    pg, how, base, cx, top, bottom, W, H = got; cw = 1.5 * W / 7; x0 = max(0.0, cx - cw / 2); x1 = min(W, cx + cw / 2); top = max(0.0, top); bottom = min(H, bottom)
    reg = 'pct:%.2f,%.2f,%.2f,%.2f' % (100 * x0 / W, 100 * top / H, 100 * (x1 - x0) / W, 100 * (bottom - top) / H); f = os.path.join(OUT, day + '.jpg'); code = curl('%s/%s/full/0/default.jpg' % (base, reg), f + '.part')
    if code != '200' or os.path.getsize(f + '.part') < 2000: print('%s: no picture (%s)' % (day, code), flush=True); continue
    os.replace(f + '.part', f); log.write('%s\t%s, page %d\t%s\n' % (day, how, pg, reg)); log.flush(); n += 1; print('%s: cut by %s on page %d, %s' % (day, how, pg, reg), flush=True)
print('DONE: %d leftover pieces cut now; %d issues were without a piece' % (n, len(days)), flush=True)
