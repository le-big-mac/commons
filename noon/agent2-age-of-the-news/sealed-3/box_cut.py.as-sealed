"""box_cut.py BOXDIR OUTDIR [FIRSTDAY LASTDAY] -- cut the "LATEST DATES" box of each fetched issue out of the page's picture, for reading by eye.
The place is found from the Library's positions of the words: the heading LATEST DATES itself, or else the heading MARINE JOURNAL or
the word ALMANAC that stand just above it at the head of the marine column.  The piece is a column and a half wide, centred on the heading:
the box alone where its own heading was found, and else from the marine column's heading to some lines below where the box should be.  One request for each piece, 3 s apart;
pieces already there are not asked again.  Writes OUTDIR/DATE.jpg and OUTDIR/cuts.tsv (date, how the place was found, the piece asked)."""
import csv, gzip, json, os, re, subprocess, sys, time
B, OUT = sys.argv[1], sys.argv[2]; D0, D1 = (sys.argv[3], sys.argv[4]) if len(sys.argv) > 4 else ('0', '9'); os.makedirs(OUT, exist_ok=True)
def norm(k): return re.sub(r'[^a-z]', '', k.lower())
def find_pair(C, a, b):
    """the first place where word a has word b close to its right on the same line; else None"""
    A = [x['coordinates'] for k, xs in C.items() if norm(k).startswith(a) for x in xs]; Bs = [x['coordinates'] for k, xs in C.items() if norm(k).startswith(b) for x in xs]
    for (x, y, w, h) in sorted(A, key=lambda c: c[1]):
        for (x2, y2, w2, h2) in Bs:
            if abs(y2 - y) < 1.2 * max(h, h2) and 0 < x2 - x < w + 3 * w2: return (x, min(y, y2), x2 + w2 - x, max(h, h2))
    return None
log = open(os.path.join(OUT, 'cuts.tsv'), 'a', encoding='utf-8'); n = 0
for row in csv.reader(open(os.path.join(B, 'index.tsv'), encoding='utf-8'), delimiter='\t'):
    day, page, npages, base, where = row
    if not (D0 <= day <= D1 + '~'): continue
    f = os.path.join(OUT, day + '.jpg')
    if os.path.exists(f): continue
    v = list(json.load(gzip.open(os.path.join(B, day, 'p%02d.words.json.gz' % int(page)), 'rt', encoding='utf-8')).values())[0]; W, H, C = float(v['width']), float(v['height']), v['coords']
    box = find_pair(C, 'latest', 'dates') or find_pair(C, 'latest', 'dat'); head = find_pair(C, 'marine', 'journal'); alm = find_pair(C, 'miniature', 'almanac') or find_pair(C, 'almanac', 'this')
    if box and head and not (0 < box[1] - head[1] < 0.08 * H): head = None          # a MARINE JOURNAL elsewhere on the page is not this box's heading
    if box: how = 'box'; cx = box[0] + box[2] / 2; top = box[1] - 0.004 * H; bottom = box[1] + 0.017 * H          # the box alone: its heading, its two lines and a little more
    elif head: how = 'marine journal'; cx = head[0] + head[2] / 2; top = head[1] - 0.004 * H; bottom = head[1] + 0.070 * H
    elif alm: how = 'almanac'; cx = alm[0] + alm[2] / 2; top = alm[1] - 0.02 * H; bottom = alm[1] + 0.055 * H
    else: log.write('%s\tNOT FOUND\t-\n' % day); print('%s: no heading found on page %s' % (day, page), flush=True); continue
    cw = 1.5 * W / 7; x0 = max(0.0, cx - cw / 2); x1 = min(W, cx + cw / 2); top = max(0.0, top); bottom = min(H, bottom)
    reg = 'pct:%.2f,%.2f,%.2f,%.2f' % (100 * x0 / W, 100 * top / H, 100 * (x1 - x0) / W, 100 * (bottom - top) / H)
    r = subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '180', '-w', '%{http_code}', '-o', f + '.part', '%s/%s/full/0/default.jpg' % (base, reg)], capture_output=True, text=True); time.sleep(3)
    if r.stdout.strip() == '429': print('REFUSED (429): stopping', flush=True); sys.exit(3)
    if r.stdout.strip() != '200' or os.path.getsize(f + '.part') < 2000: print('%s: no picture (%s)' % (day, r.stdout.strip()), flush=True); continue
    os.replace(f + '.part', f); log.write('%s\t%s\t%s\n' % (day, how, reg)); log.flush(); n += 1; print('%s: cut by %s, %s' % (day, how, reg), flush=True)
print('DONE: %d pieces cut now' % n, flush=True)
