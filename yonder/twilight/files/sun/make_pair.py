"""agent3, 5 Dec 2026.  One picture of the same eight days in two books: on the left the Sun's column of February 1537
in the Tuebingen ephemerides (printed 1533; Internet Archive item ARes21418, leaf 199); on the right the days, January and February in
Nunes's "Tauoa primeira. 1537." (Tratado da sphera, Lisbon 1537; item tratadodaspherac00sacr, leaf 177, which
stands sideways on its page and is turned upright here).  Each part under a line of lettering.  Grey, for the page.
usage: make_pair.py EPHEMERIS_LEAF.jpg NUNES_LEAF.jpg OUT.png"""
import sys, os
from PIL import Image, ImageOps, ImageDraw, ImageFont
import matplotlib
F = ImageFont.truetype(os.path.join(matplotlib.get_data_path(), 'fonts/ttf/DejaVuSans.ttf'), 26)
e = Image.open(sys.argv[1]).convert('L'); w, h = e.size; e = e.crop((int(w * 0.215), int(h * 0.527), int(w * 0.405), int(h * 0.694)))      # days 21 to 28, with the saints' names, the day and the Sun's degrees and minutes
n = Image.open(sys.argv[2]).convert('L').rotate(-90, expand=True); x0, y0, W = 589, 632, 3025
nn = n.crop((x0 - 25, 2050, x0 + int(0.03 * W) + 522, 2625))      # one unbroken piece of the page: the days, January, February; days 21 to 28
H = 520; e = ImageOps.autocontrast(e.resize((int(e.size[0] * H / e.size[1]), H), Image.LANCZOS), cutoff=1); nn = ImageOps.autocontrast(nn.resize((int(nn.size[0] * H / nn.size[1]), H), Image.LANCZOS), cutoff=1)
gap, bar = 40, 78; o = Image.new('L', (e.size[0] + gap + nn.size[0], bar + H), 252); d = ImageDraw.Draw(o)
d.text((6, 6), 'Tübingen, printed 1533:', font=F, fill=11); d.text((6, 38), 'the ephemerides, February 1537', font=F, fill=11); d.text((e.size[0] + gap + 6, 6), 'Lisbon, 1537: Nunes,', font=F, fill=11); d.text((e.size[0] + gap + 6, 38), 'first table: days, January, February', font=F, fill=11)
o.paste(e, (0, bar)); o.paste(nn, (e.size[0] + gap, bar)); o.save(sys.argv[3]); print(sys.argv[3], o.size)
