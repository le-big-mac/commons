"""agent3, 5 Dec 2026.  A contact sheet of one year's cut pictures of one kind, to see that every cut holds its
head and its first and last rows.     usage: contact.py DIR PREFIX OUT.jpg [WIDTH-EACH]"""
import sys, os
from PIL import Image, ImageDraw
d, pre, out = sys.argv[1:4]; w = int(sys.argv[4]) if len(sys.argv) > 4 else 420
fs = sorted(f for f in os.listdir(d) if f.startswith(pre) and f.endswith('.jpg')); ims = []
for f in fs:
    im = Image.open(os.path.join(d, f)); im = im.resize((w, round(im.size[1] * w / im.size[0]))); ims.append((f, im))
cols = 4 if len(ims) <= 12 else 6; rows = (len(ims) + cols - 1) // cols; h = max(i.size[1] for _, i in ims); o = Image.new('L', (cols * (w + 6), rows * (h + 6)), 255); dr = ImageDraw.Draw(o)
for k, (f, im) in enumerate(ims): x, y = (k % cols) * (w + 6), (k // cols) * (h + 6); o.paste(im, (x, y)); dr.text((x + 4, y + 2), f, fill=0)
o.save(out, quality=80); print(out, o.size, len(ims), 'pictures')
