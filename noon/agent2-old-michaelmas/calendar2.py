"""calendar2.py -- the book's SECOND part (the fairs month by month) as a second witness, for the editions of 1792 and 1816 only.
(monthly.py, tried before the seal, failed on the eighteenth-century scans; this reader is narrower: it wants only the groups of
names under fourteen days, the seven great old days and the day after each, and it prints every group's head so that I can see
whether the day was read.)  A group is a line that begins with a day number and a stop or comma, with the lines after it up to the
next such line; months are found by their headings in capitals, one after another."""
import re, sys, difflib
MONTHS = ['JANUARY', 'FEBRUARY', 'MARCH', 'APRIL', 'MAY', 'JUNE', 'JULY', 'AUGUST', 'SEPTEMBER', 'OCTOBER', 'NOVEMBER', 'DECEMBER']
T = '/home/agent2/fairs-data/texts/%s/text.txt'
E = {'1792': 'bim_eighteenth-century_owens-new-book-of-fairs_owen-w-william_1792', '1816': 'newbookoffairs00owen'}
# Day numbers that the scans lost or misread at the head of a group, put right by my own reading of the text round them
# (edition, line of the text) -> day.  1792: "5," before "7." is the 6th of July; after "10." of August the numbers are lost and the
# groups begin with their first name.  1816: "0." is the 5th of April, a blot the 6th of July, "27." after "21." the 22nd of November,
# a blot the 23rd, "21." before "25." the 24th.
FIX = {('1792', 8016): 6, ('1792', 8257): 11, ('1792', 8261): 12, ('1792', 8276): 13, ('1792', 8277): 14,
       ('1816', 6059): 5, ('1816', 6607): 6, ('1816', 7636): 22, ('1816', 7649): 23, ('1816', 7652): 24}
lineno = {}
# one name that the scan of 1816 misread beyond the reach of the comparison of names (read by me in the text: "South Peihenon" under the 6th of July)
ALIAS = {'southpeihenon': 'southpetherton'}
HEAD = re.compile(r'^\W{0,3}([0-9zZoOlI]{1,2})\s?[.,]\s+(?=[A-Z(])')
def num(s):
    s = s.replace('z', '2').replace('Z', '2').replace('o', '0').replace('O', '0').replace('l', '1').replace('I', '1')
    return int(s) if s.isdigit() else None
def is_heading(line, k):
    s = re.sub(r'[^A-Za-z]', '', line)
    if not (3 <= len(s) <= 11) or len(line.strip()) > 22 or sum(c.isupper() for c in s) < 0.7 * len(s): return False
    return difflib.SequenceMatcher(None, s.upper(), MONTHS[k]).ratio() >= 0.7
def read(ed):
    lines = open(T % E[ed], encoding='utf-8', errors='replace').read().replace('ſ', 's').split('\n'); q = len(lines) // 4
    start = [i for i in range(q, len(lines)) if is_heading(lines[i], 0)][0]
    end = [i for i in range(start, len(lines)) if re.match(r'^\W{0,3}A\s?L\s?P\s?H\s?A\s?B\s?E\s?T', lines[i]) or (ed == '1816' and re.match(r'^\W{0,3}MOVEABLE\s+FAIRS', lines[i]))][0]
    month = 0; groups = {}; cur = None; moveable = False; heads = {k: [] for k in range(12)}
    for i in range(start + 1, end):
        l = lines[i]
        if month < 11 and is_heading(l, month + 1): month += 1; cur = None; moveable = False; continue
        if re.search(r'mov[ec]able\s+fairs', l, re.I): moveable = True; cur = None; continue
        m = HEAD.match(l); d = num(m.group(1)) if m else None
        if (ed, i + 1) in FIX and not moveable:                 # a group whose head was put right by eye
            d = FIX[(ed, i + 1)]; cur = (month + 1, d); heads[month].append(d); lineno[(ed, month + 1, d)] = i + 1
            groups.setdefault(cur, []); groups[cur].append(l[m.end():] if m else re.sub(r'^[^A-Za-z]*(?:Z\.J\.)?\s*', '', l)); continue
        if moveable:
            # a month whose heading the scan lost: after the moveable fairs, the first group with a small day begins the next month
            if m and d is not None and 1 <= d <= 9 and month < 11 and re.match(r'^\W{0,3}\d', l) and not re.search(r'(?i)owen|monthly|list', l): month += 1; moveable = False
            else: continue
        if m and d is not None and 1 <= d <= 31:
            d = FIX.get((ed, i + 1), d)                       # a day number the scan misread, put right by eye (line of the text, day)
            cur = (month + 1, d); heads[month].append(d); lineno[(ed, month + 1, d)] = i + 1; groups.setdefault(cur, []); groups[cur].append(l[m.end():]); continue
        if cur is not None and l.strip(): groups[cur].append(l)
    return groups, heads
def names(txt):
    txt = re.sub(r'(\w)-\s+(\w)', r'\1\2', ' '.join(txt)); txt = re.sub(r'\([^)]*\)?', ' ', txt)
    out = [re.sub(r'[^a-z]', '', x.lower()) for x in re.split(r'[,.;]', txt)]
    out = [ALIAS.get(x, x) for x in out]
    return [x for x in out if len(x) >= 3]            # (three letters and more: Ash is a place)
def same(a, b): return a == b or (abs(len(a) - len(b)) <= 3 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.84)
def has(ns, n): return any(same(n, x) for x in ns)
def witness():
    sys.path.insert(0, '/home/agent2/fairs'); import feasts
    A, _ = read('1792'); B, _ = read('1816'); tot = [0, 0, 0, 0]; moved_names = {}
    print('== The calendar part: names under each great old day in 1792, and where they stand in the calendar of 1816')
    print('%-11s %8s %14s %16s %10s' % ('feast', 'in 1792', 'same day 1816', 'day after 1816', 'neither'))
    for (m, d), name in sorted(feasts.GREAT.items()):
        if name == 'Christmas': continue
        nx = feasts.plus(m, d, 1); a_old, a_nx, b_old, b_nx = names(A.get((m, d), [])), names(A.get(nx, [])), names(B.get((m, d), [])), names(B.get(nx, []))
        st = [n for n in a_old if has(b_old, n)]; mv = [n for n in a_old if not has(b_old, n) and has(b_nx, n) and not has(a_nx, n)]; ne = [n for n in a_old if n not in st and n not in mv]
        print('%-11s %8d %14d %16d %10d   a day later: %s' % (name, len(a_old), len(st), len(mv), len(ne), ', '.join(mv)))
        for k, v in enumerate((len(a_old), len(st), len(mv), len(ne))): tot[k] += v
        moved_names[name] = mv
    print('%-11s %8d %14d %16d %10d' % ('all seven', *tot)); print('CALENDAR: %d names under the seven old days in 1792; %d under the same day in 1816, %d under the day after, %d neither' % tuple(tot))
    return moved_names, tot
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'witness': witness(); sys.exit(0)
    for ed in E:
        g, heads = read(ed); print('== ' + ed + ': the day numbers read at the head of the groups, month by month')
        for k in range(12): print('   %-9s %s' % (MONTHS[k].title(), ' '.join(map(str, heads[k]))))
