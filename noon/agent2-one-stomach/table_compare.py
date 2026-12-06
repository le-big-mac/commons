"""table_compare.py READING-A READING-B KEY-B MINE.tsv OUT.tsv -- two blind readings of the table (Edinburgh edition, 1838) and my own set side by side.
Each reading is a list of strips; neighbouring strips overlap, so a row may stand twice (once whole, once cut by an edge).  Reader B's strips are
shuffled under codes; the key gives their names.  For each strip the rows are taken in order; a row marked "(cut)" is dropped where the same row
stands whole in the neighbouring strip.  The page's rows are the strips' rows joined on their overlap.  Then every cell is held against the other
reading's and against mine.  Prints what differs; writes the table (the readers' where they agree)."""
import re, sys
def read(path, key=None):
    strips = {}; cur = None
    for l in open(path, encoding='utf-8'):
        l = l.rstrip('\n')
        m = re.match(r'STRIP (\S+)', l)
        if m: cur = m.group(1); cur = key.get(cur, cur) if key else cur; strips[cur] = []; continue
        if cur is None or l.startswith('ROWS:') or l.startswith('AT THE END') or not l.strip(): 
            if l.startswith('AT THE END'): cur = None
            continue
        if l.count('|') != 4: continue
        note = ' '.join(re.findall(r'\((?:cut|unsure[^)]*)\)', l)); body = re.sub(r'\s*\((?:cut|unsure[^)]*)\)', '', l)
        c = [x.strip() for x in body.split('|')]; c[0] = c[0].rstrip(',').replace('&amp;', '&').replace('vege-tables', 'vegetables').strip()
        strips[cur].append((tuple(c), 'cut' in note, note))
    return strips
def page_rows(strips, page):
    out = []
    for k in (1, 2, 3):
        rows = strips['page-%d-part-%d.png' % (page, k)]
        same = lambda o, r: o[0][0] == r[0][0] and (o[0][1] == r[0][1] or o[1] or r[1])          # the same row: article and first preparation (a cut row may lack the latter)
        n = max([j for j in range(1, min(len(out), len(rows)) + 1) if all(same(o, r) for o, r in zip(out[-j:], rows[:j]))] or [0])          # how many rows of this strip are the last rows of the strip before
        for o_i, r in zip(range(len(out) - n, len(out)), rows[:n]):
            if out[o_i][1] and not r[1]: out[o_i] = r          # the whole one replaces the cut one
        out.extend(rows[n:])
    return out
key = dict(l.strip().split('\t') for l in open(sys.argv[3], encoding='utf-8'))
A, B = read(sys.argv[1]), read(sys.argv[2], key)
mine = [l.rstrip('\n').split('\t') for l in open(sys.argv[4], encoding='utf-8') if not l.startswith('#')]
allrows = []; diff = 0
for page in (292, 293, 294):
    ra, rb = page_rows(A, page), page_rows(B, page); rm = [m for m in mine if m[1] == str(page)]
    print('page %d: reader A %d rows, reader B %d rows, mine %d rows; cut rows left: A %d, B %d' % (page, len(ra), len(rb), len(rm), sum(r[1] for r in ra), sum(r[1] for r in rb)))
    assert len(ra) == len(rb) == len(rm), 'the readings have different numbers of rows on this page'
    for (ca, cuta, na), (cb, cutb, nb), m in zip(ra, rb, rm):
        cm = (m[2], m[3], m[4], m[5], m[6]); cells = []
        for i, name in enumerate(('article', 'preparation 1', 'time 1', 'preparation 2', 'time 2')):
            a, b, x = ca[i], cb[i], cm[i]
            if a != b: diff += 1; print('   A and B DIFFER, row %s (%s): %s: "%s" against "%s"' % (m[0], cm[0], name, a, b))
            elif x not in (a, '?') and not (i == 0 and x.rstrip(',') == a): print('   mine differs from both, row %s (%s): %s: both "%s", mine "%s"' % (m[0], cm[0], name, a, x))
            cells.append(a if a == b else '?')
        allrows.append([m[0], str(page)] + cells + [' '.join(x for x in (na, nb) if 'unsure' in x)])
print('%d rows; cells on which the two readers differ: %d' % (len(allrows), diff))
with open(sys.argv[5], 'w', encoding='utf-8') as f:
    f.write('# Beaumont\'s table as two blind readers read it on pages 292 to 294 of the Edinburgh edition of 1838 (they agree on every cell written here; "?" where they do not).\n# row\tpage\tarticle\tpreparation_stomach\ttime_stomach\tpreparation_vials\ttime_vials\treaders_notes\n')
    for r in allrows: f.write('\t'.join(r) + '\n')
