# A look made after the sealed scoring: my counts set beside the standard attributions of pages to compositors (the Norton facsimile's, 2nd edition, as tabulated on Pervez Rizvi's site "Shakespeare's Text").
# usage: python3 -I against_table.py [OUT dir] [the table as tab-separated text, default ~/folio/ref/attributions.tsv]
import sys, os, re, collections, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import folio as F
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/folio/out'); REF = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser('~/folio/ref/attributions.tsv')
pages, counts, n_lines = F.load(OUT); nb = F.neighbours(pages); Q = F.quires(); start = {n: (s, k, r) for n, s, k, r in Q}
NAME = {'chi-gg': 'gg (histories)', 'x': 'x (histories)', 'chi': 'Troilus, first leaves', 'pilcrow': '¶', 'pilcrow-pilcrow': '¶¶', 'pilcrow-pilcrow-pilcrow': '¶¶¶', 'gg': 'gg (tragedies)'}
R = [l.rstrip('\n').split('\t') for l in open(REF, encoding='utf-8')][1:]
man = collections.defaultdict(lambda: {1: set(), 2: set()}); case = collections.defaultdict(set); odd = []
for play, quire, page, hin, nor, comp, t0, t1, tc in R:
    if nor != 'Y': continue
    m = re.match(r'^(.*?)-?(\d)([rv])(?:-([ab]))?$', page)
    if not m: odd.append(page); continue
    name = NAME.get(quire, quire)
    if name not in start: odd.append(page); continue
    img = start[name][0] + 2 * (int(m.group(2)) - 1) + (1 if m.group(3) == 'v' else 0)
    for col in ((1, 2) if not m.group(4) else ((1,) if m.group(4) == 'a' else (2,))): man[img][col].add(comp.rstrip('?'))
    case[img].add(tc)
print(f'rows of the table that are the Norton facsimile\'s: {sum(1 for r in R if r[4] == "Y")}; pages they cover: {len(man)}; rows I could not place: {len(odd)} {odd[:5]}')
one = lambda img, col: next(iter(man[img][col])) if img in man and len(man[img][col]) == 1 else None      # the one man the table gives a column (None where it gives two, or none)
# 1. the same count as the sealed one, with the pairs of columns sorted by what the table says
print('\n1. two tokens of one word in neighbouring columns, how often they differ, by what the table says of the two columns (regular gatherings)')
for kind, nm in (('S', 'the two columns of one page'), ('B', 'across a page break inside half a gathering'), ('M', 'across the middle of a gathering'), ('Q', 'across the end of a gathering')):
    rows = [r for r in nb if r[0] == kind and r[1]]; same = [r for r in rows if one(*r[2]) and one(*r[2]) == one(*r[3])]; diff = [r for r in rows if one(*r[2]) and one(*r[3]) and one(*r[2]) != one(*r[3])]
    ts, td = F.tally(same, counts)[kind], F.tally(diff, counts)[kind]
    print(f'   {nm:46s} pairs {len(rows):4d}; the same man {len(same):4d}: {F.D(ts):.3f} ({ts[0]} of {ts[1]}); different men {len(diff):3d}: {F.D(td):.3f} ({td[0]} of {td[1]})')
# 2. where the men change, by the table
reg = [(n, s) for n, s, k, r in Q if r]; pg = lambda img: (one(img, 1) if one(img, 1) == one(img, 2) else None)
mid = [(pg(s + 5), pg(s + 6)) for n, s in reg]; end = [(pg(s + 11), pg(s + 12)) for n, s in reg if (s + 12) in man]
oth = [(pg(s + k), pg(s + k + 1)) for n, s in reg for k in (0, 1, 2, 3, 4, 6, 7, 8, 9, 10)]
f = lambda prs: (sum(1 for a, b in prs if a and b and a != b), sum(1 for a, b in prs if a and b))
print(f'\n2. by the table, a different man sets the next page: at the middle of a gathering in {f(mid)[0]} of {f(mid)[1]}; at the end of a gathering in {f(end)[0]} of {f(end)[1]}; at other page breaks in {f(oth)[0]} of {f(oth)[1]} (pages the table gives to one man)')
half = lambda s, a, b: collections.Counter(pg(s + k) for k in range(a, b) if pg(s + k)).most_common(1)
regstart = set(s for n, s in reg)
hm = [(half(s, 0, 6), half(s, 6, 12), half(s + 12, 0, 6) if (s + 12) in regstart else []) for n, s in reg]          # the next first half only where a regular gathering follows
print(f'   the man with most pages in each half: the two halves of a gathering have different men in {sum(1 for a, b, c in hm if a and b and a[0][0] != b[0][0])} of {sum(1 for a, b, c in hm if a and b)}; a second half and the next first half in {sum(1 for a, b, c in hm if b and c and b[0][0] != c[0][0])} of {sum(1 for a, b, c in hm if b and c)}')
shift = [(pg(s + 4), pg(s + 5), pg(s + 6), pg(s + 7)) for n, s in reg]
print(f'   gatherings where pages 6 and 7 have one man: {sum(1 for a, b, c, d in shift if b and c and b == c)} of {sum(1 for a, b, c, d in shift if b and c)}; of those, the men change between pages 5 and 6 in {sum(1 for a, b, c, d in shift if a and b and c and b == c and a != b)} and between pages 7 and 8 in {sum(1 for a, b, c, d in shift if b and c and d and b == c and c != d)}')
# 3. my index page by page against the table's A and B
def index(img):
    a = n = 0
    for col in (1, 2):
        for i, (x, y) in counts.get((img, col), {}).items(): a += (y if i < 2 else x); n += x + y
    return (a / n if n else float('nan')), n
