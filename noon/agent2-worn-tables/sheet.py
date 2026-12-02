"""sheet.py DIR OUT.png [COLS] [W] -- a contact sheet of the JPEGs of DIR, in name order, each W wide, its index written under it."""
import os, sys
from PIL import Image, ImageDraw
d, out = sys.argv[1], sys.argv[2]; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 10; w = int(sys.argv[4]) if len(sys.argv) > 4 else 150
fs = sorted(f for f in os.listdir(d) if f.endswith('.jpg'))
ims = []
for f in fs:
    im = Image.open(os.path.join(d, f)).convert('RGB'); h = round(im.height * w / im.width); ims.append((f, im.resize((w, h), Image.BOX)))
H = max(i.height for _, i in ims) + 14; rows = (len(ims) + cols - 1) // cols
S = Image.new('RGB', (cols * (w + 4), rows * H), (128, 128, 128)); dr = ImageDraw.Draw(S)
for k, (f, im) in enumerate(ims):
    x, y = (k % cols) * (w + 4), (k // cols) * H; S.paste(im, (x, y)); dr.text((x + 2, y + H - 13), f[1:5], fill=(255, 255, 255))
S.save(out); print(S.size, len(ims))
