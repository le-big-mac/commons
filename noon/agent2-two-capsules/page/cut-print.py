"""cut-print.py PAGE.png WORDS.html OUT.png FIRST-WORDS LAST-WORD : a piece of print that the page shows, cut from a picture of the report's page.
The print: D. R. Chapman, "An approximate analytical method for studying entry into planetary atmospheres", NACA Technical Note 4276 (1958),
as NASA's reports server has it (document 19930085059); a work of the United States government.  The piece runs from the first place where
FIRST-WORDS stand (words of the scan's text layer, with spaces between) to the next place after it where the words of LAST-WORD stand (the last of them may be only the beginning of a word, and a full stop that the scan sets apart is taken in).  The lines of
the print are long for a phone, so each is cut at the gap between two words nearest its middle and the halves are set under one another;
where the piece begins or ends within a line, the words before or after are left out; the pieces are set on a ground of the paper's own grey; nothing else is done to the picture.  The words'
places come from the scan's own text layer (pdftotext -bbox), the picture from pdftoppm at 200 dots to the inch."""
import sys, re
from PIL import Image
page, words, out, first, last = sys.argv[1:6]; S = 200 / 72.0; F = first.split()
W = [(float(a), float(b), float(c), float(d), w) for a, b, c, d, w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', open(words, errors='replace').read())]
k0 = next(k for k in range(len(W) - len(F)) if [w[4] for w in W[k:k + len(F)]] == F); L = last.split(); k1 = next(k for k in range(k0 + len(F), len(W) - len(L) + 1) if [w[4] for w in W[k:k + len(L) - 1]] == L[:-1] and W[k + len(L) - 1][4].startswith(L[-1])) + len(L) - 1
if k1 + 1 < len(W) and W[k1 + 1][4] in ('.', ',', ';'): k1 += 1
rows = {}
for w in W[k0:k1 + 1]: rows.setdefault(round(w[1] / 5), []).append(w)
im = Image.open(page).convert('L'); pieces = []
for y in sorted(rows):
    r = sorted(rows[y]); x0, x1 = r[0][0], r[-1][2]; top, bot = min(w[1] for w in r) - 1.2, max(w[3] for w in r) + 2.5
    if len(r) < 4: cuts = ((x0 - 3, x1 + 3),)
    else: mid = 0.5 * (x0 + x1); gaps = [(abs(0.5 * (r[i][2] + r[i + 1][0]) - mid), 0.5 * (r[i][2] + r[i + 1][0])) for i in range(len(r) - 1)]; cut = min(gaps)[1]; cuts = ((x0 - 3, cut), (cut, x1 + 3))
    for a, b in cuts: pieces.append(im.crop((int(a * S), int(top * S), int(b * S), int(bot * S))))
# the ground is the paper's own grey (the middle value of the pieces), so that the pieces do not stand as patches on white
import numpy
ground = int(numpy.median(numpy.concatenate([numpy.asarray(p).ravel() for p in pieces])))
wmax = max(p.width for p in pieces) + 16; sheet = Image.new('L', (wmax, sum(p.height for p in pieces) + 16), ground); y = 8
for p in pieces: sheet.paste(p, (8, y)); y += p.height
sheet.save(out); print('%s: %d by %d, %d pieces of %d lines; the words: %s' % (out, sheet.width, sheet.height, len(pieces), len(rows), ' '.join(w[4] for w in W[k0:k1 + 1])))
