"""eye.py ROOT ITEM PLAN.csv OUT.png [N] -- for the eye: N leaves from the head of a copy's table (top row) and N from its end (bottom row),
side by side at one size, their leaf numbers and arguments beneath."""
import csv, os, sys
from PIL import Image, ImageDraw
root, it, plan, out = sys.argv[1:5]; n = int(sys.argv[5]) if len(sys.argv) > 5 else 6
rows = [r for r in csv.DictReader(open(plan)) if r['identifier'] == it and r['role'] == 'table' and os.path.exists(os.path.join(root, it, 'pages', 'leaf%04d.jpg' % int(r['leaf'])))]
pick = rows[:n] + rows[-n:]; w = 230; ims = []
for r in pick:
    im = Image.open(os.path.join(root, it, 'pages', 'leaf%04d.jpg' % int(r['leaf']))).convert('RGB'); ims.append((r, im.resize((w, round(im.height * w / im.width)), Image.BOX)))
H = max(i.height for _, i in ims) + 14; S = Image.new('RGB', (n * (w + 4), 2 * H), (128, 128, 128)); d = ImageDraw.Draw(S)
for k, (r, im) in enumerate(ims):
    x, y = (k % n) * (w + 4), (k // n) * H; S.paste(im, (x, y)); d.text((x + 2, y + H - 13), 'leaf %s  argument %s' % (r['leaf'], r['argument']), fill=(255, 255, 255))
S.save(out); print(S.size)
