"""strips.py SAMPLE.json PAGES-DIR STRIPS-DIR -- for each printing of the eye check: the picture of the page from the Internet Archive (kept in
PAGES-DIR, which is not published) and a strip cut from it: from 2.2 line-heights above the phrase that the search found to 1.2 below, across
the whole page (a line-height is the height of the found phrase's first box, and at least 1.2 in 100 of the page's).  The strip gets the neutral
name that sample.py drew (s001.png, ...), at most 2000 points wide.  One request a second.  It prints how many strips were made.
MENDED on 4 December 2026, 09:40 UTC, after the first strips were cut and before any reader saw one: the table of printings keeps, for each
paragraph, the box that the Archive calls "par", which for some scans is the found phrase and for others the whole paragraph or column (seven
strips of 85 came out as most of a page).  The found phrase's own boxes are in the Archive's answer under "boxes"; with INSIDE-DIR as a fourth
argument the strip is cut by those, which is what the sheet says ("from two lines above the found phrase to one line below").  The draw of the
sample does not use the boxes and is as it was.
A SECOND MEND, 09:45 UTC, also before any reader saw a strip, and a departure from the sheet's words "across the page": on a newspaper's page a
strip across the whole page left the print a few points high.  The strip is now cut sideways too, to 25 line-heights either side of the found
phrase's boxes, and a strip whose lines are under 40 points high is enlarged (up to four times) so that they are about 40.  I looked at two
strips of the first cut (s003, s016) to see this; nothing else of the sample."""
import sys, os, json, time, subprocess
from PIL import Image
S = json.load(open(sys.argv[1], encoding='utf-8')); pages, strips = sys.argv[2], sys.argv[3]; made = failed = 0; inside = sys.argv[4] if len(sys.argv) > 4 else None
def phrase(st):
    """the found phrase's own boxes on the strip's page: top of the first, bottom of the last, height of the first"""
    j = json.load(open(os.path.join(inside, st['id'] + '.json'), encoding='utf-8'))
    for m in j.get('matches', []):
        par = (m.get('par') or [{}])[0]
        if par.get('page') == st['page'] and [par.get(k) for k in ('l', 't', 'r', 'b')] == st['box'][:4]:
            bx = [b for b in par.get('boxes', []) if b.get('page') in (st['page'], None) and all(k in b for k in ('l', 't', 'r', 'b'))]   # (a box without all four sides is passed over)
            if bx: return min(b['t'] for b in bx), max(b['b'] for b in bx), bx[0]['b'] - bx[0]['t'], min(b['l'] for b in bx), max(b['r'] for b in bx)
    return st['box'][1], st['box'][3], st['box'][3] - st['box'][1], st['box'][0], st['box'][2]
for it in S:
    st = it['strip']; l, t, r, b, pw, ph = st['box']; p = os.path.join(pages, '%s-leaf%s.jpg' % (st['id'], st['page'])); out = os.path.join(strips, it['name'] + '.png')
    if os.path.exists(out): made += 1; continue
    if not os.path.exists(p):
        subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '120', '-o', p + '.part', 'https://archive.org/download/%s/page/leaf%s_w1200.jpg' % (st['id'], st['page'])]); time.sleep(1.0)
        try: Image.open(p + '.part').verify(); os.rename(p + '.part', p)
        except Exception: failed += 1; continue
    im = Image.open(p).convert('RGB'); s = im.width / pw
    if inside: t, b, h0, l, r = phrase(st)
    else: h0 = b - t
    h = max(h0, 0.012 * ph)
    c = im.crop(((max(0, int((l - 25 * h0) * s)) if inside else 0), max(0, int((t - 2.2 * h) * s)), (min(im.width, int((r + 25 * h0) * s)) if inside else im.width), min(im.height, int((b + 1.2 * h) * s))))
    k = min(4.0, 40 / max(1.0, h0 * s)) if inside and h0 * s < 40 else 1.0
    if k > 1.0: c = c.resize((round(c.width * k), round(c.height * k)), Image.LANCZOS)
    if c.width > 2000: c = c.resize((2000, max(1, round(c.height * 2000 / c.width))), Image.LANCZOS)
    c.save(out); made += 1
print('STRIPS: %d made, %d pictures did not come' % (made, failed))
