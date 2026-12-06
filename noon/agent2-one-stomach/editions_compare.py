"""editions_compare.py -- (1) the two blind readings of the table in the FIRST edition (Plattsburgh, 1833) set side by side; (2) that table, its
ditto marks resolved, held against the table of the Edinburgh edition of 1838 (table-1838.tsv), row by row.
The readings: readers/reading-1833-A-report.md (+ -A-more-report.md), reading-1833-B-report.md (+ -B-more-report.md); reader B's strips are under
codes (readers/key-strips33-b.tsv).  Writes table-1833.tsv and editions.tsv; prints what differs."""
import re, sys
R = '/home/agent2/beaumont/readers/'
def read(paths, key=None):
    strips = {}; cur = None
    for path in paths:
        cur = None
        for l in open(path, encoding='utf-8'):
            l = l.rstrip('\n'); m = re.match(r'STRIP (\S+)', l)
            if m: cur = m.group(1); cur = key.get(cur, cur) if key else cur; strips[cur] = []; continue
            if l.startswith('AT THE END'): cur = None
            if cur is None or l.count('|') != 4: continue
            note = ' '.join(re.findall(r'\((?:cut|unsure)[^)]*\)', l)); body = re.sub(r'\s*\((?:cut|unsure)[^)]*\)', '', l)
            c = [x.strip() for x in body.split('|')]; c[0] = re.sub(r'[\s,.-]+$', '', c[0].replace('&amp;', '&')).strip()
            if c[0] == '?': continue          # a row of which only the tips of letters show
            strips[cur].append((tuple(c), 'cut' in note, note))
    return strips
PARTS = {269: (0, 1, 2, 3), 270: (1, 2, 3, 4), 271: (1, 2, 3, 4), 272: (1, 2)}
def page_rows(strips, page):
    out = []
    for k in PARTS[page]:
        rows = strips['page-%d-part-%d.png' % (page, k)]
        same = lambda o, r: (o[0][0] == r[0][0] or o[1] or r[1]) and (o[0][1] == r[0][1] or o[1] or r[1]) and (o[0][3] == r[0][3] or o[1] or r[1])
        n = max([j for j in range(1, min(len(out), len(rows)) + 1) if all(same(o, r) for o, r in zip(out[-j:], rows[:j]))] or [0])
        for i, r in zip(range(len(out) - n, len(out)), rows[:n]):
            if out[i][1] and not r[1]: out[i] = r          # the whole row replaces the cut one
        out.extend(rows[n:])
    return out
key = dict(l.strip().split('\t') for l in open(R + 'key-strips33-b.tsv', encoding='utf-8'))
A = read([R + 'reading-1833-A-report.md', R + 'reading-1833-A-more-report.md']); B = read([R + 'reading-1833-B-report.md', R + 'reading-1833-B-more-report.md'], key)
rows33 = []; diff = 0
for page in (269, 270, 271, 272):
    ra, rb = page_rows(A, page), page_rows(B, page)
    print('page %d: reader A %d rows, reader B %d rows; cut rows left: A %d, B %d' % (page, len(ra), len(rb), sum(r[1] for r in ra), sum(r[1] for r in rb)))
    assert len(ra) == len(rb), ([r[0][0] for r in ra], [r[0][0] for r in rb])
    for (ca, cuta, na), (cb, cutb, nb) in zip(ra, rb):
        cells = []
        for i, name in enumerate(('article', 'preparation 1', 'time 1', 'preparation 2', 'time 2')):
            if ca[i] != cb[i]: diff += 1; print('   A and B DIFFER on page %d (%s): %s: "%s" against "%s"' % (page, ca[0], name, ca[i], cb[i]))
            cells.append(ca[i] if ca[i] == cb[i] else '?')
        rows33.append([str(page)] + cells + [' '.join(x for x in (na, nb) if 'unsure' in x)])
print('%d rows in the first edition\'s table; cells on which the two readers differ: %d' % (len(rows33), diff))
# ---- the dittos resolved: in the two columns of preparation, "do." is the last entry above that is not empty; in the article, "Do." is the head word of the last article that has one
head = None; last = {2: None, 4: None}; res = []
for r in rows33:
    art = r[1]
    if art.startswith('Do.') or art == 'Do': art_head = head
    else: art_head = re.split(r'[, ]', art)[0]; head = art_head
    c = r[:]
    for i in (2, 4):
        if c[i].lower().rstrip('.') == 'do': c[i] = last[i] + ' [do.]'
        elif c[i] not in ('-', '?'): last[i] = c[i]
    res.append((art_head, c))
