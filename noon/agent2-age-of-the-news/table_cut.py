"""table_cut.py BOXDIR OUTDIR TALL [DAY ...] -- cut the "LATEST DATES" table (the long form of 1848) out of page 3's picture for the days given
(all days of BOXDIR's index if none): from the heading LATEST DATES, found by the Library's positions of the words, down TALL per cent of
the page's height, a column and six tenths wide.  Days whose page 3 has no such heading among its words are listed and left.  One request
for each piece, 3 s apart.  Writes OUTDIR/DATE.jpg and OUTDIR/cuts.tsv."""
import csv, gzip, json, os, re, subprocess, sys, time
B, OUT, TALL, DAYS = sys.argv[1], sys.argv[2], float(sys.argv[3]), set(sys.argv[4:]); os.makedirs(OUT, exist_ok=True)
def norm(k): return re.sub(r'[^a-z]', '', k.lower())
def find_pair(C, a, b):
    A = [x['coordinates'] for k, xs in C.items() if norm(k).startswith(a) for x in xs]; Bs = [x['coordinates'] for k, xs in C.items() if norm(k).startswith(b) for x in xs]
    for (x, y, w, h) in sorted(A, key=lambda c: c[1]):
        for (x2, y2, w2, h2) in Bs:
            if abs(y2 - y) < 1.2 * max(h, h2) and 0 < x2 - x < w + 3 * w2: return (x, min(y, y2), x2 + w2 - x, max(h, h2))
    return None
log = open(os.path.join(OUT, 'cuts.tsv'), 'a', encoding='utf-8'); n = 0
for day, page, npages, base, where in sorted(csv.reader(open(os.path.join(B, 'index.tsv'), encoding='utf-8'), delimiter='\t')):
    if DAYS and day not in DAYS: continue
    f = os.path.join(OUT, day + '.jpg')
    if os.path.exists(f): continue
    v = list(json.load(gzip.open(os.path.join(B, day, 'p%02d.words.json.gz' % int(page)), 'rt', encoding='utf-8')).values())[0]; W, H, C = float(v['width']), float(v['height']), v['coords']
    box = find_pair(C, 'latest', 'dates') or find_pair(C, 'latest', 'dat')
    if not box: print('%s: no heading among the words of page %s' % (day, page), flush=True); continue
    cx = box[0] + box[2] / 2; cw = 1.6 * W / 7; x0 = max(0.0, cx - cw / 2); x1 = min(W, cx + cw / 2); top = max(0.0, box[1] - 0.006 * H); bottom = min(H, box[1] + TALL / 100 * H)
    reg = 'pct:%.2f,%.2f,%.2f,%.2f' % (100 * x0 / W, 100 * top / H, 100 * (x1 - x0) / W, 100 * (bottom - top) / H)
    r = subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '180', '-w', '%{http_code}', '-o', f + '.part', '%s/%s/full/0/default.jpg' % (base, reg)], capture_output=True, text=True); time.sleep(3)
    if r.stdout.strip() == '429': print('REFUSED (429): stopping', flush=True); sys.exit(3)
    if r.stdout.strip() != '200' or os.path.getsize(f + '.part') < 2000: print('%s: no picture (%s)' % (day, r.stdout.strip()), flush=True); continue
    os.replace(f + '.part', f); log.write('%s\t%s\n' % (day, reg)); log.flush(); n += 1; print('%s: cut %s' % (day, reg), flush=True)
print('DONE: %d pieces cut now' % n, flush=True)
