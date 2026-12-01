"""alt3.py PICTURES.csv IMGDIR OUT.csv -- two things the referee's second look measured, measured again here (after the sheets; not sealed).
(1) Colour profiles.  Some pictures carry a colour profile that is not sRGB (Adobe RGB and others); colour.py, as sealed, reads every file's
numbers as sRGB, which makes those pictures' colours weaker than they are.  Here each such picture is brought to sRGB by its own profile
first (PIL's ImageCms) and BLUE is measured again: blueP.  (2) The yellow of the highlights: the mean b* of the lightest twentieth of each
picture's pixels (hib), measured as sealed (profiles not honoured), to see whether the lights lose their yellow where the blue appears.
(3) Each file's MD5, to find paintings that share one picture file."""
import csv, hashlib, io, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import colour
from PIL import Image, ImageCms
SRGB = ImageCms.createProfile('sRGB')
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); d = sys.argv[2]; out = []; kinds = {}
for r in rows:
    p = os.path.join(d, r['qid'] + '.img')
    if not os.path.exists(p): continue
    im = Image.open(p); icc = im.info.get('icc_profile'); name = ''; wide = False; md5 = hashlib.md5(open(p, 'rb').read()).hexdigest()
    blue = colour.measures(im)['blue']; blueP = blue
    if icc:
        try:
            prof = ImageCms.ImageCmsProfile(io.BytesIO(icc)); name = (ImageCms.getProfileDescription(prof) or '').strip()
            if 'srgb' not in name.lower() and name.lower() not in ('c2', ''):
                wide = True; im2 = ImageCms.profileToProfile(im.convert('RGB'), prof, SRGB, outputMode='RGB'); blueP = colour.measures(im2)['blue']
        except Exception as e: name = 'unreadable profile'
    im3 = im.convert('RGB'); w, h = im3.size; im3 = im3.crop((int(w * 0.1), int(h * 0.1), int(w * 0.9), int(h * 0.9))); im3.thumbnail((96, 96), Image.BOX)
    q = colour.lab(np.asarray(im3)).reshape(-1, 3); k = max(1, len(q) // 20); hi = q[np.argsort(q[:, 0])[-k:]]
    kinds[name] = kinds.get(name, 0) + 1
    out.append(dict(qid=r['qid'], kind=r['kind'], period=r['period'], profile=name, wide=int(wide), md5=md5, blue='%.4f' % blue, blueP='%.4f' % blueP, hib='%.2f' % hi[:, 2].mean()))
with open(sys.argv[3], 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
page = [r for r in out if r['period'] != 'A' and r['kind'] != 'held']
wide = [r for r in page if r['wide']]
print('of the %d pictures of the page, %d carry a profile that is not sRGB and were measured again; profiles: %s' % (len(page), len(wide), sorted(((n, k) for k, n in __import__("collections").Counter(r["profile"] for r in page).items()), reverse=True)[:6]))
print('with the profile honoured BLUE rises in %d and falls in %d of them' % (sum(float(r['blueP']) > float(r['blue']) for r in wide), sum(float(r['blueP']) < float(r['blue']) for r in wide)))
print('more than a quarter blue, as sealed -> with profiles honoured, where it differs:')
for kind in ('night', 'land', 'other'):
    for k in 'BCDEFGHIJ':
        R = [r for r in page if r['kind'] == kind and r['period'] == k]; a = sum(float(r['blue']) > 0.25 for r in R); b = sum(float(r['blueP']) > 0.25 for r in R)
        if a != b: print('   %-6s %s: %d -> %d of %d   (%s)' % (kind, k, a, b, len(R), ', '.join('%s %.3f to %.3f' % (r['qid'], float(r['blue']), float(r['blueP'])) for r in R if (float(r['blue']) > 0.25) != (float(r['blueP']) > 0.25))))
print('the highlights: median over the pictures of the mean b* of each picture\'s lightest twentieth, by period')
for kind in ('night', 'land', 'other'):
    print('   %-6s' % kind, ' '.join('%s %+.0f' % (k, np.median([float(r['hib']) for r in page if r['kind'] == kind and r['period'] == k])) for k in 'BCDEFGHIJ'))
import collections
c = collections.Counter(r['md5'] for r in page if r['kind'] == 'night'); dup = [m for m, n in c.items() if n > 1]
print('nights of the page that share a picture file with another night: %d files shared; items: %s' % (len(dup), '; '.join('/'.join(r['qid'] for r in page if r['md5'] == m and r['kind'] == 'night') + ' (' + next(r['period'] for r in page if r['md5'] == m) + ')' for m in dup)))
