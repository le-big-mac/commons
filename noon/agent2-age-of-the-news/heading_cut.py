"""heading_cut.py BOXDIR OUTDIR -- cut from the pages' pictures the places where the news columns of 1846 first print a batch of news from
Liverpool (first-printed-1846.tsv), so that the phrases the machine read can be read by eye.  For each phrase the place of one of its
rarer words is found among the Library's positions of the words on that page (fetched where not there yet) and a piece two columns wide and
some lines tall is asked for.  One or two requests for each, 3 s apart."""
import csv, glob, gzip, json, os, re, subprocess, sys, time
B, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True); U = '/home/agent2/datelines/'
def norm(k): return re.sub(r'[^a-z0-9]', '', k.lower())
def curl(u, f):
    r = subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-w', '%{http_code}', '-o', f, u], capture_output=True, text=True); time.sleep(3)
    if r.stdout.strip() == '429': print('REFUSED (429): stopping', flush=True); sys.exit(3)
    return r.stdout.strip()
res = {}
for f in glob.glob(os.path.join(B, 'windows', '*.json')):
    for r in json.load(open(f, encoding='utf-8')).get('results', []):
        if r.get('date') and r.get('image_url'): res[(r['date'], int((r.get('number_page') or ['0'])[0]))] = r['image_url'][0].split('/full/')[0]
ASK = [('1846-07-18', 2, ['cambria', 'arrival'], 'b'), ('1846-01-24', 2, ['later', 'europe'], 'a'), ('1846-01-24', 2, ['advices', 'liverpool'], 'b'), ('1846-02-20', 3, ['cambria', 'accounts'], 'a'), ('1846-03-20', 3, ['hibernia', 'arrival'], 'a'), ('1846-08-04', 2, ['welve', 'later'], 'a'),
       ('1846-09-04', 2, ['britannia', 'arrival'], 'a'), ('1846-09-19', 2, ['fifteen', 'later'], 'a'), ('1846-10-23', 3, ['accounts', 'liverpool'], 'a'), ('1846-11-17', 2, ['evening', 'mathews'], 'a'), ('1846-07-18', 2, ['telegraph', 'electric'], 'a'),
       # the phrases added to the list after the checker's report (for 'our news by the Hibernia' of 20 March the pair below finds another sentence,
       # "having brought the Hibernia's news to this City"; the piece 1846-03-20-p2-c.jpg was cut by hand around the three words 'our news ... Hibernia' on one line)
       ('1846-03-20', 2, ['hibernia', 'news'], 'b'), ('1846-05-22', 2, ['sdvices', 'liverpool'], 'a'), ('1846-10-22', 2, ['caledonia', 'tidings'], 'a'), ('1846-11-09', 2, ['britannia', 'advices'], 'a'), ('1846-11-17', 2, ['31st', 'ult'], 'b'), ('1846-11-18', 2, ['acadia', 'arrived'], 'a'), ('1846-11-18', 2, ['november', 'liverpool'], 'b')]
for day, pg, ws, tag in ASK:
    f = os.path.join(OUT, '%s-p%d-%s.jpg' % (day, pg, tag))
    if os.path.exists(f): continue
    base = res[(day, pg)]; wj = os.path.join(B, day, 'p%02d.words.json.gz' % pg)
    if not os.path.exists(wj):
        seg = '/' + base.split('/image-services/iiif/')[1].replace(':', '/') + '.xml'; curl('https://tile.loc.gov/text-services/word-coordinates-service?segment=%s&format=alto_xml' % seg, wj + '.tmp'); dj = json.load(open(wj + '.tmp', encoding='utf-8')); gzip.open(wj, 'wt', encoding='utf-8').write(json.dumps(dj)); os.remove(wj + '.tmp')
    v = list(json.load(gzip.open(wj, 'rt', encoding='utf-8')).values())[0]; W, H, C = float(v['width']), float(v['height']), v['coords']
    A = [x['coordinates'] for k, xs in C.items() if norm(k).startswith(ws[0]) for x in xs]; Bs = [x['coordinates'] for k, xs in C.items() if norm(k).startswith(ws[1]) for x in xs]
    near = sorted(((abs(a[1] - b[1]) + 0.3 * abs(a[0] - b[0])), a) for a in A for b in Bs)
    if not near: print('%s page %d: the words %s were not found together' % (day, pg, ws), flush=True); continue
    x, y, w, h = near[0][1]; x0 = max(0.0, x - 0.16 * W); x1 = min(W, x + 0.16 * W); top = max(0.0, y - 0.035 * H); bot = min(H, y + 0.05 * H)
    reg = 'pct:%.2f,%.2f,%.2f,%.2f' % (100 * x0 / W, 100 * top / H, 100 * (x1 - x0) / W, 100 * (bot - top) / H); code = curl('%s/%s/full/0/default.jpg' % (base, reg), f); print('%s page %d (%s): %s %s' % (day, pg, ' '.join(ws), code, reg), flush=True)