print('\n3. the share of "doe, goe, here" on pages the table gives wholly to one man (pages with 8 tokens or more of the three words)')
for who in ('A', 'B', 'C', 'D', 'E', 'F', 'H1', 'H2', 'I'):
    v = [index(img)[0] for img in man if pg(img) == who and index(img)[1] >= 8]
    if v: v.sort(); print(f'   {who:2s}: {len(v):3d} pages; middle value {v[len(v) // 2]:.2f}; above one half on {sum(1 for x in v if x > 0.5)}; quarter marks {v[len(v) // 4]:.2f} and {v[(3 * len(v)) // 4]:.2f}')
ab = [(pg(img), index(img)[0]) for img in man if pg(img) in ('A', 'B') and index(img)[1] >= 8]
print(f'   pages of A or B: {len(ab)}; A above one half on {sum(1 for w, x in ab if w == "A" and x > 0.5)} of {sum(1 for w, x in ab if w == "A")}; B below one half on {sum(1 for w, x in ab if w == "B" and x < 0.5)} of {sum(1 for w, x in ab if w == "B")}; exactly at one half {sum(1 for w, x in ab if x == 0.5)}')
# 4. by typecase
print('\n4. the same by the case of type the table names (x, y, z), pages with 8 tokens or more')
for tc in ('x', 'y', 'z'):
    v = sorted(index(img)[0] for img in case if case[img] == {tc} and index(img)[1] >= 8)
    if v: print(f'   case {tc}: {len(v)} pages; middle value {v[len(v) // 2]:.2f}; above one half on {sum(1 for x in v if x > 0.5)}')

# 5. added after the two readers' reports: which men change where, the histories apart, and the tragedies' pages by man
print('\n5. where the table has different men in two neighbouring columns: is the pair A and B, or another pair? (regular gatherings)')
for kind, nm in (('M', 'across the middle of a gathering'), ('Q', 'across the end of a gathering'), ('B', 'across a page break inside half a gathering')):
    rows = [r for r in nb if r[0] == kind and r[1] and one(*r[2]) and one(*r[3]) and one(*r[2]) != one(*r[3])]; ab_ = [r for r in rows if {one(*r[2]), one(*r[3])} == {'A', 'B'}]; ot = [r for r in rows if {one(*r[2]), one(*r[3])} != {'A', 'B'}]
    ta, to = F.tally(ab_, counts)[kind], F.tally(ot, counts)[kind]
    print(f'   {nm:44s} different men {len(rows):3d}: A and B in {len(ab_):3d}, tokens differ {F.D(ta):.3f} ({ta[0]} of {ta[1]}); another pair in {len(ot):3d}, {F.D(to):.3f} ({to[0]} of {to[1]})')
sec_of = {p['img']: p['section'] for p in pages.values()}
print('\n   the histories apart (the 20 regular gatherings a to v):')
hq = [(n, s) for n, s in reg if sec_of.get(s + 5) == 'histories']; hmh = [(n, half(s, 0, 6), half(s, 6, 12), half(s + 12, 0, 6) if (s + 12) in set(x for _, x in hq) else []) for n, s in hq]
tab_div = [n for n, a, b, c in hmh if a and b and a[0][0] != b[0][0]]
def hidx(s, a, b):
    x = y = 0
    for k in range(a, b):
        for col in (1, 2):
            for i, (u, v) in counts.get((s + k, col), {}).items(): x += (v if i < 2 else u); y += u + v
    return x / y if y else float('nan')
my_div = [n for n, s in hq if abs(hidx(s, 0, 6) - hidx(s, 6, 12)) >= 0.5]
print(f'   by the table the two halves have different men (the man with most pages in each) in {len(tab_div)} of {sum(1 for n, a, b, c in hmh if a and b)}: {" ".join(tab_div)}')
print(f'   by the table a second half and the next first half have the same man in {sum(1 for n, a, b, c in hmh if b and c and b[0][0] == c[0][0])} of {sum(1 for n, a, b, c in hmh if b and c)}')
print(f'   by my index the halves differ by 0.5 or more in {len(my_div)}: {" ".join(my_div)}; of those, among the table\'s: {sum(1 for n in my_div if n in tab_div)}')
print('\n   pages by man in the regular gatherings of each section (pages the table gives wholly to one man):')
for sec in ('comedies', 'histories', 'tragedies'):
    c = collections.Counter(pg(s + k) for n, s in reg for k in range(12) if sec_of.get(s + k) == sec and pg(s + k)); tot = sum(1 for n, s in reg for k in range(12) if sec_of.get(s + k) == sec)
    print(f'   {sec}: {tot} pages; ' + ', '.join(f'{w} {v}' for w, v in c.most_common()))
