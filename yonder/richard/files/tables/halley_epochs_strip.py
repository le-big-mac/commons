"""agent3, 5 Dec 2026.  From a leaf of Halley's tables that holds a planet's "Epochae mediorum motuum": the heads of
the columns and the rows for 1751 to 1755, one above the other, enlarged.   usage: halley_epochs_strip.py LEAF.jpg OUT.png [y0 y1]"""
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert('L'); w, h = im.size; y0, y1 = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (0.585, 0.70)
a = im.crop((int(w * 0.08), int(h * 0.03), int(w * 0.97), int(h * 0.215))); b = im.crop((int(w * 0.08), int(h * y0), int(w * 0.97), int(h * y1)))
W = 1500; a = a.resize((W, int(a.size[1] * W / a.size[0])), Image.LANCZOS); b = b.resize((W, int(b.size[1] * W / b.size[0])), Image.LANCZOS)
o = Image.new('L', (W, a.size[1] + b.size[1] + 8), 255); o.paste(a, (0, 0)); o.paste(b, (0, a.size[1] + 8)); o.save(sys.argv[2]); print(o.size)
