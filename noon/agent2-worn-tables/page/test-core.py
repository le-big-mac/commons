"""test-core.py DATA.json -- every copy of every group as core.js gives it, held against a second working in Python from the same data: the
caption's count, each copy's words, and each leaf's cell and colour.  Writes test-core.out ('N copies compared; M different')."""
import json, math, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(sys.argv[1], encoding='utf-8'))['groups']
js = ("const fs = require('fs'); const c = require(process.argv[1]).init(JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))); const o = {};"
      "for (const g of c.GROUPS) { o[g] = { cap: c.caption(g), rows: [] }; for (let i = 0; i < c.count(g); i++) o[g].rows.push({ w: c.words(g, i), link: c.link(g, i), cells: c.cells(c.init(JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))) && JSON.parse(fs.readFileSync(process.argv[2], 'utf8')).groups[g][i]).map(x => [x[0], x[1], c.colour(x[2])]), hit: c.hit(g, c.rowY(g, i) + 1) }); }"
      "console.log(JSON.stringify(o));")
J = json.loads(subprocess.run(['node', '-e', js, os.path.join(here, 'core.js'), os.path.abspath(sys.argv[1])], capture_output=True, text=True, check=True).stdout)
NAME = {'long': 'long tables', 'short': 'short tables', 'fresh': 'in the second set', 'after': 'stretches after a table'}
LIGHT, DARK = (243, 236, 217), (94, 67, 32)
def tenth(t):
    a = int(math.floor(abs(t) / 100 + 0.5)); return '%d.%d' % (a // 10, a % 10)
def short(t):
    if len(t) <= 38: return t
    h = t[:36]; k = max(h.rfind(' '), h.rfind('-')); h = h[:k] if k > 14 else h
    return h.rstrip(' \t\n,;:.(-') + ' …'
def js_round(v): return int(math.floor(v + 0.5))
def colour(d):
    t = max(0.0, min(1.0, d / 60)); return '#' + ''.join('%02x' % js_round(LIGHT[k] + (DARK[k] - LIGHT[k]) * t) for k in range(3))
n = bad = 0; out = []
for g, R in D.items():
    k = sum(1 for r in R if r[4] < 0); un = lambda u: (sum(1 for r in R if r[8] == u and r[4] < 0), sum(1 for r in R if r[8] == u))
    if g == 'after': cap = 'Pages after a table: %d of %d get lighter from their first page on. The tables of the same %d copies: %d.' % (k, len(R), len(R), sum(1 for r in R if r[9] < 0))
    else: cap = '%d of %d %s get lighter from head to end: California %d of %d, Toronto %d of %d, others %d of %d.' % ((k, len(R), NAME[g]) + un(1) + un(2) + un(0))
    if cap != J[g]['cap']: bad += 1; out.append('caption of %s: %r against %r' % (g, cap, J[g]['cap']))
    for i, r in enumerate(R):
        n += 1; gr, sl, v = r[5], r[4], r[7]; m = len(v) // 3
        if g == 'after': what = 'the stretch after the table gets lighter from its first page on.' if sl < 0 else 'the stretch after the table gets darker from its first page on.' if sl > 0 else 'the stretch after the table is level.'
        elif gr is None: what = ('lighter toward the end' if sl < 0 else 'darker toward the end' if sl > 0 else 'level') + ' (table found in part).'
        elif tenth(gr) == '0.0': what = 'head and end are alike, to a tenth of a unit.'
        else: what = 'the head is %s units %s than the end.' % (tenth(gr), 'darker' if gr > 0 else 'lighter')
        w = ['\u201c%s\u201d, %s: %s' % (short(r[2]), r[1], what), '%s. %d pages measured, from leaf %d of the scan. Copy %d of %d%s' % (r[3], m, r[6], i + 1, len(R), '.' if g == 'after' else ', from the darkest head.')]
        cells = []
        for q in range(m):
            p = v[3 * q]; a = (v[3 * q - 3] + p) / 2 if q else p - ((v[3] - v[0]) / 2 if m > 1 else 5); b = (p + v[3 * q + 3]) / 2 if q < m - 1 else p + ((p - v[3 * q - 3]) / 2 if m > 1 else 5)
            cells.append([max(0, a), min(999, b), colour(v[3 * q + 1])])
        got = J[g]['rows'][i]
        ok = w == got['w'] and got['link'] == 'https://archive.org/details/' + r[0] and got['hit'] == i and len(cells) == len(got['cells']) and all(abs(x[0] - y[0]) < 1e-9 and abs(x[1] - y[1]) < 1e-9 and x[2] == y[2] for x, y in zip(cells, got['cells']))
        if not ok: bad += 1; out.append('%s copy %d (%s): %r against %r' % (g, i, r[0], w, got['w']))
# apart from the core: in every strip the pages run from the head of the table at the left to its end at the right: places rise with the leaf
# numbers (a table's numbers rise with its leaves), the first place lies in the left part and the last in the right part
for g, R in D.items():
    for r in R:
        v = r[7]; pl = v[0::3]; lv = v[2::3]
        if not (all(x <= y for x, y in zip(pl, pl[1:])) and all(x < y for x, y in zip(lv, lv[1:])) and pl[0] < pl[-1]): bad += 1; out.append('%s %s: the places do not rise with the leaves' % (g, r[0]))
res = '%d copies compared; %d different' % (n, bad)
open(os.path.join(here, 'test-core.out'), 'w').write('\n'.join(out[:20] + [res]) + '\n'); print(res); [print(' ', o[:300]) for o in out[:5]]
