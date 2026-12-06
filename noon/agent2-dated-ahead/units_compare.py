"""units_compare.py -- the two readers' readings of seventy units of the count of ALL issues (validation/units-A-report.md, units-B-report.md),
set side by side and against the program's reading (validation/sample-units.tsv).  A unit is counted
  THE SAME   if both readers give a single month for the issue, with no day and no second month, and it is the program's month; and the
             day and month they give after the sign are the program's (a dash for the month is the issue's own month, as in the 1925
             volume; a year, where both readers saw one printed, must be the program's too);
  OTHERWISE  with what differs: the issue is not of one month; another issue month; another day or month of publication; another year;
             or the readers differ from each other or could not read it (counted apart: the print decides nothing there).
It prints every unit that is not THE SAME with the three readings, and the counts by year."""
import collections, datetime, re
U = '/home/agent2/postdates/'
MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
def months(s): return [MON[m.lower()[:3]] for m in re.findall(r'(?<![A-Za-z])(Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)[a-z]*', s)]
def read(nm):
    out = {}
    for l in open(U + 'validation/units-%s-report.md' % nm, encoding='utf-8'):
        m = re.match(r'^\s*(u\d\d)\s*\|\s*issue:(.*?)\|\s*published:(.*?)(?:\|(.*))?$', l.rstrip('\n'))
        if m: out[m.group(1)] = (m.group(2).strip(), m.group(3).strip(), (m.group(4) or '').strip())
    return out
def issue(s):
    """(month or None, single: True if one month with no day and no second month or season)"""
    if re.search(r'NOT AN ISSUE|CANNOT READ', s): return None, False
    ms = months(s); t = re.sub(r'(?:18|19)\d\d', '', s); t = re.sub(r'(?<=[A-Za-z])\d\d(?!\d)', '', t)          # a year in four figures, or in two right after the month, is not a day
    single = len(ms) == 1 and not re.search(r'\d', t) and not re.search(r'(?i)spring|summer|autumn|fall|winter', s)
    return (ms[0] if ms else None), single
def published(s, imonth):
    """(day, month, year or None) as the reader wrote it; DASH is the issue's own month"""
    if re.search(r'NOT SHOWN|CANNOT READ', s): return None
    y = re.search(r'((?:18|19)\d\d)', s); t = re.sub(r'(?:18|19)\d\d', ' ', s); d = re.search(r'(?<!\d)(\d{1,2})(?!\d)', t); ms = months(t)
    mo = imonth if re.search(r'DASH|—|–', s) and not ms else (ms[0] if ms else None)
    y2 = re.search(r'(?<=[A-Za-z])\.?\s?(\d\d)\s*$', t.strip()) if not y else None          # a year in two figures after the month ("26 Dec74", "26 Dec. 74")
    return (int(d.group(1)) if d else None, mo, int(y.group(1)) if y else (1900 + int(y2.group(1)) if y2 and d and y2.group(1) != d.group(1) else None))
A, B = read('A'), read('B'); S = [l.rstrip('\n').split('\t') for l in open(U + 'validation/sample-units.tsv', encoding='utf-8') if not l.startswith('#')]
print('reader A: %d lines; reader B: %d lines; units drawn: %d' % (len(A), len(B), len(S)))
kinds = collections.Counter(); by = collections.defaultdict(collections.Counter); rows = []
for code, year, vid, k, at, iss, pub, lead in S:
    iy, im = (int(x) for x in iss.split('-')); pd = datetime.date.fromisoformat(pub)
    if code not in A or code not in B: what = 'not read by both'
    else:
        (ia, sa), (ib, sb) = issue(A[code][0]), issue(B[code][0]); pa, pb = published(A[code][1], ia), published(B[code][1], ib)
        if (ia, sa) != (ib, sb) or pa is None or pb is None or pa[:2] != pb[:2] or None in pa[:2]: what = 'the readers differ or could not read it'
        elif not sa: what = 'not an issue of one month, by both readers'
        elif ia != im: what = 'another issue month, by both readers'
        elif (pa[0], pa[1]) != (pd.day, pd.month): what = 'another day or month of publication, by both readers'
        elif pa[2] is not None and pa[2] == pb[2] and pa[2] != pd.year: what = 'another year of publication, by both readers'
        else: what = 'THE SAME'
    kinds[what] += 1; by[year][what] += 1
    if what != 'THE SAME': rows.append('%s %s | %s | program: issue %s, published %s (lead %s) | A: %s / %s | B: %s / %s' % (code, year, what, iss, pub, lead, A.get(code, ('-', '-'))[0], A.get(code, ('-', '-'))[1], B.get(code, ('-', '-'))[0], B.get(code, ('-', '-'))[1]))
print('\n'.join(rows) if rows else '(no unit differs)'); print()
for y in sorted(by): print('%s: the same %d of %d' % (y, by[y]['THE SAME'], sum(by[y].values())))
print('UNITS: %d; THE SAME %d; %s' % (len(S), kinds['THE SAME'], '; '.join('%s %d' % (k, v) for k, v in sorted(kinds.items()) if k != 'THE SAME') or 'none otherwise'))
