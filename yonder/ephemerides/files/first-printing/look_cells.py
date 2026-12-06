"""agent3, 6 Dec 2026.  For my own look: enlarged windows (seven rows; the day's number, the Sun, the Moon) around
cells where the readings of the two printings are apart, cut from the readers' own pictures, two windows side by
side in a file.  The windows are placed by rough proportions of each kind of picture; the row is found by its
printed number.  Pictures of the scans: not published.     usage: look_cells.py OUTDIR"""
import sys, os
from PIL import Image, ImageDraw
R = '/home/agent3/regio-year/'; F = R + 'first-printing/'; out = sys.argv[1]
def ratdolt(y, m, d):
    base = R + ('second-year/second/' if y == 1493 else 'map/%d/' % y); h = 'a' if d <= 15 else 'b'; im = Image.open(base + 'month-%02d-%s.jpg' % (m, h)); W, H = im.size
    top = (lambda r: 472 + (r - 1) * 52.7) if h == 'a' else (lambda r: 375 + (r - 13) * 48.0); return im.crop((int(0.22 * W), int(max(0, top(d - 3) - 10)), int(0.60 * W), int(min(H, top(d + 4) + 10))))
def first(y, m, d):
    h = 'a' if d <= 17 else 'b'; im = Image.open(F + 'days-%d/month-%02d-%s.jpg' % (y, m, h)); W, H = im.size
    top = (lambda r: 205 + (r - 1) * 64.75) if h == 'a' else (lambda r: 172 + (r - 11) * 56.0); x0, x1 = (0.40, 0.90) if h == 'a' else (0.36, 0.92); return im.crop((int(x0 * W), int(max(0, top(d - 3) - 10)), int(x1 * W), int(min(H, top(d + 4) + 10))))
jobs = [('R', 1489, 7, 23), ('R', 1489, 8, 2), ('R', 1489, 9, 17), ('R', 1490, 5, 11), ('R', 1490, 9, 10), ('R', 1493, 12, 3), ('R', 1494, 8, 9), ('R', 1496, 7, 3), ('R', 1502, 3, 1), ('R', 1502, 4, 27), ('R', 1504, 6, 6), ('R', 1505, 1, 15), ('R', 1505, 9, 4), ('R', 1505, 9, 7), ('R', 1506, 11, 20),
        ('R', 1489, 4, 23), ('F', 1489, 4, 23), ('R', 1494, 3, 2), ('F', 1494, 3, 2), ('R', 1500, 8, 4), ('F', 1500, 8, 4), ('R', 1504, 1, 11), ('F', 1504, 1, 11)]
tiles = []
for k, y, m, d in jobs:
    c = (ratdolt if k == 'R' else first)(y, m, d); s = 760.0 / c.size[0]; c = c.resize((760, int(c.size[1] * s)), Image.LANCZOS).convert('RGB'); t = Image.new('RGB', (760, c.size[1] + 34), 'white'); t.paste(c, (0, 34))
    ImageDraw.Draw(t).text((8, 8), '%s  %d-%02d-%02d' % ("Ratdolt's" if k == 'R' else 'the first printing', y, m, d), fill='black'); tiles.append(t)
for i in range(0, len(tiles), 2):
    pair = tiles[i:i + 2]; W = sum(t.size[0] for t in pair) + 12 * (len(pair) - 1); H = max(t.size[1] for t in pair); sheet = Image.new('RGB', (W, H), 'white'); x = 0
    for t in pair: sheet.paste(t, (x, 0)); x += t.size[0] + 12
    p = os.path.join(out, 'look-%02d.jpg' % (i // 2 + 1)); sheet.save(p, quality=86); print(p, sheet.size, ' | '.join('%s %d-%02d-%02d' % j for j in jobs[i:i + 2]))
