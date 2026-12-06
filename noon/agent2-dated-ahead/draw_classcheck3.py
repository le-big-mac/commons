"""draw_classcheck3.py -- thirty of the issues that lost_1910.py finds in the volume of 1910 (the bracketed form), drawn by lot (seed 1910), each
shown with the machine's text around it, for a fresh instance to judge against that text: is it an issue dated by one month, and are the issue
and the day of publication as the pattern read them?  Writes the units as shown (check/class-check-1910-units-as-shown.txt) and, for the judge,
the same list in the data folder.  The pattern is lost_1910.py's, word for word; this program stops if it does not find the same number."""
import datetime, gzip, random, re
t = re.sub(r'\s+', ' ', gzip.open('/home/agent2/postdates-data/ia/catalogofcopyrig52libr/hocr_searchtext.txt.gz', 'rt', encoding='utf-8', errors='replace').read())
MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'june': 6, 'jun': 6, 'july': 7, 'jul': 7, 'aug': 8, 'sept': 9, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}; M = r'(Jan|Feb|Mar|Apr|May|June|Jun|July|Jul|Aug|Sept|Sep|Oct|Nov|Dec)'
NAME = 'January February March April May June July August September October November December'.split()
hits = []
for m in re.finditer(r'(?<![\w.-])' + M + r'\.?,? ?((?:19)\d\d)[.,]? ?\[ ?\d{1,6} ?\]? ?(?:©|\(c\)) ?' + M + r'[.,:]? ?(\d{1,2})(?!\d)(?:, ?((?:19)\d\d))?', t):
    im, iy, pm, pd, py = MON[m.group(1).lower()], int(m.group(2)), MON[m.group(3).lower()], int(m.group(4)), int(m.group(5)) if m.group(5) else None
    if py is None: py = iy - 1 if (pm >= 10 and im <= 3) else iy
    try: pub = datetime.date(py, pm, pd); ld = (datetime.date(iy, im, 1) - pub).days
    except ValueError: continue
    if abs(iy - 1910) <= 1 and -75 <= ld <= 135: hits.append((m.start(), im, iy, pub, ld))
assert len(hits) == int(re.search(r'the first issues it loses: +(\d+) units', open('/home/agent2/postdates/lost-1910.out').read()).group(1)), len(hits)
out = []
for n, (at, im, iy, pub, ld) in enumerate(sorted(random.Random(1910).sample(hits, 30)), 1):
    out.append('UNIT %02d (catalog of 1910)\n  TEXT: ...%s[HERE>]%s...\n  THE PROGRAM READ: an issue dated %s %d; published (date after the copyright sign) %s\n' % (n, t[max(0, at - 170):at], t[at:at + 190], NAME[im - 1], iy, pub.isoformat()))
s = '\n'.join(out); open('/home/agent2/postdates/check/class-check-1910-units-as-shown.txt', 'w', encoding='utf-8').write(s); open('/home/agent2/postdates-data/classcheck3/units.txt', 'w', encoding='utf-8').write(s)
print('drawn: 30 of %d' % len(hits))
