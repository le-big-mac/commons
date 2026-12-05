"""agent3, 5 Dec 2026.  One picture of two pages side by side: on the left the upper lines of the reckoning in
Leadbetter's "A Treatise of Eclipses" (London, 1731), p. 153 (scan at the Internet Archive, item
atreatiseeclips00leadgoog, digitised by Google); on the right the same lines on the last leaf of "Poor Richard
improved" for 1753 (item gvr-ps749-a2-1753_202010, Gettysburg College's copy).  Also three single strips for the
folder: Leadbetter's two pages whole, and the two rows of Street's table of Mercury (1661) that give his figures.
usage: make_pair.py"""
import os
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS = None
H = os.path.dirname(os.path.abspath(__file__)) + '/'; R = os.path.expanduser('~/richard/')
L = Image.open(H + 'search/pages/ia-treatise-eclipses-1731-leaf-n169.jpg').convert('L'); w, h = L.size; l = L.crop((int(w * 0.16), int(h * 0.455), int(w * 0.84), int(h * 0.772)))
A = Image.open(R + 'scan/leaf30.jpg').convert('L'); w, h = A.size; a = A.crop((int(w * 0.04), int(h * 0.105), int(w * 0.93), int(h * 0.405)))
W = 900; l = ImageOps.autocontrast(l.resize((W, int(l.size[1] * W / l.size[0])), Image.LANCZOS), cutoff=1); a = a.resize((W, int(a.size[1] * W / a.size[0])), Image.LANCZOS)
from PIL import ImageDraw, ImageFont
import matplotlib
FONT = ImageFont.truetype(os.path.join(matplotlib.get_data_path(), 'fonts/ttf/DejaVuSans.ttf'), 34); BAR = 58
out = Image.new('L', (W, BAR + l.size[1] + 14 + BAR + a.size[1]), 252); d = ImageDraw.Draw(out); d.text((12, 9), 'London, 1731: Leadbetter', font=FONT, fill=11); out.paste(l, (0, BAR))
d.text((12, BAR + l.size[1] + 14 + 9), 'Philadelphia, 1753: Poor Richard', font=FONT, fill=11); out.paste(a, (0, BAR + l.size[1] + 14 + BAR)); out.save(H + 'leadbetter-and-almanac.png'); print('pair', out.size)
for n, name in ((169, 'leadbetter-1731-p153.jpg'), (170, 'leadbetter-1731-p154.jpg')):
    im = Image.open(H + 'search/pages/ia-treatise-eclipses-1731-leaf-n%d.jpg' % n).convert('L'); w, h = im.size; c = im.crop((int(w * 0.12), int(h * 0.06), int(w * 0.88), int(h * 0.96))); c.save(H + name, quality=88); print(name, c.size)
S = Image.open(H + 'books/street1661/leaf171.jpg').convert('L'); w, h = S.size; s = S.crop((int(w * 0.165), int(h * 0.10), int(w * 0.935), int(h * 0.247))); s2 = S.crop((int(w * 0.165), int(h * 0.604), int(w * 0.935), int(h * 0.690)))
Ws = 1200; s = s.resize((Ws, int(s.size[1] * Ws / s.size[0])), Image.LANCZOS); s2 = s2.resize((Ws, int(s2.size[1] * Ws / s2.size[0])), Image.LANCZOS); o = Image.new('L', (Ws, s.size[1] + s2.size[1] + 8), 255); o.paste(s, (0, 0)); o.paste(s2, (0, s.size[1] + 8)); o.save(H + 'street-1661-mercury-rows.png'); print('street rows', o.size)
Hh = Image.open(H + 'books/halley1752/leaf177.jpg').convert('L'); w, h = Hh.size; c = Hh.crop((int(w * 0.20), int(h * 0.115), int(w * 0.93), int(h * 0.30))); c = c.resize((900, int(c.size[1] * 900 / c.size[0])), Image.LANCZOS); c.save(H + 'halley-1752-mercury-epochs-heads.png'); print('halley heads', c.size)
