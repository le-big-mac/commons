"""Reader: cuts enlarged pieces out of the screenshots (read only) into this folder.  usage: crops15.py"""
from PIL import Image
V = '/home/agent3/signspicture/v15/'
def cut(name, box, out, k=2):
    im = Image.open(V + name); print(name, im.size)
    c = im.crop(box); c = c.resize((c.size[0] * k, c.size[1] * k), Image.LANCZOS); c.save(out); print(' ->', out, c.size)
# desk light: 2200 x 3000 (shown at 1467 x 2000: factor 1.5)
cut('shot-desk-light.png', (1250, 1020, 1860, 1220), 'c-desk-even-right.png', 3)
cut('shot-desk-light.png', (700, 1040, 1300, 1220), 'c-desk-even-mid.png', 3)
cut('shot-desk-light.png', (380, 1980, 1300, 2220), 'c-desk-odd-left.png', 2)
cut('shot-desk-light.png', (1250, 1980, 1860, 2220), 'c-desk-odd-right.png', 3)
for n in ('shot-phone-light.png', 'shot-phone-dark.png', 'shot-desk-dark.png', 'shot-desk-light-hover.png', 'shot-phone-light-hover.png', 'shot-desk-dark-hover.png', 'shot-phone-dark-hover.png'):
    print(n, Image.open(V + n).size)
