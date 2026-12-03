"""monthly.py -- the SECOND part of Owen's Book of Fairs: the fairs month by month, day by day ("10. Cawston, Dronfield.").

A second, independent reading of the same facts: the days here are the numbers at the head of each group, which must rise through a
month, so a misread one shows; the places are the names under them.  Read: months (headings JANUARY ... or, where a heading was
misread, the fall of the day numbers), the fixed days of each month up to its "Moveable Fairs in ..." line, the names under each day.
Compared: a name of edition A under day d is KEPT if edition B has it under d; MOVED +1 if B has it under d+1 and not under d, and A
has it not under d+1; MOVED -1 likewise.  Names are compared with letters only, lower case; two names are the same when they agree
letter for letter or by a ratio of 0.84 and more (difflib).  Nothing here knows which edition is which."""
import re, difflib
MONTH_NAMES = ['JANUARY', 'FEBRUARY', 'MARCH', 'APRIL', 'MAY', 'JUNE', 'JULY', 'AUGUST', 'SEPTEMBER', 'OCTOBER', 'NOVEMBER', 'DECEMBER']
DIM = [0, 31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

def part2(text):
    """the lines of the calendar: from the heading JANUARY (or forty lines before the first 'Moveable Fairs') to the alphabetical list
    if that comes after, else to the end"""
    lines = text.replace('ſ', 's').split('\n'); q = len(lines) * 0.25
    mov = [i for i, l in enumerate(lines) if i > q and re.search(r'mov[ec]able\s+fairs', l, re.I)]
    alp = [i for i, l in enumerate(lines) if i > q and re.match(r'^\W{0,3}A\s?L\s?P\s?H\s?A\s?B\s?E\s?T\s?I\s?C\s?A\s?L', l)]
    jan = [i for i, l in enumerate(lines) if i > q and re.match(r'^\W{0,3}J\s?A\s?N\s?U\s?A\s?R\s?Y\W{0,4}\s*$', l)]
    assert mov, 'no calendar found'
    start = jan[0] if jan and 0 <= mov[0] - jan[0] <= 80 else mov[0] - 40
    after = [a for a in alp if a > mov[-1]]
    end = after[0] if after else len(lines)
    return lines[start:end]

def heading(line):
    """which month's heading is this line, if any: mostly capitals, few letters, close to a month's name"""
    s = re.sub(r'[^A-Za-z]', '', line)
    if not (3 <= len(s) <= 12) or sum(c.isupper() for c in s) < 0.6 * len(s) or len(line.strip()) > 24: return None
    best = max(range(12), key=lambda k: difflib.SequenceMatcher(None, s.upper(), MONTH_NAMES[k]).ratio())
    r = difflib.SequenceMatcher(None, s.upper(), MONTH_NAMES[best]).ratio()
    return best + 1 if r >= 0.72 else None

HEAD = re.compile(r'^\W{0,3}([0-9zZoOlI]{1,2})\s?[.,:;]\s*(?=[A-Z(])')
def daynum(s):
    s = s.replace('z', '2').replace('Z', '2').replace('o', '0').replace('O', '0').replace('l', '1').replace('I', '1')
    return int(s) if s.isdigit() else None

def norm(name):
    name = re.sub(r'\([^)]*\)?', ' ', name)                                 # "(Warwickshire)" is not part of the name
    return re.sub(r'[^a-z]', '', name.lower())

def read_calendar(text):
    """-> (cal, notes): cal[(month, day)] = list of names (letters only); notes = counts of what was doubtful"""
    lines = part2(text); month = 1; state = 'fixed'; prev = 0; cur = None; cal = {}; notes = {'months': 1, 'by_heading': 0, 'by_fall': 0, 'doubtful_heads': 0, 'groups': 0}
    pending = []                                                               # (line index, raw number or None) of headers in this month
    groups = []                                                                # (month, day or None, text)
    for l in lines:
        if re.search(r'mov[ec]able\s+fairs', l, re.I): state = 'moveable'; cur = None; continue
        h = heading(l)
        if h is not None and h == month + 1 and (state == 'moveable' or prev >= 20):
            month = h; state = 'fixed'; prev = 0; cur = None; notes['months'] += 1; notes['by_heading'] += 1; continue
        m = HEAD.match(l)
        d = daynum(m.group(1)) if m else None
        if m and d is not None and 1 <= d <= 31:
            if state == 'moveable':
                if d <= 12 and month < 12:                                     # a new month whose heading was not read
                    month += 1; state = 'fixed'; prev = 0; notes['months'] += 1; notes['by_fall'] += 1
                else: continue
            if d > prev and d <= DIM[month]:
                cur = [month, d, l[m.end():]]; groups.append(cur); prev = d; continue
            if d <= prev and prev >= 25 and d <= 5 and month < 12 and state == 'fixed' and False: pass
            cur = [month, None, l[m.end():]]; groups.append(cur); notes['doubtful_heads'] += 1; continue      # a head that does not rise: its day is not known
        if state == 'fixed' and cur is not None and l.strip(): cur[2] += ' ' + l
    for i, (mo, d, txt) in enumerate(groups):
        if d is None:                                                           # one value only between its neighbours? then it is that
            before = [g[1] for g in groups[:i] if g[0] == mo and g[1] is not None][-1:] or [0]
            after = [g[1] for g in groups[i + 1:] if g[0] == mo and g[1] is not None][:1] or [DIM[mo] + 1]
            if after[0] - before[0] == 2: d = before[0] + 1
        if d is None: continue
        txt = re.sub(r'(\w)[-¬»]\s+(\w)', r'\1\2', txt)
        names = [norm(x) for x in re.split(r'[,.;]', txt)]
        cal.setdefault((mo, d), []).extend(n for n in names if len(n) >= 4)
        notes['groups'] += 1
    return cal, notes

def same_name(a, b):
    return a == b or (abs(len(a) - len(b)) <= 3 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.84)

def has(cal, key, name):
    return any(same_name(name, x) for x in cal.get(key, []))

def step(mo, d, k):
    """the day k days on from (mo, d), in a common year"""
    d += k
    while d > DIM[mo] - (1 if mo == 2 else 0):
        d -= DIM[mo] - (1 if mo == 2 else 0); mo = mo % 12 + 1
    while d < 1:
        mo = (mo - 2) % 12 + 1; d += DIM[mo] - (1 if mo == 2 else 0)
    return mo, d

def compare_calendars(ca, cb):
    """-> rows (month, day, name, kind): kind 'same', 'plus1', 'minus1' or 'none' (the name is under none of the three days in B)"""
    rows = []
    for (mo, d), names in sorted(ca.items()):
        for n in names:
            if has(cb, (mo, d), n): k = 'same'
            else:
                up = has(cb, step(mo, d, 1), n) and not has(ca, step(mo, d, 1), n)
                dn = has(cb, step(mo, d, -1), n) and not has(ca, step(mo, d, -1), n)
                k = 'plus1' if up and not dn else 'minus1' if dn and not up else 'none'
            rows.append((mo, d, n, k))
    return rows
