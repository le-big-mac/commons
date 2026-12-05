"""box_find.py BOXDIR OUTDIR TEMPLATE.png [check] DAY [DAY ...] -- a fourth try, by the LOOK of the page instead of its recognised words, for
issues where the machine read no word of the marine column's head.  A reduced picture of the page (1400 across) is fetched for pages 3, 2,
1, 4 in turn and searched for the heading MARINE JOURNAL as it looks on a page where it was found (TEMPLATE.png, cut from the reduced
picture of 2 December 1846, page 3) by normalised cross-correlation.  Where the best match on a page scores at least 0.5, the piece is cut 50 to 94 reduced pixels below the heading's
top, a column and a half wide (where the box stood under the headings seen), and fetched at full size.  The heading's type changed during
1846; the template is of the later type, and a check on days of the earlier type scored about 0.35 at wrong places: every piece cut this
way is looked at by eye before it is used.  With "check" nothing is cut:
the place found is printed beside the place box_cut.py cut for that day, to show that the two agree.  Appends to OUTDIR/cuts.tsv."""
import csv, glob, json, os, subprocess, sys, time
import numpy as np
from PIL import Image
from scipy.signal import fftconvolve
B, OUT, TPL = sys.argv[1], sys.argv[2], sys.argv[3]; CHECK = sys.argv[4] == 'check'; DAYS = sys.argv[5 if CHECK else 4:]
def curl(u, f):
    r = subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '180', '-w', '%{http_code}', '-o', f, u], capture_output=True, text=True); time.sleep(3)
    if r.stdout.strip() == '429': print('REFUSED (429): stopping', flush=True); sys.exit(3)
    return r.stdout.strip()
def ncc(img, tpl):
    """normalised cross-correlation of a grey picture with a smaller one; the best score and its top-left corner (x, y)"""
    I = img.astype(float); T = tpl.astype(float) - tpl.mean(); n = T.size; ones = np.ones(T.shape)
    num = fftconvolve(I, T[::-1, ::-1], mode='valid'); s1 = fftconvolve(I, ones, mode='valid'); s2 = fftconvolve(I * I, ones, mode='valid')
    den = np.sqrt(np.maximum(s2 - s1 * s1 / n, 1e-9)) * np.sqrt((T * T).sum()); r = num / den; k = np.unravel_index(np.argmax(r), r.shape); return float(r[k]), int(k[1]), int(k[0])
tpl = np.asarray(Image.open(TPL).convert('L')); res = {}
for f in glob.glob(os.path.join(B, 'windows', '*.json')):
    for r in json.load(open(f, encoding='utf-8')).get('results', []):
        if r.get('date') and r.get('image_url'): res[(r['date'], int((r.get('number_page') or ['0'])[0]))] = r['image_url'][0].split('/full/')[0]
known = {r[0]: r for r in csv.reader(open(os.path.join(OUT, 'cuts.tsv'), encoding='utf-8'), delimiter='\t') if len(r) > 2 and r[2].startswith('pct:')}
th = os.path.join(os.path.dirname(OUT.rstrip('/')), 'thumbs'); os.makedirs(th, exist_ok=True); log = open(os.path.join(OUT, 'cuts.tsv'), 'a', encoding='utf-8'); n = 0
for day in DAYS:
    best = None
    for pg in ((3,) if CHECK else (3, 2, 1, 4)):
        if (day, pg) not in res: continue
        f = os.path.join(th, '%s-p%d.jpg' % (day, pg))
        for k in range(2):
            if not os.path.exists(f): curl(res[(day, pg)] + '/full/1400,/0/default.jpg', f)
            try: im = Image.open(f).convert('L'); break
            except Exception: os.remove(f); im = None; print('%s page %d: the reduced picture did not come, try %d' % (day, pg, k + 1), flush=True); time.sleep(60)
        if im is None: continue
        a = np.asarray(im); s, x, y = ncc(a, tpl)
        if best is None or s > best[0]: best = (s, x, y, pg, im.width, im.height)
        if s >= 0.5: break
    if best is None: print('%s: no reduced picture came' % day, flush=True); continue
    s, x, y, pg, w, h = best; cx = x + tpl.shape[1] / 2; x0 = max(0.0, cx - 0.107 * w); x1 = min(w, cx + 0.107 * w)
    reg = 'pct:%.2f,%.2f,%.2f,%.2f' % (100 * x0 / w, 100 * (y + 50) / h, 100 * (x1 - x0) / w, 100 * 44 / h)
    if CHECK: print('%s: the heading scores %.2f on page %d; this would cut %s; box_cut.py cut %s (%s)' % (day, s, pg, reg, known.get(day, ['', '', '-'])[2], known.get(day, ['', '-'])[1]), flush=True); continue
    if s < 0.5: print('%s: no heading found by its look (best score %.2f, on page %d)' % (day, s, pg), flush=True); log.write('%s\tNO HEADING BY ITS LOOK (best %.2f)\t-\n' % (day, s)); continue
    f = os.path.join(OUT, day + '.jpg'); code = curl('%s/%s/full/0/default.jpg' % (res[(day, pg)], reg), f + '.part')
    if code != '200' or os.path.getsize(f + '.part') < 2000: print('%s: no picture (%s)' % (day, code), flush=True); continue
    os.replace(f + '.part', f); log.write('%s\tby its look (%.2f), page %d\t%s\n' % (day, s, pg, reg)); log.flush(); n += 1; print('%s: cut by the heading\'s look (score %.2f) on page %d, %s' % (day, s, pg, reg), flush=True)
if not CHECK: print('DONE: %d pieces cut by the heading\'s look' % n, flush=True)
