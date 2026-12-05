"""oregon_cut.py BOXDIR OUTDIR -- pieces of three pages of the New-York Daily Tribune of 1848 where its own columns say how news from Oregon came
(31 July page 3, 4 August page 2, 18 August page 3), so that what the machine read can be read by eye.  The passages were found by searching
the saved texts of all four pages of every issue from 15 May to 15 November for "Oregon" beside words of news (grep; no program is kept for
that).  For each passage the place of a pair of words on one line is found among the Library's positions of the words, and a piece around it is
asked for; a fourth piece is the stretch just below the headings of 4 August (its place given in hundredths of the page).  One request each,
3 s apart.  First run on 5 December 2026 while a release's checks were running; the pieces are not published."""
import glob, gzip, json, os, re, subprocess, sys, time
B, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
norm = lambda k: re.sub(r'[^a-z0-9]', '', k.lower())
res = {}
for f in glob.glob(os.path.join(B, 'windows', '*.json')):
    for r in json.load(open(f, encoding='utf-8')).get('results', []):
        if r.get('date') and r.get('image_url'): res[(r['date'], int((r.get('number_page') or ['0'])[0]))] = r['image_url'][0].split('/full/')[0]
def ask(day, pg, reg, name):
    f = os.path.join(OUT, name)
    if os.path.exists(f): return
    r = subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-w', '%{http_code}', '-o', f, '%s/%s/full/0/default.jpg' % (res[(day, pg)], reg)], capture_output=True, text=True); time.sleep(3)
    print(day, pg, r.stdout.strip(), reg, flush=True)
    if r.stdout.strip() == '429': print('REFUSED (429): stopping'); sys.exit(3)
ASK = [('1848-08-04', 2, 'important', 'oregon', 0.012, 0.075), ('1848-08-18', 3, 'joseph', 'oregon', 0.02, 0.05), ('1848-07-31', 3, 'spectator', 'oregon', 0.03, 0.04)]
for day, pg, w1, w2, up, down in ASK:
    wj = os.path.join(B, day, 'p%02d.words.json.gz' % pg)
    if not os.path.exists(wj) or (day, pg) not in res: print(day, pg, 'no word positions saved'); continue
    v = list(json.load(gzip.open(wj, 'rt', encoding='utf-8')).values())[0]; W, H, C = float(v['width']), float(v['height']), v['coords']
    A = [x['coordinates'] for k, xs in C.items() if norm(k).startswith(w1) for x in xs]; Bs = [x['coordinates'] for k, xs in C.items() if norm(k).startswith(w2) for x in xs]
    near = sorted(((abs(a[1] - b[1]) + 0.3 * abs(a[0] - b[0])), a) for a in A for b in Bs)
    if not near: print(day, pg, 'the words were not found together'); continue
    x, y, w, h = near[0][1]; x0 = max(0.0, x - 0.13 * W); x1 = min(W, x + 0.13 * W); top = max(0.0, y - up * H); bot = min(H, y + down * H)
    ask(day, pg, 'pct:%.2f,%.2f,%.2f,%.2f' % (100 * x0 / W, 100 * top / H, 100 * (x1 - x0) / W, 100 * (bot - top) / H), '%s-p%d.jpg' % (day, pg))
ask('1848-08-04', 2, 'pct:14.5,22.6,15.5,8.5', '1848-08-04-p2-lower.jpg')
