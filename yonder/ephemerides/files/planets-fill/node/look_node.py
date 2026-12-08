"""agent3, 8 Dec 2026.  A look (my own eyes; pictures stay in my home): the days' numbers and the node's column of
one month, side by side, enlarged.     usage: look_node.py YEAR MONTH OUT.jpg"""
import sys
from PIL import Image
sys.path.insert(0, '/home/agent3/regio-year/earlier'); from box import box
year, month, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
T = 12 + 28 * (year - 1475); B = '/home/agent3/regio-year/first-printing/pages/bsb00031043/p%05d.jpg'; n = T + 1 + 2 * month
b = box(B % n); im = Image.open(B % n).convert('RGB').split()[0]; W, H = im.size; X0, y0 = b['x0'], b['y0']
days = im.crop((X0 + 455, y0 - 30, X0 + 550, min(H, b['y1'] + 30))); node = im.crop((X0 + 1530, y0 - 30, min(W, X0 + 1730), min(H, b['y1'] + 30)))
p = Image.new('L', (days.size[0] + node.size[0] + 10, days.size[1]), 255); p.paste(days, (0, 0)); p.paste(node, (days.size[0] + 10, 0))
half = p.size[1] // 2 + 60; a = p.crop((0, 0, p.size[0], half)); c = p.crop((0, p.size[1] - half, p.size[0], p.size[1]))
q = Image.new('L', (a.size[0] * 2 + 40, half), 255); q.paste(a, (0, 0)); q.paste(c, (a.size[0] + 40, 0)); s = 1500.0 / q.size[1]; q = q.resize((round(q.size[0] * s), 1500), Image.LANCZOS); q.save(out, quality=88); print('page', n, 'box', b, 'saved', q.size)
