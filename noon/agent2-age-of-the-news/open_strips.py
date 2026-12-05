"""open_strips.py BOXDIR TABLESDIR OUTDIR COMPARE.out -- for every entry on which the two readers of the 1848 tables differ (the OPEN lines of
table_compare.py's print-out), cut from the page's picture, at full size, the strip of the table that holds that row: the place's word
is found among the Library's positions of the words inside the piece that was cut for that table.  One request each, 3 s apart.
Writes OUTDIR/DATE-key.jpg and prints what was cut, for my own eye."""
import glob, gzip, json, os, re, subprocess, sys, time
B, T, OUT, CMP = sys.argv[1:5]; os.makedirs(OUT, exist_ok=True)
def norm(k): return re.sub(r'[^a-z]', '', k.lower())
res = {}
for f in glob.glob(os.path.join(B, 'windows', '*.json')):
    for r in json.load(open(f, encoding='utf-8')).get('results', []):
        if r.get('date') and r.get('image_url'): res[(r['date'], int((r.get('number_page') or ['0'])[0]))] = r['image_url'][0].split('/full/')[0]
cut = {}
for l in open(os.path.join(T, 'cuts.tsv'), encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) >= 2 and f[1].startswith('pct:'): m = re.search(r'page (\d)', f[2]) if len(f) > 2 else None; cut[f[0]] = ([float(x) for x in f[1][4:].split(',')], int(m.group(1)) if m else 3)
WORD = {'cityofmexico': 'mexico', 'stgeorge': 'george', 'stdomingo': 'domingo', 'newzealand': 'zealand', 'oregoncity': 'oregon', 'neworleans': 'orleans', 'greece': 'greece', 'sandwichislands': 'sandwich', 'hongkong': 'hong'}
for l in open(CMP, encoding='utf-8'):
    m = re.match(r'\s+OPEN (\d{4}-\d\d-\d\d) (\S+)', l)
    if not m: continue
    day, key = m.groups(); (px, py, pw, ph), pg = cut[day]; f = os.path.join(OUT, '%s-%s.jpg' % (day, key))
    if os.path.exists(f): continue
    v = list(json.load(gzip.open(os.path.join(B, day, 'p%02d.words.json.gz' % pg), 'rt', encoding='utf-8')).values())[0]; W, H, C = float(v['width']), float(v['height']), v['coords']
    w0 = WORD.get(key, key)[:6]; x0, y0, x1, y1 = px / 100 * W, py / 100 * H, (px + pw) / 100 * W, (py + ph) / 100 * H
    hits = sorted((q['coordinates'] for k, xs in C.items() if norm(k).startswith(w0) or (key == 'neworleans' and norm(k).startswith('orlean')) for q in xs if x0 - 0.01 * W <= q['coordinates'][0] <= x1 and y0 <= q['coordinates'][1] <= min(y1, y0 + 0.19 * H)), key=lambda c: -c[1] if key == 'neworleans' else c[1])
    if not hits: print('%s %s: the word was not found in the piece' % (day, key), flush=True); continue
    x, y, w, h = hits[0]; reg = 'pct:%.2f,%.2f,%.2f,%.2f' % (100 * max(0, x - 0.09 * W) / W, 100 * (y - 0.006 * H) / H, 19.0, 1.5)
    r = subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '180', '-w', '%{http_code}', '-o', f, '%s/%s/full/0/default.jpg' % (res[(day, pg)], reg)], capture_output=True, text=True); time.sleep(3); print('%s %s: %s %s' % (day, key, r.stdout.strip(), reg), flush=True)
