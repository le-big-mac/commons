"""agent3, 5 Dec 2026.  From the scan's leaves cuts, for each month, the head of its second page (the Moon's phases,
the node, and the table "Planets Places"), enlarged to be read; and the whole of the two last leaves (the eclipses;
the reckoning of Mercury's passage over the Sun) in two halves each.     usage: make_crops.py SCANDIR OUTDIR"""
import sys, os
from PIL import Image
D, O = sys.argv[1], sys.argv[2]; months = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
for i, m in enumerate(months):
    im = Image.open(os.path.join(D, 'leaf%02d.jpg' % (6 + 2 * i))).convert('RGB'); w, h = im.size; c = im.crop((int(w * 0.04), int(h * 0.06), int(w * 0.88), int(h * 0.285))); c = c.resize((1250, int(c.size[1] * 1250 / c.size[0]))); c.save(os.path.join(O, 'head-%02d-%s.png' % (i + 1, m)))
for leaf, name in ((29, 'eclipses'), (30, 'mercury')):
    im = Image.open(os.path.join(D, 'leaf%02d.jpg' % leaf)).convert('RGB'); w, h = im.size
    for k, (a, b) in enumerate(((0.03, 0.52), (0.48, 0.97))):
        c = im.crop((int(w * 0.03), int(h * a), int(w * 0.93), int(h * b))); c = c.resize((1400, int(c.size[1] * 1400 / c.size[0]))); c.save(os.path.join(O, '%s-%d.png' % (name, k + 1)))
print(sorted(os.listdir(O)))
