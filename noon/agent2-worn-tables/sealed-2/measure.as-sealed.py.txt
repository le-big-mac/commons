"""measure.py PLAN.csv ROOT OUT.csv -- the paper's tone (tone.py) of every planned leaf that is on disk, each picture first brought to 350 pixels
wide (averaging), so that every copy is measured at one fineness.  OUT: identifier, leaf, role, argument, L, a, b, the nine parts, the fetched width."""
import csv, os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tone as T
plan, root, out = sys.argv[1:4]; n = 0
with open(out, 'w', newline='') as fo:
    w = csv.writer(fo); w.writerow(['identifier', 'leaf', 'role', 'argument', 'L', 'a', 'b'] + ['g%d' % i for i in range(1, 10)] + ['width'])
    for r in csv.DictReader(open(plan)):
        p = os.path.join(root, r['identifier'], 'pages', 'leaf%04d.jpg' % int(r['leaf']))
        if not os.path.exists(p): continue
        try:
            im = Image.open(p).convert('RGB'); w0 = im.width
            if w0 > 350: im = im.resize((350, round(im.height * 350 / w0)), Image.BOX)
            t = T.tone(im)
        except Exception as e: print('unreadable', p, e); continue
        w.writerow([r['identifier'], r['leaf'], r['role'], r['argument'], '%.3f' % t['L'], '%.3f' % t['a'], '%.3f' % t['b']] + ['%.3f' % v for v in t['g']] + [w0]); n += 1
print(n, 'leaves measured')
