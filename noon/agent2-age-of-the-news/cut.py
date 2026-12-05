"""cut.py PAGESDIR LCCN DATE PAGE PLACEWORD MONTH OUTPREFIX -- cut the datelines of one fetched page out of its picture, for reading by eye.
Finds on the page every place where the word PLACEWORD (any case) has a word beginning with MONTH (jan, feb, ...) a little to its right on
the same line, by the Library of Congress's positions of the words; fetches for each a piece of the page's picture (about a column wide,
some lines above and a dozen below) and saves it as OUTPREFIX-1.jpg, -2.jpg, ...  Three requests and one more for each piece, 3 s apart."""
import glob, json, os, re, subprocess, sys, time
D, LCCN, DATE, PAGE, PLACE, MONTH, OUT = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5].lower(), sys.argv[6].lower()[:3], sys.argv[7]
res = None
for f in sorted(glob.glob(os.path.join(D, 'windows', LCCN + '-*.json'))):
    for r in json.load(open(f, encoding='utf-8')).get('results', []):
        if r.get('date') == DATE and int((r.get('number_page') or ['0'])[0]) == PAGE and r.get('image_url'): res = r; break
    if res: break
assert res, 'no such page among the fetched windows'
base = res['image_url'][0].split('/full/')[0]; seg = '/' + base.split('/image-services/iiif/')[1].replace(':', '/') + '.xml'
def get(u, f):
    if not os.path.exists(f): subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', f, u]); time.sleep(3)
    return f
cache = os.path.join(os.path.dirname(OUT) or '.', '.cache'); os.makedirs(cache, exist_ok=True); tag = '%s-%s-p%02d' % (LCCN, DATE, PAGE)
v = list(json.load(open(get('https://tile.loc.gov/text-services/word-coordinates-service?segment=%s&format=alto_xml' % seg, os.path.join(cache, tag + '-coords.json')), encoding='utf-8')).values())[0]
info = json.load(open(get(base + '/info.json', os.path.join(cache, tag + '-info.json')), encoding='utf-8')); W, H = info['width'], info['height']; k = W / float(v['width'])
C = v['coords']; places = [x['coordinates'] for key, xs in C.items() if re.sub(r'[^a-z]', '', key.lower()) == PLACE for x in xs]
months = [x['coordinates'] for key, xs in C.items() if re.sub(r'[^a-z]', '', key.lower()).startswith(MONTH) for x in xs]
n = 0
for (x, y, w, h) in sorted(places, key=lambda c: (c[1], c[0])):
    near = [m for m in months if abs(m[1] - y) < 1.5 * max(h, 1) and 0 < m[0] - x < 14 * max(w, 1)]
    if not near: continue
    n += 1; px, py = int(x * k), int(y * k); left, top = max(0, px - 60), max(0, py - 110); wd, ht = min(W - left, int(W / 6.2)), min(H - top, 560)          # (about one column of a page of six or seven: a wider piece shows the neighbours' datelines)
    get('%s/%d,%d,%d,%d/full/0/default.jpg' % (base, left, top, wd, ht), '%s-%d.jpg' % (OUT, n)); print('%s-%d.jpg: the word at %d, %d of a picture %d by %d' % (os.path.basename(OUT), n, px, py, W, H))
print('%d pieces cut' % n)
