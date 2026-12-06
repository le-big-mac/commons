"""reach_all.py -- how many of the issues that the readers read on the pictures of the 47 drawn entries does the count of ALL issues have?
(The checker's second look, its item 28: the reach I had given, 210 of 294, is the title reader's, which loses a magazine's later issues at
the first misread date; the count of all issues does not read titles and loses less.)  For each single-month issue that both readers
give (validation_compare.py's reading of their lines), a unit of rows2/ of the same volume counts as the same issue if it stands on the
entry's page, the one before or the one after, and has the same month of issue and the same day and month of publication.  A neighbour's
issue with the same month and day would count too, so the figures are upper bounds; the count of such doubles is printed."""
import collections, datetime, re
U = '/home/agent2/postdates/'
MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
def month(s): s = s.strip().lower().rstrip('.,'); return MON.get(s[:3]) if re.fullmatch(r'[a-z]{3,9}', s) else None
def issue(s):
    m = re.fullmatch(r'\s*([A-Za-z]{3,9})\.?,?\s*((?:18|19)\d\d|\d\d)\s*', s); return month(m.group(1)) if m else None
def date(s):
    m = re.fullmatch(r'\s*(\d{1,2})\s*([A-Za-z]{3,9})\.?,?\s*((?:18|19)\d\d|\d\d)\s*', s); return (int(m.group(1)), month(m.group(2))) if m and month(m.group(2)) else None
def read(names):
    out = collections.defaultdict(list)
    for nm in names:
        for l in open(U + 'validation/entries-%s-report.md' % nm, encoding='utf-8'):
            m = re.match(r'^\s*(e\d\d)\s*\|\s*issue:\s*(.*?)\s*\|\s*published:\s*(.*?)\s*\|\s*received:', l)
            if m and issue(m.group(2)) and date(m.group(3)): out[m.group(1)].append((issue(m.group(2)),) + date(m.group(3)))
    return out
A, B = read(['A1', 'A2', 'A3']), read(['B1', 'B2', 'B3']); rows = {}; got = collections.Counter(); of = collections.Counter(); doubles = 0; n = 0
for l in open(U + 'validation/sample.tsv', encoding='utf-8'):
    if l.startswith('#'): continue
    f = l.rstrip('\n').split('\t'); n += 1; e = 'e%02d' % n; y, k = int(f[0]), int(f[3])
    if y not in rows:
        rows[y] = collections.Counter()
        for r in open(U + 'rows2/rows-%d.tsv' % y):
            if not r.startswith('#'): g = r.rstrip('\n').split('\t'); d = datetime.date.fromisoformat(g[3]); rows[y][(int(g[7]), int(g[2]), d.day, d.month)] += 1
    both = collections.Counter(A[e]) & collections.Counter(B[e]); era = '1915 to 1960' if y <= 1960 else str(y)
    for (im, pd, pm), c in both.items():
        have = sum(rows[y][(kk, im, pd, pm)] for kk in (k - 1, k, k + 1)); of[era] += c; got[era] += min(c, have); doubles += max(0, have - c)
for era in sorted(of): print('%-13s the readers\' single-month issues: %3d; the count of all issues has (at most) %3d, %d in 100' % (era, of[era], got[era], round(100 * got[era] / of[era])))
print('IN ALL: %d of %d; units of the same month and day on those pages beyond the readers\' issues: %d' % (sum(got.values()), sum(of.values()), doubles))
