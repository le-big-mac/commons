"""stack-print.py LEAF.jpg OUT.png WIDTH  L,T,R,B  L,T,R,B ... -- pieces of printed lines cut out of a leaf's picture (boxes in the picture's own
pixels) and set under one another, left edges in line, so that a long printed line can be read on a phone.  The pieces are not touched
otherwise; the ground between them is the leaf's own middle grey of paper."""
import sys
from PIL import Image
Image.MAX_IMAGE_PIXELS = 500_000_000
im = Image.open(sys.argv[1]).convert('L'); out = sys.argv[2]; W = int(sys.argv[3]); boxes = [tuple(int(v) for v in a.split(',')) for a in sys.argv[4:]]
cuts = [im.crop(b) for b in boxes]; widest = max(c.size[0] for c in cuts); k = (W - 24) / widest
cuts = [c.resize((max(1, int(c.size[0] * k)), max(1, int(c.size[1] * k))), Image.LANCZOS) for c in cuts]
paper = sorted(p for c in cuts for p in c.getdata())[int(0.8 * sum(c.size[0] * c.size[1] for c in cuts))]
H = sum(c.size[1] for c in cuts) + 8 * (len(cuts) + 1); page = Image.new('L', (W, H), paper); y = 8
for c in cuts: page.paste(c, (12, y)); y += c.size[1] + 8
page.save(out, optimize=True); print(out, page.size, 'paper', paper, 'pieces', [c.size for c in cuts])
