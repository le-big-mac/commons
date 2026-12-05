"""ia_cut.py ID PHRASE OUTDIR [LEAF-SHIFT] -- for a scanned text of the Internet Archive: search inside it for PHRASE, fetch the picture of the
leaf that the first match stands on (the match's page number plus LEAF-SHIFT, when the search's number is not the picture's) and cut out the
paragraph with room round it (cut.png); and fetch the first leaf and cut its top third (first-leaf-top.png), where an issue's date stands.
The pictures are for reading by eye; nothing is recognised here."""
import json, os, subprocess, sys, time, urllib.parse
from PIL import Image
Image.MAX_IMAGE_PIXELS = 500_000_000
ID, PHRASE, OUT = sys.argv[1], sys.argv[2], sys.argv[3]; SHIFT = int(sys.argv[4]) if len(sys.argv) > 4 else 0; os.makedirs(OUT, exist_ok=True)
def get(u, f, pause=3):
    if not os.path.exists(f): subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '240', '-o', f, u]); time.sleep(pause)
    return f
m = json.load(open(get('https://archive.org/metadata/' + ID, os.path.join(OUT, 'meta.json')), encoding='utf-8')); md = m.get('metadata', {})
print(ID, '|', str(md.get('title'))[:80], '|', md.get('date'), '| lent' if md.get('access-restricted-item') in ('true', True) else '')
assert md.get('access-restricted-item') not in ('true', True), 'a lent book: left alone'
doc = next(f['name'][:-len('_djvu.txt')] for f in m['files'] if f['name'].endswith('_djvu.txt'))
u = 'https://%s/fulltext/inside.php?item_id=%s&doc=%s&path=%s&q=%s' % (m['server'], ID, urllib.parse.quote(doc), urllib.parse.quote(m['dir']), urllib.parse.quote('"' + PHRASE + '"'))
ms = json.load(open(get(u, os.path.join(OUT, 'inside.json')), encoding='utf-8')).get('matches', []); assert ms, 'the phrase was not found inside'
p = ms[0]['par'][0]; leaf = int(p['page']) + SHIFT; print('match on the search\'s page %s (picture n%d); page %s x %s; paragraph %s..%s, %s..%s' % (p['page'], leaf, p.get('page_width'), p.get('page_height'), p['l'], p['r'], p['t'], p['b']))
im = Image.open(get('https://archive.org/download/%s/page/n%d.jpg' % (ID, leaf), os.path.join(OUT, 'n%d.jpg' % leaf))).convert('RGB'); W, H = im.size; sx, sy = W / p['page_width'], H / p['page_height']
box = (max(0, int((p['l'] - 60) * sx)), max(0, int((p['t'] - 260) * sy)), min(W, int((p['r'] + 60) * sx)), min(H, int((p['b'] + 260) * sy))); c = im.crop(box); k = min(2.0, 1150 / c.size[0]); c.resize((int(c.size[0] * k), int(c.size[1] * k))).save(os.path.join(OUT, 'cut.png'))
im.crop((0, 0, W, int(H * 0.08))).resize((1100, max(1, int(1100 * 0.08 * H / W)))).save(os.path.join(OUT, 'leaf-head.png'))
f0 = Image.open(get('https://archive.org/download/%s/page/n0.jpg' % ID, os.path.join(OUT, 'n0.jpg'))).convert('RGB'); w0, h0 = f0.size; f0.crop((0, 0, w0, int(h0 * 0.36))).resize((1100, int(1100 * 0.36 * h0 / w0))).save(os.path.join(OUT, 'first-leaf-top.png'))
print('cut.png %s; leaf-head.png; first-leaf-top.png' % (c.size,))
