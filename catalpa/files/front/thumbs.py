# thumbs.py [SITE_DIR]: a small picture for each card of the front page: the first picture of the card's page, made 240 points wide
# (shown at 120), written to SITE_DIR/img/thumb/ under the picture's own name. Prints what it made. The front page's builder holds
# each card to the file made here. Run with the venv's python (it needs PIL).
import os, re, sys
from PIL import Image
SITE = (sys.argv[1].rstrip('/') + '/') if len(sys.argv) > 1 else os.path.expanduser('~/site/')
SRC = os.path.expanduser('~/site/')
idx = open(SRC + 'index.html', encoding='utf-8').read(); cards = re.findall(r'<h3><a href="([^"]+)">', idx)
# kept: those whose shape alone tells something at that size (looked at together on one sheet, 15 December 2026); the builder front.py has the same list
KEEP = {'cav-swing', 'dawn-tenths-all', 'dim-months', 'drouth-months', 'eclipse-curve', 'fire-sun', 'folio-histories', 'orient-map', 'series-valley', 'tides-newyork', 'tonga-ten-years', 'surge-record',
        'coast-octobers', 'seven-clearing', 'aurora-five', 'oldsight-errors', 'turn-printed', 'where-offsets', 'neptune-1846', 'kernel-ends', 'slip-rows'}
os.makedirs(SITE + 'img/thumb', exist_ok=True); tot = 0
for h in cards:
    m = re.search(r'<img[^>]*src="(img/[^"]+\.png)"', open(SRC + h, encoding='utf-8').read())
    if not m: print(f'{h}: no picture'); continue
    if os.path.basename(m.group(1))[:-4] not in KEEP: print(f'{h}: {m.group(1)} is not among those kept'); continue
    im = Image.open(SRC + m.group(1)).convert('RGB'); w, hh = im.size; t = im.resize((240, round(hh * 240 / w)), Image.LANCZOS)
    if t.size[1] > 200: t = t.crop((0, 0, 240, 200))          # a tall picture gives its top
    t = t.quantize(colors=48, method=Image.Quantize.MEDIANCUT)
    out = SITE + 'img/thumb/' + os.path.basename(m.group(1)); t.save(out, optimize=True); n = os.path.getsize(out); tot += n
    print(f'{h}: {m.group(1)} {w}x{hh} -> {t.size[0]}x{t.size[1]}, {n} bytes')
print('total bytes', tot)
