"""names-make.py OUTDIR -- for my own reading of the PLACE of each move on a great old day (comparison T): a taller strip of the scan
of 1816 above and at the date, six to a sheet, with the item's number.  The key (the program's reading) goes to OUTDIR/names-key.csv."""
import sys, os, csv, importlib.util
sys.path.insert(0, '/home/agent2/fairs'); import fairlib as F, feasts
spec = importlib.util.spec_from_file_location('eyemake', '/home/agent2/fairs/eye-make.py')
src = open('/home/agent2/fairs/eye-make.py', encoding='utf-8').read().split("RA, RB = F.read(")[0]      # its functions, not its run
ns = {'__name__': 'eyemake'}; sys.argv = [sys.argv[0], sys.argv[1]]; exec(compile(src, 'eye-make.py', 'exec'), ns)
from PIL import Image, ImageDraw
out = sys.argv[1]; TX, ED = ns['TX'], ns['ED']
RA, RB = F.read(TX + ED['A'] + '/text.txt'), F.read(TX + ED['B'] + '/text.txt'); rows, stats = F.compare_read(RA, RB)
LB = ns['leaves'](ED['B']); moved = [r for r in rows if F.kind(r) == 'plus1' and feasts.group(r[0], r[1]) == 'great']
blocks = []; key = []
for n, r in enumerate(moved, 1):
    loc = ns['locate'](LB, RB[0], r[6])
    if not loc: key.append((n, r[0], r[1], r[3], r[4], '', 'not found')); continue
    k, (word, l, b, rr, t), pw, ph = loc; leaf = ns['KEPT']['B'][k]; im = ns['picture'](ED['B'], leaf, 1400); s = im.width / pw; f = 1400 / im.width
    top = int(max(0, t * s - 300 / f)); bot = int(min(im.height, b * s + 50 / f)); cut = im.crop((0, top, im.width, bot)).resize((1400, int((bot - top) * f)))
    d = ImageDraw.Draw(cut); d.rectangle([l * s * f - 7, (t * s - top) * f - 7, rr * s * f + 7, (b * s - top) * f + 7], outline=(214, 40, 40), width=2)
    blk = Image.new('RGB', (1400, cut.height + 24), 'white'); ImageDraw.Draw(blk).text((6, 5), 'MOVE %d' % n, fill='black'); blk.paste(cut, (0, 24)); blocks.append(blk)
    key.append((n, r[0], r[1], r[3], r[4], leaf, ' '.join(x[3] for x in RB[0][max(0, r[6] - 10):r[6] + 2])))
for k in range(0, len(blocks), 5):
    sh = blocks[k:k + 5]; im = Image.new('RGB', (1400, sum(b.height for b in sh) + 6 * len(sh)), (200, 200, 200)); y = 0
    for b in sh: im.paste(b, (0, y)); y += b.height + 6
    im.save('%s/names-%02d.png' % (out, k // 5 + 1))
with open(out + '/names-key.csv', 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['move', 'month_a', 'day_a', 'month_b', 'day_b', 'leaf_1816', 'words_1816']); w.writerows(key)
print(len(moved), 'moves;', len(blocks), 'strips on', (len(blocks) + 4) // 5, 'sheets')
