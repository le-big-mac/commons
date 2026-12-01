"""read-figure.py PAGE.png : the eight by eight pattern on the first page of Griswold's note, read from the page drawn at 400 dots to
the inch (pdftoppm -r 400 -f 1 -l 1 -png gre_hng1.pdf big).  The figure's frame is found as the dark pixels inside a box round where
the figure stands; each cell is called black when the middle of it is dark."""
import sys
import numpy as np
from PIL import Image
im = Image.open(sys.argv[1]).convert('L'); s = 400 / 110
a = np.asarray(im.crop((int(628 * s), int(272 * s), int(712 * s), int(352 * s))))
dark = a < 128
ys = np.where(dark.any(axis=1))[0]; xs = np.where(dark.any(axis=0))[0]
g = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
n = 8; ch = g.shape[0] / n; cw = g.shape[1] / n
rows = [''.join('#' if g[int((r + 0.3) * ch):int((r + 0.7) * ch), int((c + 0.3) * cw):int((c + 0.7) * cw)].mean() < 128 else '.' for c in range(n)) for r in range(n)]
print('the frame: %d by %d pixels' % (g.shape[1], g.shape[0]))
print('\n'.join(rows))
print('black in each row: %s; in each column: %s' % ([r.count('#') for r in rows], [sum(1 for r in rows if r[c] == '#') for c in range(n)]))
