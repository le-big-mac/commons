"""table_pictures.py TABLESDIR OUTA OUTB KEYFILE SEED [remake] -- the pictures of the 1848 tables for two readers: OUTA/T-DATE.png under the table's
date, OUTB/Qnn.png under a code, in a shuffled order (KEYFILE: code, date).  Only tables that have no picture yet are made, and their
codes go on after the last code in KEYFILE, so a first batch's codes stay as they were.  A picture is the cut piece's upper 82 per
cent and left 80 per cent (the table's own column) with its label above."""
import glob, os, random, sys
from PIL import Image, ImageDraw, ImageFont
T, OA, OB, KEY, SEED = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]); font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
key = [l.rstrip('\n').split('\t') for l in open(KEY, encoding='utf-8')] if os.path.exists(KEY) else []; have = set(d for c, d in key); last = max([int(c[1:]) for c, d in key] or [0])
new = sorted(os.path.basename(f)[:10] for f in glob.glob(os.path.join(T, '*.jpg')) if os.path.basename(f)[:10] not in have); order = new[:]; random.Random(SEED).shuffle(order)
whole = set(l.split('\t')[0] for l in open(os.path.join(T, 'cuts.tsv'), encoding='utf-8') if 'cut again around' in l)          # pieces cut to the table itself
def make(d, label, out):
    im = Image.open(os.path.join(T, d + '.jpg')).convert('L')
    if d not in whole: im = im.crop((0, 0, int(im.width * 0.80), int(im.height * 0.82)))
    else: im = im.crop((0, 0, im.width, min(im.height, 1750)))          # a piece cut to the table: the table stands at its head, and what hangs below 1750 pixels is other matter
    sheet = Image.new('L', (im.width, im.height + 44), 255); ImageDraw.Draw(sheet).text((8, 4), label, fill=0, font=font); sheet.paste(im, (0, 44)); sheet.save(out)
with open(KEY, 'a', encoding='utf-8') as k:
    for i, d in enumerate(order): code = 'Q%02d' % (last + i + 1); make(d, 'TABLE ' + code, os.path.join(OB, code + '.png')); k.write('%s\t%s\n' % (code, d))
for d in new: make(d, 'TABLE ' + d, os.path.join(OA, 'T-%s.png' % d))
if len(sys.argv) > 6 and sys.argv[6] == 'remake':          # the pieces cut again since their pictures were made: the pictures made again under the same codes
    for c, d in key:
        if d in whole and os.path.exists(os.path.join(T, d + '.jpg')): make(d, 'TABLE ' + c, os.path.join(OB, c + '.png')); make(d, 'TABLE ' + d, os.path.join(OA, 'T-%s.png' % d))
    print('remade: %d' % sum(1 for c, d in key if d in whole and os.path.exists(os.path.join(T, d + '.jpg'))))
print('%d new tables: %s; codes Q%02d to Q%02d' % (len(new), ' '.join(new), last + 1, last + len(new)))
