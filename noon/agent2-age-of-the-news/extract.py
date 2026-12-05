"""extract.py PAGESDIR OUT.tsv PLACES... -- datelines of the named places in the fetched pages, with the age of each in days.

A DATELINE here is one of three shapes in a page's recognised words (the place's name whole, in any case; "New-Orleans" and "New Orleans",
"San Francisco" and "San-Francisco" count alike):
  p  the place, then at most 30 other characters with no full stop followed by a capital in them (a weekday, "evening", "P. M."), then a
     month's name or its short form and a day:           LONDON, Friday Evening, Jan. 5.
  d  the place, a day with or without "th", then a month:  Liverpool, 5th Jan.
  u  the place, then "dates", "papers", "advices", "accounts" or "intelligence", "to" or "of" (the), and a day, with or without "inst." or
     "ult.":                                              Liverpool dates to the 24th ult.
The AGE is the issue's date less the dateline's date.  The dateline has no year: of the two years that it could be, the one is taken that
puts it nearest the issue's date, before or after; shape u with "inst." is of the issue's month, with "ult." of the month before, and
without either the latest such day of the month that is not after the issue.  A dateline up to 30 days AFTER its issue (age -1 to -30) cannot be news and is kept on purpose: it shows how often the rule makes
a date out of something else.  Ages over 90 and under -30 are dropped.  PLACES are given as GROUP=Name|Name (GROUP names the row).

HOW THE PLACE STANDS is set down too, because a shipping list is full of "Liverpool Dec. 16" (the day a sailing ship left), which is no
news: caps (the place in capitals, as a dispatch or a letter is headed: at least two capitals and at least half its letters), line (not
in capitals, but the first word of a printed line), mid (neither).

Columns: paper, issue date, page, group, place as printed, how it stands, shape, age, and the words around (40 before, 90 after)."""
import datetime, glob, os, re, sys
MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
MRE = r'(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sept?(?:ember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)'
def place_re(name): return r'(?<![A-Za-z])' + r'[\s-]+'.join(re.escape(w) for w in re.split(r'[\s-]+', name)) + r'(?![A-Za-z])'
def nearest(issue, month, day):
    best = None
    for y in (issue.year - 1, issue.year, issue.year + 1):
        try: d = datetime.date(y, month, day)
        except ValueError: continue
        a = (issue - d).days
        if best is None or abs(a) < abs(best): best = a
    return best
def nearest_dom(issue, day, tag):
    c = []
    for k in (-1, 0, 1):
        m = issue.month + k; y = issue.year + (m - 1) // 12; m = (m - 1) % 12 + 1
        try: c.append(((issue - datetime.date(y, m, day)).days, k))
        except ValueError: pass
    if tag == 'inst': c = [x for x in c if x[1] == 0]
    elif tag == 'ult': c = [x for x in c if x[1] == -1]
    else: c = [x for x in c if x[0] >= 0]          # "dates to the 30th" cannot be a day still to come: the latest such day not after the issue
    return min(c, key=lambda x: abs(x[0]))[0] if c else None
def datelines(text, issue, names):
    out = []; t = text
    for name in names:
        P = place_re(name)
        for m in re.finditer(P + r'((?:(?!\.\s+[A-Z])[^\n]){0,30}?)(?<![A-Za-z])' + MRE + r'\.?,?\s{0,3}(\d{1,2})(?!\d)', t, re.I):
            if re.search(MRE + r'|\d', m.group(1), re.I): continue          # another date or a figure stands between: not this place's
            out.append((m.start(), name, 'p', nearest(issue, MON[m.group(2)[:3].lower()], int(m.group(3)))))
        for m in re.finditer(P + r'[,.:;]?\s{1,3}(\d{1,2})(?:st|nd|rd|th|d)?\.?,?\s{1,3}' + MRE + r'(?![a-z])', t, re.I):
            out.append((m.start(), name, 'd', nearest(issue, MON[m.group(2)[:3].lower()], int(m.group(1)))))
        for m in re.finditer(P + r'\s+(?:dates|papers|advices|accounts|intelligence)\s+(?:are\s+|is\s+)?(?:to|of)\s+(?:the\s+)?(\d{1,2})(?:st|nd|rd|th|d)?(?:\s+(inst|ult))?', t, re.I):
            out.append((m.start(), name, 'u', nearest_dom(issue, int(m.group(1)), (m.group(2) or '').lower())))
    seen = set(); res = []
    for pos, name, shape, age in sorted(out):
        if age is None or age > 90 or age < -30 or (pos, name) in seen: continue
        seen.add((pos, name)); res.append((pos, name, shape, age))
    return res
def stands(t, pos, n):
    w = t[pos:pos + n]; letters = [c for c in w if c.isalpha()]
    ups = sum(1 for c in letters if c.isupper())
    if ups >= 2 and 2 * ups >= len(letters): return 'caps'          # (small capitals often come out of the reading machine mixed: WasHINGTON)
    before = t[max(0, pos - 6):pos]
    return 'line' if (pos == 0 or '\n' in before and not any(c.isalnum() for c in before.split('\n')[-1])) else 'mid'
if __name__ == '__main__':
    D, OUT, groups = sys.argv[1], sys.argv[2], [a.split('=') for a in sys.argv[3:]]; rows = 0; pages = 0
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('paper\tissue\tpage\tgroup\tplace\thead\tshape\tage\twords\n')
        for p in sorted(glob.glob(os.path.join(D, '*', '*', 'p*.txt'))):
            paper, day, pg = p.split(os.sep)[-3], p.split(os.sep)[-2], int(os.path.basename(p)[1:3]); issue = datetime.date.fromisoformat(day); t = open(p, encoding='utf-8', errors='replace').read(); pages += 1
            for g, names in groups:
                for pos, name, shape, age in datelines(t, issue, names.split('|')):
                    w = re.sub(r'\s+', ' ', t[max(0, pos - 40):pos + 90]); f.write('%s\t%s\t%d\t%s\t%s\t%s\t%s\t%d\t%s\n' % (paper, day, pg, g, t[pos:pos + len(name)].replace('\n', ' '), stands(t, pos, len(name)), shape, age, w.replace('\t', ' '))); rows += 1
    print('%d pages read; %d datelines written to %s' % (pages, rows, os.path.basename(OUT)))
