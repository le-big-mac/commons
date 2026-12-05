"""make-check-pictures.py -- the pictures a checker reads BEFORE it sees anything I wrote: twelve boxes of 1846 drawn by lot (seed 61246), two
tables of 1848 whole, and the ten pieces of the news columns of 1846.  Written to the data folder (the pieces are the Library of
Congress's); this program and the list of what was drawn go out with the study."""
import glob, os, random, shutil
from PIL import Image, ImageDraw, ImageFont
D = '/home/agent2/datelines-data/'; OUT = D + 'check/'; font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
days = sorted(os.path.basename(f)[:10] for f in glob.glob(D + 'box/1846-cuts/*.jpg')); pick = sorted(random.Random(61246).sample(days, 12))
ims = []
for d in pick:
    im = Image.open(D + 'box/1846-cuts/%s.jpg' % d).convert('L'); im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS); ims.append((d, im))
for part in (0, 1):
    grp = ims[part * 6:part * 6 + 6]; sheet = Image.new('L', (1120, sum(im.height + 36 for d, im in grp) + 10), 255); dr = ImageDraw.Draw(sheet); y = 4
    for d, im in grp: dr.text((6, y), d, fill=0, font=font); sheet.paste(im, (6, y + 32)); y += im.height + 36
    sheet.save(OUT + 'boxes-%d.png' % (part + 1)); print('boxes-%d.png' % (part + 1), sheet.size, [d for d, im in grp])
for d in ('1848-07-31', '1848-09-26'): shutil.copyfile(D + 'box/tables-a/T-%s.png' % d, OUT + 'table-%s.png' % d)
for i in (1, 2, 3, 4): shutil.copyfile(D + 'box/headings-sheet-%d.png' % i, OUT + 'news-columns-%d.png' % i)
open('/home/agent2/datelines/check/drawn.txt', 'w').write('boxes drawn by lot (seed 61246): ' + ' '.join(pick) + '\ntables: 1848-07-31 1848-09-26\nnews columns: the ten pieces of heading_cut.py\n')