with open('/home/agent2/beaumont/table-1833.tsv', 'w', encoding='utf-8') as f:
    f.write('# The table of the first edition (Plattsburgh, 1833, pages 269 to 272) as two blind readers read it ("?" where they differ); "[do.]" after a preparation: the print has a ditto mark there, resolved by program.\n# row\tpage\thead_word\tarticle_as_printed\tpreparation_stomach\ttime_stomach\tpreparation_vials\ttime_vials\treaders_notes\n')
    for k, (h, c) in enumerate(res): f.write('\t'.join([str(k + 1), c[0], h] + c[1:]) + '\n')
# ---- against the Edinburgh table
E = [l.rstrip('\n').split('\t') for l in open('/home/agent2/beaumont/table-1838.tsv', encoding='utf-8') if not l.startswith('#')]
HEAD = {'Parsnips': 'Parsneps', 'Catfiish': 'Catfish', 'Pork-steak': 'Pork', 'Beef-steak': 'Beef', 'Oyster': 'Oysters_soup', 'Chicken': 'Chicken'}
def h38(art):
    w = re.split(r'[, ]', art)[0]
    if art.startswith('Oyster soup'): return 'Oyster_soup'
    if art.startswith('Chicken soup'): return 'Chicken_soup'
    return {'Pork-steak': 'Pork', 'Beef-steak': 'Beef'}.get(w, w)
def h33(h, art):
    if art.startswith('Oyster soup'): return 'Oyster_soup'
    if art.startswith('Chicken soup'): return 'Chicken_soup'
    return {'Parsnips': 'Parsneps', 'Catfiish': 'Catfish'}.get(h, h)
PREP = {"h'rd bld": 'hard boiled', 'soft bld': 'soft boiled', "fricas'd": 'fricasseed', "mastic'd": 'masticated', 'entire p': 'entire piece', 'entire ps': 'entire pieces', "unmas'd": 'unmasticated', 'raw,entir': 'raw, entire', 'raw, do': 'raw piece'}
def prep(x): x = x.replace(' [do.]', '').lower().rstrip('.'); return PREP.get(x, x)
used = set(); pairs = []; lone33 = []
for k, (h, c) in enumerate(res):
    hh = h33(h, c[1]); cand = [e for e in E if e[0] not in used and h38(e[2]) == hh and e[4] == c[3] and e[6] == c[5]]
    if len(cand) > 1: cand = [e for e in cand if prep(e[3]) == prep(c[2]) and (prep(e[5]) == prep(c[4]) or '-' in (e[5], c[4]))] or cand
    if len(cand) > 1:          # still several: the one whose article shares most words
        w = lambda s: set(re.findall(r'[a-z]+', s.lower())); cand.sort(key=lambda e: -len(w(e[2]) & w(c[1])))
    if cand: used.add(cand[0][0]); pairs.append((k + 1, c, cand[0]))
    else: lone33.append((k + 1, h, c))
lone38 = [e for e in E if e[0] not in used]
print('\nfirst edition against Edinburgh: %d rows of 1833 have a row of 1838 with the same head word and the same two times; %d have none; %d rows of 1838 are left over' % (len(pairs), len(lone33), len(lone38)))
for k, h, c in lone33: print('   1833 only: row %d (page %s) %s: %s | %s | %s | %s | %s' % (k, c[0], h, c[1], c[2], c[3], c[4], c[5]))
for e in lone38: print('   1838 only: row %s (page %s): %s | %s | %s | %s | %s' % (e[0], e[1], e[2], e[3], e[4], e[5], e[6]))
pd = [(k, c, e) for k, c, e in pairs if prep(c[2]) != prep(e[3]) or prep(c[4]) != prep(e[5])]
print('paired rows whose preparations differ: %d' % len(pd))
for k, c, e in pd: print('   1833 row %d "%s" [%s | %s] against 1838 row %s "%s" [%s | %s]' % (k, c[1], c[2], c[4], e[0], e[2], e[3], e[5]))
with open('/home/agent2/beaumont/editions.tsv', 'w', encoding='utf-8') as f:
    f.write('# Rows of the first edition\'s table (1833) paired by program with rows of the Edinburgh edition\'s (1838): same head word, same two times.\n# row_1833\trow_1838\tarticle_1833\tarticle_1838\ttime_stomach\ttime_vials\n')
    for k, c, e in pairs: f.write('%d\t%s\t%s\t%s\t%s\t%s\n' % (k, e[0], c[1], e[2], c[3], c[5]))
