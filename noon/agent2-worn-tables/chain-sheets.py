"""chain-sheets.py TONES TABLES ITEMSROOT SETFILE CANDS PLAN OUTDIR KEY -- for every copy that counts (mend.py): one sheet of six pages side by side:
a: the fetched leaf nearest before the table; b, c: the first two counted leaves of the chain; d, e: its last two counted leaves; f: the first
fetched leaf after it.  For an eye to say whether b to e are pages of one table, and what a and f are.  Half the sheets go to OUTDIR/a, half to OUTDIR/b."""
import csv, os, re, sys
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/agent2/wear')
import mend as M, findtable as F
tones, tables, root, setf, cands, plan, outdir, key = sys.argv[1:9]
anch = sys.argv[9] if len(sys.argv) > 9 else None; only = set(open(sys.argv[10]).read().split()) if len(sys.argv) > 10 else None
C = [c for c in M.copies(tones, tables, root, setf, cands=cands, anchors=anch) if only is None or c['identifier'] in only]; T = {r['identifier']: r for r in csv.DictReader(open(tables)) if r['found'] == 'table'}
P = {}
for r in csv.DictReader(open(plan)): P.setdefault(r['identifier'], []).append(r)
w = 250; n = 0
with open(key, 'w') as kf:
    kf.write('sheet,half,identifier,a,b,c,d,e,f\n')
    for k, c in enumerate(sorted(C, key=lambda c: c['identifier']), 1):
        it = c['identifier']; ex = lambda leaf: os.path.exists(os.path.join(root, it, 'pages', 'leaf%04d.jpg' % leaf)); tb = c['leaves']
        every = sorted(int(r['leaf']) for r in P[it] if ex(int(r['leaf']))); bf = [l for l in every if l < tb[0]][::-1]; af = [l for l in every if l > tb[-1]]
        leaves = [bf[0] if bf else None, tb[0], tb[1], tb[-2], tb[-1], af[0] if af else None]
        ims = []
        for leaf in leaves:
            if leaf is None: ims.append(Image.new('RGB', (w, 380), (90, 90, 90))); continue
            im = Image.open(os.path.join(root, it, 'pages', 'leaf%04d.jpg' % leaf)).convert('RGB'); ims.append(im.resize((w, round(im.height * w / im.width)), Image.BOX))
        H = max(i.height for i in ims) + 16; S = Image.new('RGB', (6 * (w + 6), H), (128, 128, 128)); d = ImageDraw.Draw(S)
        for j, im in enumerate(ims): S.paste(im, (j * (w + 6), 16)); d.text((j * (w + 6) + 4, 2), 'abcdef'[j] + ('  (none)' if leaves[j] is None else ''), fill=(255, 255, 255))
        half = 'a' if k % 2 else 'b'; os.makedirs(os.path.join(outdir, half), exist_ok=True); S.save(os.path.join(outdir, half, 'sheet-%02d.png' % k)); n += 1
        kf.write('%d,%s,%s,%s\n' % (k, half, it, ','.join('' if l is None else str(l) for l in leaves)))
print(n, 'sheets')
