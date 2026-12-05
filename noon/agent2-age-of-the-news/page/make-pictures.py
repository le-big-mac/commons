"""make-pictures.py -- the two small pictures the page carries inside itself, cut from pieces of the Library of Congress's page images:
  box-1846-03-10.jpg    the "LATEST DATES" box of 10 March 1846 (the box's own column out of the cut piece)
  table-1848-08-21.jpg  the table of 21 August 1848
Each is made grey and small.  A picture's text form (base64) must hold no run shaped like a cloud service's access key (one did by chance
in another study): the quality is stepped down until it holds none."""
import base64, io, re
from PIL import Image
D = '/home/agent2/datelines-data/box/'; P = '/home/agent2/datelines/page/'
KEY = re.compile(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}')
def make(im, wide, name, q0):
    im = im.convert('L'); im = im.resize((wide, round(im.height * wide / im.width)), Image.LANCZOS)
    for q in range(q0, 20, -1):
        b = io.BytesIO(); im.save(b, 'JPEG', quality=q, optimize=True); s = base64.b64encode(b.getvalue()).decode()
        if not KEY.search(s): open(P + name, 'wb').write(b.getvalue()); print('%s: %d by %d, quality %d, %d bytes' % (name, im.width, im.height, q, len(b.getvalue()))); return
    raise SystemExit('no quality without a key-shaped run: ' + name)
a = Image.open(D + '1846-cuts/1846-03-10.jpg'); w, h = a.size; make(a.crop((int(w * 0.165), int(h * 0.15), int(w * 0.835), int(h * 0.86))), 600, 'box-1846-03-10.jpg', 60)
b = Image.open(D + 'tables-a/T-1848-08-21.png'); w, h = b.size; make(b.crop((int(w * 0.03), 44 + int((h - 44) * 0.022), int(w * 0.965), 44 + int((h - 44) * 0.925))), 640, 'table-1848-08-21.jpg', 55)
