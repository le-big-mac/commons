"""box_recut.py BOXDIR OUTDIR DAY [DAY ...] -- cut again the days whose first piece missed the box (the readers said NO BOX).  On pages 3
and 2 every place where the word MARINE has JOURNAL to its right on the same line is looked at.  If the word SEE stands to its left on
that line, it is the line "SEE MARINE JOURNAL, FOURTH PAGE" that closes the box, and the piece is cut from 2.6 per cent of the page's
height above it to 0.5 below.  If not, it is the column's heading, and the piece is cut from it down 7 per cent as before (only if no
SEE line was found on that page).  The old piece is replaced.  Appends to OUTDIR/cuts.tsv."""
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
    for pg in (3, 2):
        if (day, pg) not in res: continue
        base = res[(day, pg)]; wj = os.path.join(B, day, 'p%02d.words.json.gz' % pg)
        if not os.path.exists(wj):
            seg = '/' + base.split('/image-services/iiif/')[1].replace(':', '/') + '.xml'; code = curl('https://tile.loc.gov/text-services/word-coordinates-service?segment=%s&format=alto_xml' % seg, wj + '.tmp')
            try: dj = json.load(open(wj + '.tmp', encoding='utf-8')); gzip.open(wj, 'wt', encoding='utf-8').write(json.dumps(dj)); os.remove(wj + '.tmp')
            except Exception: print('%s page %d: the words did not come (%s)' % (day, pg, code), flush=True); continue
        v = list(json.load(gzip.open(wj, 'rt', encoding='utf-8')).values())[0]; W, H, C = float(v['width']), float(v['height']), v['coords']
        def words(start): return [x['coordinates'] for k, xs in C.items() if norm(k).startswith(start) for x in xs]
        M, J, S = words('marine'), words('journal'), words('see'); see = head = None
        for (x, y, w, h) in sorted(M, key=lambda c: c[1]):
            if not any(abs(y2 - y) < 1.5 * max(h, h2) and 0 < x2 - x < w + 3 * w2 for (x2, y2, w2, h2) in J): continue
            if any(abs(y3 - y) < 1.5 * max(h, h3) and 0 < x - x3 < 0.06 * W for (x3, y3, w3, h3) in S): see = see or (x, y, w, h)
            else: head = head or (x, y, w, h)
        if see: x, y, w, h = see; got = (pg, base, 'the SEE line', x + 0.03 * W, y - 0.026 * H, y + 0.005 * H, W, H); break
        if head: x, y, w, h = head; got = (pg, base, 'the heading', x + 0.045 * W, y - 0.004 * H, y + 0.070 * H, W, H); break
    if not got: print('%s: no MARINE JOURNAL among the words of pages 3 and 2' % day, flush=True); log.write('%s\tRECUT: NOTHING FOUND\t-\n' % day); continue
    pg, base, how, cx, top, bottom, W, H = got; cw = 1.5 * W / 7; x0 = max(0.0, cx - cw / 2); x1 = min(W, cx + cw / 2); top = max(0.0, top); bottom = min(H, bottom)
    reg = 'pct:%.2f,%.2f,%.2f,%.2f' % (100 * x0 / W, 100 * top / H, 100 * (x1 - x0) / W, 100 * (bottom - top) / H); f = os.path.join(OUT, day + '.jpg'); code = curl('%s/%s/full/0/default.jpg' % (base, reg), f + '.part')
    if code != '200' or os.path.getsize(f + '.part') < 2000: print('%s: no picture (%s)' % (day, code), flush=True); continue
    os.replace(f + '.part', f); log.write('%s\trecut by %s, page %d\t%s\n' % (day, how, pg, reg)); log.flush(); n += 1; print('%s: cut again by %s on page %d, %s' % (day, how, pg, reg), flush=True)
print('DONE: %d pieces cut again' % n, flush=True)
