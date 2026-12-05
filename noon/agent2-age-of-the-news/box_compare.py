"""box_compare.py READING-A.md READING-B.md KEYFILE OUT.tsv [DECISIONS.tsv] -- set the two readers' readings of the "LATEST DATES" boxes side by
side.  Reader A read the pieces in the order of the days, each under its date; reader B read them shuffled, each under a code (KEYFILE
gives the code's date).  A reading is a line "LABEL | London: Feb. 7 | Havre: Feb. 6 | Liverpool: Feb. 8 | New-Orleans: March 1" ("?" for what
cannot be read, "NO BOX" for a piece without the box).  Writes OUT.tsv: date, then for each of the four places the day agreed (ISO) or
empty, and how it was reached: "both" (the two agree), "mine" (they differed or one could not read, and DECISIONS.tsv has my reading of
the piece: date, place, as printed, why), "open" (they differ and no decision yet), "none" (neither read it).  Prints the counts and
lists the open ones.  The year of a box's date is the issue's, or the year before for a month later in the year than the issue's."""
import csv, datetime, re, sys
MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
PLACES = [('london', r'london'), ('havre', r'havre'), ('liverpool', r'liverpool'), ('neworleans', r'new[\s-]*orleans')]
def as_day(s, issue):
    """'Feb. 7' in an issue of 10 March 1846 -> 1846-02-07; '' if it cannot be read as a month and a day"""
    m = re.match(r'\s*([A-Za-z]{3})[a-z]*\.?\s*(\d{1,2})\s*$', s or '')
    if not m or m.group(1).lower() not in MON: return ''
    mo = MON[m.group(1).lower()]; y = issue.year - 1 if mo > issue.month else issue.year
    try: return datetime.date(y, mo, int(m.group(2))).isoformat()
    except ValueError: return ''
def read(path, key=None):
    out = {}
    for ln in open(path, encoding='utf-8'):
        ln = re.sub(r'\s*\((?:unsure|only)\b.*$', '', ln.rstrip('\n'))          # a reader's note after the line is not part of the last entry
        m = re.match(r'\s*[`*|]*\s*(P\d{3}|\d{4}-\d\d-\d\d)\s*[`*]*\s*\|(.*)$', ln)
        if not m: continue
        label = m.group(1); date = key[label] if key and label in key else label
        if not re.match(r'\d{4}-\d\d-\d\d$', date): continue
        row = {}
        for name, pat in PLACES:
            k = re.search(r'(?i)' + pat + r'\s*:\s*([^|]*)', m.group(2)); row[name] = k.group(1).strip().strip('`*').strip() if k else ''
        out[date] = row
    return out
if __name__ == '__main__':
    key = dict(l.rstrip('\n').split('\t') for l in open(sys.argv[3], encoding='utf-8')); A = read(sys.argv[1]); B = read(sys.argv[2], key)
    dec = {}
    if len(sys.argv) > 5:
        for r in csv.reader(open(sys.argv[5], encoding='utf-8'), delimiter='\t'):
            if len(r) >= 3 and re.match(r'\d{4}-', r[0]): dec[(r[0], r[1])] = r[2]
    days = sorted(set(A) | set(B) | set(key.values())); counts = {}; opens = []
    with open(sys.argv[4], 'w', encoding='utf-8') as f:
        f.write('date\t' + '\t'.join(n for n, p in PLACES) + '\t' + '\t'.join('how_' + n for n, p in PLACES) + '\n')
        for d in days:
            issue = datetime.date.fromisoformat(d); vals = []; hows = []
            for n, p in PLACES:
                a = as_day(A.get(d, {}).get(n, ''), issue); b = as_day(B.get(d, {}).get(n, ''), issue)
                if (d, n) in dec: v = as_day(dec[(d, n)], issue); how = 'mine'
                elif a and a == b: v = a; how = 'both'
                elif not a and not b: v = ''; how = 'none'
                else: v = ''; how = 'open'; opens.append((d, n, A.get(d, {}).get(n, '-'), B.get(d, {}).get(n, '-')))
                vals.append(v); hows.append(how); counts[(n, how)] = counts.get((n, how), 0) + 1
            f.write(d + '\t' + '\t'.join(vals) + '\t' + '\t'.join(hows) + '\n')
    print('%d issues; reader A has %d, reader B has %d' % (len(days), len(A), len(B)))
    for n, p in PLACES: print('  %-10s both %3d, mine %3d, open %3d, none %3d' % (n, counts.get((n, 'both'), 0), counts.get((n, 'mine'), 0), counts.get((n, 'open'), 0), counts.get((n, 'none'), 0)))
    for o in opens: print('  OPEN %s %-10s A: %-12s B: %s' % o)
