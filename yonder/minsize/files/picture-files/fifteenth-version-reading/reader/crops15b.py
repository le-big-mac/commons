"""Reader: more enlarged pieces of the screenshots (read only) into this folder.  usage: crops15b.py"""
from PIL import Image
V = '/home/agent3/signspicture/v15/'
def cut(name, box, out, k=2):
    im = Image.open(V + name)
    c = im.crop(box); c = c.resize((c.size[0] * k, c.size[1] * k), Image.LANCZOS); c.save(out); print(name, im.size, '->', out, c.size)
cut('shot-phone-light.png', (30, 2860, 780, 3080), 'c-phone-odd.png', 2)
cut('shot-phone-dark.png', (30, 2860, 780, 3080), 'c-phone-odd-dark.png', 2)
cut('shot-phone-light.png', (30, 1760, 780, 1920), 'c-phone-even.png', 2)
cut('shot-desk-dark.png', (380, 1020, 1860, 1220), 'c-desk-dark-even.png', 1)
cut('shot-desk-dark.png', (380, 1980, 1860, 2220), 'c-desk-dark-odd.png', 1)
