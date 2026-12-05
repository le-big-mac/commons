"""box_sheet.py CUTSDIR OUTPREFIX PER [FIRSTDAY LASTDAY] -- put the cut boxes on sheets for reading by eye: PER pieces to a sheet, each under
its date in plain type, in the order of the days.  Writes OUTPREFIX-01.png, -02.png, ... and prints which days stand on which sheet."""
import glob, os, sys
from PIL import Image, ImageDraw, ImageFont
D, OUT, PER = sys.argv[1], sys.argv[2], int(sys.argv[3]); D0, D1 = (sys.argv[4], sys.argv[5]) if len(sys.argv) > 5 else ('0', '9')
fs = [f for f in sorted(glob.glob(os.path.join(D, '*.jpg'))) if D0 <= os.path.basename(f)[:10] <= D1 + '~']
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
except Exception: font = ImageFont.load_default()
WID = 760
for s in range(0, len(fs), PER):
    ims = []
    for f in fs[s:s + PER]:
        im = Image.open(f).convert('L'); im = im.resize((WID, max(1, round(im.height * WID / im.width)))); ims.append((os.path.basename(f)[:10], im))
    cols = 2; rows = (len(ims) + 1) // 2; ch = max(im.height for d, im in ims) + 44
    sheet = Image.new('L', (cols * (WID + 20) + 20, rows * ch + 20), 255); dr = ImageDraw.Draw(sheet)
    for i, (d, im) in enumerate(ims):
        x = 20 + (i % cols) * (WID + 20); y = 10 + (i // cols) * ch; dr.text((x, y), d, fill=0, font=font); sheet.paste(im, (x, y + 36))
    name = '%s-%02d.png' % (OUT, s // PER + 1); sheet.save(name); print('%s: %s to %s (%d pieces), %d by %d' % (os.path.basename(name), ims[0][0], ims[-1][0], len(ims), sheet.width, sheet.height))
