"""box_sheet_shuffled.py CUTSDIR OUTPREFIX PER KEYFILE SEED [START] -- the same pieces as box_sheet.py puts on sheets, but in a shuffled order and
each under a CODE (P001, P002, ...) instead of its date, so that a reader cannot carry a date over from the day before.  KEYFILE gets
the code of each date (kept from the reader).  Writes OUTPREFIX-01.png, ... and prints which codes stand on which sheet."""
import glob, os, random, sys
from PIL import Image, ImageDraw, ImageFont
D, OUT, PER, KEY, SEED = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], int(sys.argv[5]); START = int(sys.argv[6]) if len(sys.argv) > 6 else 1          # START: the first code's number (a second class of pieces goes on after the first)
fs = sorted(glob.glob(os.path.join(D, '*.jpg'))); random.Random(SEED).shuffle(fs)
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
except Exception: font = ImageFont.load_default()
WID = 760; key = open(KEY, 'a', encoding='utf-8')
for s in range(0, len(fs), PER):
    ims = []
    for j, f in enumerate(fs[s:s + PER]):
        code = 'P%03d' % (s + j + START); key.write('%s\t%s\n' % (code, os.path.basename(f)[:10]))
        im = Image.open(f).convert('L'); im = im.resize((WID, max(1, round(im.height * WID / im.width)))); ims.append((code, im))
    cols = 2; rows = (len(ims) + 1) // 2; ch = max(im.height for d, im in ims) + 44
    sheet = Image.new('L', (cols * (WID + 20) + 20, rows * ch + 20), 255); dr = ImageDraw.Draw(sheet)
    for i, (d, im) in enumerate(ims):
        x = 20 + (i % cols) * (WID + 20); y = 10 + (i // cols) * ch; dr.text((x, y), d, fill=0, font=font); sheet.paste(im, (x, y + 36))
    name = '%s-%02d.png' % (OUT, s // PER + 1); sheet.save(name); print('%s: %s to %s (%d pieces), %d by %d' % (os.path.basename(name), ims[0][0], ims[-1][0], len(ims), sheet.width, sheet.height))
