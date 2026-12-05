"""agent3, 5 Dec 2026.  From a month's table of new and full Moons in Regiomontanus's Calendar of 1474 (the leaf that
faces the month's calendar) cuts the days' numbers and the middle block, headed 1494, with its two columns CON and
OPPO (in each: the year's number in the cycle of nineteen, hours, minutes); days 1 to 16 on the left and 15 to 31
on the right, side by side, the block's head over each.  The table sits a little differently on each leaf: the
shift against January's leaf (leaf 3, where the places were measured by eye) is found by sliding the leaf's
profile of darkness, across and down, over January's until they fit best; a further shift across, as a part of the width, can be given by hand where the
fit leaves a sliver of the neighbouring column in the cut.     usage: calcol.py LEAF OUT.jpg [FURTHER_SHIFT]"""
import sys
import numpy as np
from PIL import Image
def load(leaf): return Image.open('/home/agent3/columbus/books/calendar00regi/leaf%04d.jpg' % leaf).convert('L')
def profiles(im):
    a = np.asarray(im.resize((728, 1006), Image.LANCZOS)).astype(float); d = (a < 120).astype(float); return d[100:800, :].mean(axis=0), d[:, 150:700].mean(axis=1)
def shift(p, q, most):      # by how many steps q must be slid to fit p best
    best = None
    for s in range(-most, most + 1):
        if s >= 0: x, y = p[s:], q[:len(q) - s]
        else: x, y = p[:len(p) + s], q[-s:]
        c = float(np.corrcoef(x, y)[0, 1])
        if best is None or c > best[0]: best = (c, s)
    return best
leaf = int(sys.argv[1]); im = load(leaf); W, H = im.size; ref = load(3); assert ref.size == (W, H)
c0, r0 = profiles(ref); c1, r1 = profiles(im); (cx, sx) = shift(c1, c0, 110); (cy, sy) = shift(r1, r0, 60); dx = sx * W / 728.0; dy = sy * H / 1006.0
extra = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0; dx += extra * W
top = 0.134 * H + dy; row = (0.756 - 0.134) * H / 31.0
def part(d0, d1):
    y0 = int(top + row * (d0 - 1) - 0.6 * row); y1 = min(H, int(top + row * d1 + 0.6 * row))
    days = im.crop((int(0.295 * W + dx), y0, int(0.345 * W + dx), y1)); block = im.crop((int(0.525 * W + dx), y0, int(0.74 * W + dx), y1)); head = im.crop((int(0.525 * W + dx), int(0.085 * H + dy), int(0.74 * W + dx), int(0.128 * H + dy)))
    w = days.size[0] + block.size[0]; m = Image.new('L', (w, head.size[1] + days.size[1]), 255); m.paste(head, (days.size[0], 0)); m.paste(days, (0, head.size[1])); m.paste(block, (days.size[0], head.size[1])); return m
a, b = part(1, 16), part(15, 31); s = 560.0 / a.size[0]; a = a.resize((560, round(a.size[1] * s)), Image.LANCZOS); b = b.resize((560, round(b.size[1] * s)), Image.LANCZOS)
m = Image.new('L', (1160, max(a.size[1], b.size[1])), 255); m.paste(a, (0, 0)); m.paste(b, (600, 0)); m.save(sys.argv[2], quality=88)
print('%s %s  slid by %+.3f of the width (fit %.2f) and %+.3f of the height (fit %.2f)' % (sys.argv[2], m.size, dx / W, cx, dy / H, cy))
