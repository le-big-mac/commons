"""validation_compare.py [war] -- the readers' readings of the cut entries set side by side and against the program's units for the same heading.
Without an argument: the 47 entries drawn by lot (validation/sample.tsv; readers A1, A2, A3 in order and B1, B2, B3 shuffled).  With "war": the
twenty entries on which the turns of 1941 to 1944 rest (validation/sample-war.tsv; readers WA and WB), cut after the checker's report.
An issue counts here if a reader gives it ONE month and no day, and a whole date of publication.  An issue is known by its month and year
of issue TOGETHER WITH its date of publication (until the checker's report this program knew an issue by its month alone, and where the
catalog itself prints "Mar60" twice, once for May, two issues fell together: one of the program's units vanished from the count and one was
called unread).  For each entry: issues both readers give alike; issues only one gives; then, of the PROGRAM's units, how many are an issue
both readers give, how many are one with the year one off on issue and date alike (the lead is the same), how many have the readers' issue
under another date, how many the readers do not give; the issues both readers give that the program has not; and the entry's median lead
by the readers and by the program."""
import collections, datetime, os, re, statistics as st, sys
U = '/home/agent2/postdates/'; WAR = len(sys.argv) > 1 and sys.argv[1] == 'war'
MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
def month(s):
    s = s.strip().lower().rstrip('.,'); return MON.get(s[:3]) if re.fullmatch(r'[a-z]{3,9}', s) else None
def year(s): return int(s) if len(s) == 4 else 1900 + int(s)
def issue(s):
    m = re.fullmatch(r'\s*([A-Za-z]{3,9})\.?,?\s*((?:18|19)\d\d|\d\d)\s*', s)          # the year in four figures or, as the later volumes print it, in two
    return (year(m.group(2)), month(m.group(1))) if m and month(m.group(1)) is not None else None
def date(s):
    m = re.fullmatch(r'\s*(\d{1,2})\s*([A-Za-z]{3,9})\.?,?\s*((?:18|19)\d\d|\d\d)\s*', s)
    if not m or month(m.group(2)) is None: return None
    try: return datetime.date(year(m.group(3)), month(m.group(2)), int(m.group(1)))
    except ValueError: return None
def read(names):
    out = collections.defaultdict(list); lines = 0; seen = set()
    for nm in names:
        for l in open(U + 'validation/entries-%s-report.md' % nm, encoding='utf-8'):
            m = re.match(r'^\s*([ew]\d\d)\s*\|\s*issue:\s*(.*?)\s*\|\s*published:\s*(.*?)\s*\|\s*received:\s*(.*?)\s*(?:\|(.*))?$', l.rstrip('\n'))
            if m:
                lines += 1; seen.add(m.group(1)); i = issue(m.group(2)); d = date(m.group(3))
                if i and d: out[m.group(1)].append((i, d))
            else:
                m = re.match(r'^\s*([ew]\d\d)\s*\|\s*ISSUES:', l)
                if m: seen.add(m.group(1))
    return out, seen, lines
A, sa, la = read(['WA'] if WAR else [n for n in ('A1', 'A2', 'A3') if os.path.exists(U + 'validation/entries-%s-report.md' % n)]); B, sb, lb = read(['WB'] if WAR else [n for n in ('B1', 'B2', 'B3') if os.path.exists(U + 'validation/entries-%s-report.md' % n)])
S = collections.OrderedDict(); n = 0
for l in open(U + ('validation/sample-war.tsv' if WAR else 'validation/sample.tsv'), encoding='utf-8'):
    if l.startswith('#'): continue
    f = l.rstrip('\n').split('\t'); n += 1
    code, yr, name, units = (f[0], f[1], f[3], f[5]) if WAR else ('e%02d' % n, f[0], f[2], f[4])
    S[code] = (yr, name, [((int(u[:4]), int(u[5:7])), datetime.date.fromisoformat(u[8:])) for u in units.split()])
lead = lambda i, d: (datetime.date(i[0], i[1], 1) - d).days
T = collections.Counter(); close = 0; cmp_n = 0; era = collections.Counter()
print('reader A: %d lines of issues in %d entries; reader B: %d in %d' % (la, len(sa), lb, len(sb)))
print('entry year magazine                      | A&B alike  only A  only B | program: same  year off  other date  not given | both give, program not | median lead: readers  program')
for e, (yr, name, prog) in S.items():
    if e not in sa or e not in sb: print('%s  %s %-28s | not read by both' % (e, yr, name[:28])); continue
    ca, cb = collections.Counter(A[e]), collections.Counter(B[e]); both = ca & cb; onlyA = sum((ca - cb).values()); onlyB = sum((cb - ca).values()); left = both.copy(); ps = py = po = pn = 0
    for u in prog:          # first the units that are an issue both readers give; then, of the rest, those with the year one off
        if left[u] > 0: left[u] -= 1; ps += 1
        else:
            cand = [v for v in left if left[v] > 0 and v[0][1] == u[0][1] and (v[1].month, v[1].day) == (u[1].month, u[1].day) and lead(*v) == lead(*u)]
            if cand: left[cand[0]] -= 1; py += 1
            elif any(v[0] == u[0] for v in both): po += 1
            else: pn += 1
    ex = sum(left.values()); nb = sum(both.values()); mr = st.median([lead(*v) for v in both.elements()]) if nb else None; mp = st.median([lead(*u) for u in prog])
    for k, v in (('same', nb), ('onlyA', onlyA), ('onlyB', onlyB), ('psame', ps), ('pyear', py), ('pother', po), ('pnot', pn), ('extra', ex), ('prog', len(prog))): T[k] += v
    late = int(yr) >= 1965; era['prog_late' if late else 'prog_early'] += ps + py; era['read_late' if late else 'read_early'] += nb
    if mr is not None: cmp_n += 1; close += abs(mr - mp) <= 2
    print('%s  %s %-28s | %9d %7d %7d | %13d %9d %11d %10d | %22d | %s  %6.1f%s' % (e, yr, name[:28], nb, onlyA, onlyB, ps, py, po, pn, ex, ('%7.1f' % mr) if mr is not None else '      -', mp, '' if mr is None or abs(mr - mp) <= 2 else '   <-- more than two days apart'))
print()
print('THE TWO READERS: issues both give alike %d; only A %d; only B %d' % (T['same'], T['onlyA'], T['onlyB']))
print('THE PROGRAM AGAINST THE READERS: of its %d units in these entries, %d are an issue both readers give, with the same date; %d have the same day and month with the year one off on issue and date alike (the lead is the same); %d have the readers\' issue under another date; %d the readers do not give' % (T['prog'], T['psame'], T['pyear'], T['pother'], T['pnot']))
print('issues that both readers give and the program has not: %d' % T['extra'])
if not WAR: print('THE PROGRAM\'S REACH: of the issues both readers give, the program has %d of %d in the entries of 1915 to 1960 and %d of %d in those of 1965 to 1975' % (era['prog_early'], era['read_early'], era['prog_late'], era['read_late']))
print('ENTRIES: %d read by both readers with at least one issue alike; the median lead by the program is within two days of the readers\' in %d' % (cmp_n, close))
