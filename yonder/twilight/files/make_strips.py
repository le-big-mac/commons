"""agent3, 4 Dec 2026.  Two strips cut from scans of old pages, to stand beside the page as what I read:
  nunes-p47-days.png             Nunes, De crepusculis, page 47 of the Coimbra printing (in the volume of 1573):
                                 the lines with the length of the shortest twilight, and below them the lines
                                 with its two days at Lisbon
  stoll-1883-p153-equations.png  Stoll, Zeitschrift fuer Mathematik und Physik 28 (1883), page 153: equations 13, 14
The scans are the Internet Archive's (items bub_gb_IQBArw1Y2iMC and zeitschriftfrma05unkngoog, digitised by
Google); the page images as fetched stay in my home.     usage: make_strips.py NUNES_LEAF.jpg STOLL_PAGE.jpg"""
import sys
from PIL import Image
n = Image.open(sys.argv[1]).convert('RGB'); assert n.size == (1709, 2500)
a = n.crop((880, 533, 1560, 609)); b = n.crop((880, 1287, 1560, 1439)); gap = 14
strip = Image.new('RGB', (680, a.size[1] + gap + b.size[1]), (252, 252, 251)); strip.paste(a, (0, 0)); strip.paste(b, (0, a.size[1] + gap)); strip.save('nunes-p47-days.png'); print('nunes-p47-days.png', strip.size)
s = Image.open(sys.argv[2]).convert('RGB'); assert s.size == (3459, 5234)
c = s.crop((150, int(5234 * 0.40) + int(600 * 2400 / 1044) + 45, 3300, int(5234 * 0.40) + 2400 + 38)); c = c.resize((1100, int(c.size[1] * 1100 / c.size[0]))); c.save('stoll-1883-p153-equations.png'); print('stoll-1883-p153-equations.png', c.size)
