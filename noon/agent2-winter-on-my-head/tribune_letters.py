"""tribune_letters.py DATADIR -- an unsealed look: on every kept page of the New-York Tribune (sn83030214) that has the head "LETTER
FROM ARSENE" (his letters stand under "LIFE IN PARIS" or another head; a letter of Henry James's stands under "PARIS REVISITED"),
the words that follow down to the letter's date line ("Paris, Oct. 15.-"), as the Library's machine read them, and the days from
that date line to the day of the number.  The date lines are the machine's reading; the day of the number is the
Library's.  A line beginning FIG is one that make-numbers.py reads."""
import datetime, glob, json, os, re, sys
D = sys.argv[1].rstrip('/') + '/'; MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
rows = []
for w in sorted(glob.glob(D + 'loc-pages/*sn83030214*.words')):
    raw = open(w, encoding='utf-8', errors='replace').read()
    try:
        m = re.findall(r'"full_text": "((?:[^"\\]|\\.)*)"', json.dumps(json.loads(raw))); s = ' '.join(json.loads('"%s"' % x) for x in m) if m else raw
    except Exception: s = re.sub(r'<[^>]+>', ' ', raw)
    s = re.sub(r'\s+', ' ', s); nm = re.search(r'(\d{4})_(\d\d)_(\d\d)_ed_1__sp_(\d+)', w); day = datetime.date(int(nm.group(1)), int(nm.group(2)), int(nm.group(3)))
    for h in re.finditer(r'LETTER FROM ARSENE', s):
        after = s[h.end():h.end() + 700]; d = re.search(r'(?i)\bPa[rn][is1l]s?,? ?(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*[.,]? ?(\d{1,2})\b', after)
        if not d: rows.append((day, int(nm.group(4)), None, None, after[:160])); continue
        mo, dd = MON[d.group(1).lower()], int(d.group(2)); y = day.year if (mo, dd) <= (day.month, day.day) else day.year - 1
        rows.append((day, int(nm.group(4)), datetime.date(y, mo, dd), d.group(0), after[:d.end() + 60]))
for day, sp, dl, how, words in rows:
    print('%s page %d | date line: %s | %s | ...%s...' % (day, sp, how or 'NOT READ', ('%d days before the number' % (day - dl).days) if dl else '-', words))
got = sorted(set((dl, day) for day, sp, dl, how, words in rows if dl)); gaps = [(day - dl).days for dl, day in got]
print('FIG letters %d' % len(got)); print('FIG gaps %s' % ' '.join(str(g) for g in gaps)); print('FIG gap_min %d' % min(gaps)); print('FIG gap_max %d' % max(gaps))
hugo = [(dl, day) for dl, day in got if day == datetime.date(1876, 1, 10)]
if hugo: print('FIG hugo_gap %d' % (hugo[0][1] - hugo[0][0]).days); others = [(day - dl).days for dl, day in got if day != datetime.date(1876, 1, 10)]; print('FIG others %d' % len(others)); print('FIG others_min %d' % min(others)); print('FIG others_max %d' % max(others))
