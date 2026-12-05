"""table_compare.py KEYFILE OUT.tsv A-FILE [A-FILE ...] -- B-FILE [B-FILE ...] [-- DECISIONS.tsv] -- set the two readings of the 1848 tables side
by side, entry by entry.  A reading is a line "TABLE <label>" and under it lines "COUNTRY | Place | Month Day" (a reader's note in
brackets after a line is dropped).  Readers A saw the tables under their dates, readers B under codes (KEYFILE: code, date).
An entry's KEY is its place's letters in small type (so "Brazil (Rio)" is brazilrio), brought to one spelling by the list ALIAS below,
which only joins spellings of one place.  Entries of one table are matched by key; what is left on either side is matched by likeness
of the letters (at least 0.7), and what is still left is listed as read by one reader only.
OUT.tsv: date, key, country and place as A wrote them (or B where A has none), A's words, B's words, the day (ISO) where both give the
same month and day, and how: both / mine (DECISIONS.tsv: date, key, month and day as printed, why) / open (they differ and I have not
decided: the entry then counts for nothing) / one (one reader only) / noday (neither gives a day).  The year is 1848, or 1847 for a month later in the year than the table's.
Prints the counts and every open or one-reader entry."""
import csv, datetime, difflib, re, sys
MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'ap': 4, 'may': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
ALIAS = {}
def key_of(place): k = re.sub(r'[^a-z]', '', place.lower()); return ALIAS.get(k, k)
def as_day(s, issue):
    m = re.match(r'\s*([A-Za-z]{2,3})[a-z]*\.?\s*(\d{1,2})\s*$', s or '')
    if not m: return ''
    mo = MON.get(m.group(1).lower()[:3]) or MON.get(m.group(1).lower()[:2])
    if not mo: return ''
    y = issue.year - 1 if mo > issue.month else issue.year
    try: return datetime.date(y, mo, int(m.group(2))).isoformat()
    except ValueError: return ''
def read(paths, key=None):
    out = {}; cur = None
    for p in paths:
        for ln in open(p, encoding='utf-8'):
            ln = ln.rstrip('\n')
            while re.search(r'\s*\([^()|]*\)?\s*$', ln) and '(' in ln.split('|')[-1]: ln = re.sub(r'\s*\([^()|]*\)?\s*$', '', ln)          # a reader's notes in brackets after the line (there may be several) are not part of the entry
            ln = ln.strip().strip('`*').strip()
            if re.match(r'(?:#+\s*)?(?:AT THE END|ENTRY COUNTS|HARDEST|TRANSCRIPTION NOTES)', ln): cur = None; continue          # a reader's closing remarks are not entries
            m = re.match(r'(?:#+\s*)?TABLE\s+(Q\d\d|\d{4}-\d\d-\d\d)\s*$', ln)
            if m: lab = m.group(1); cur = key[lab] if key and lab in key else lab; out[cur] = []; continue
            f = [x.strip() for x in ln.split('|')]
            if cur and len(f) == 3 and f[1] and not set(f[1]) <= set('-: '): out[cur].append((f[0], f[1], f[2]))
    return out
if __name__ == '__main__':
    args = sys.argv[1:]; KEY, OUT = args[0], args[1]; rest = args[2:]; parts = [[]]
    for a in rest:
        if a == '--': parts.append([])
        else: parts[-1].append(a)
    key = dict(l.rstrip('\n').split('\t') for l in open(KEY, encoding='utf-8')); A = read(parts[0]); B = read(parts[1], key); dec = {}
    if len(parts) > 2:
        for r in csv.reader(open(parts[2][0], encoding='utf-8'), delimiter='\t'):
            if len(r) >= 3 and re.match(r'\d{4}-', r[0]): dec[(r[0], r[1])] = r[2]
    counts = {}; notes = []; rows = []
    for d in sorted(set(A) | set(B)):
        issue = datetime.date.fromisoformat(d); a = {}; b = {}
        for src, dst in ((A.get(d, []), a), (B.get(d, []), b)):
            for c, p, s in src:
                k = key_of(p)
                while k in dst: k += '+'          # a place named twice in one table keeps both
                dst[k] = (c, p, s)
        pairs = [(k, k) for k in a if k in b]; la = [k for k in a if k not in b]; lb = [k for k in b if k not in a]
        for k in list(la):
            m = difflib.get_close_matches(k, lb, n=1, cutoff=0.7)
            if m: pairs.append((k, m[0])); la.remove(k); lb.remove(m[0])
        for ka, kb in pairs:
            x, y = as_day(a[ka][2], issue), as_day(b[kb][2], issue)
            if (d, ka) in dec: v = as_day(dec[(d, ka)], issue); how = 'mine'
            elif x and x == y: v = x; how = 'both'
            elif not x and not y: v = ''; how = 'noday'
            else: v = ''; how = 'open'; notes.append('  OPEN %s %-18s A: %-10s B: %s' % (d, ka, a[ka][2], b[kb][2]))
            rows.append((d, ka, a[ka][0], a[ka][1], a[ka][2], b[kb][2], v, how)); counts[how] = counts.get(how, 0) + 1
        for k in la: rows.append((d, k, a[k][0], a[k][1], a[k][2], '', as_day(dec[(d, k)], issue) if (d, k) in dec else '', 'mine' if (d, k) in dec else 'one')); counts['one'] = counts.get('one', 0) + 1; notes.append('  ONLY A %s %-18s %s | %s' % (d, k, a[k][1], a[k][2]))
        for k in lb: rows.append((d, k, b[k][0], b[k][1], '', b[k][2], as_day(dec[(d, k)], issue) if (d, k) in dec else '', 'mine' if (d, k) in dec else 'one')); counts['one'] = counts.get('one', 0) + 1; notes.append('  ONLY B %s %-18s %s | %s' % (d, k, b[k][1], b[k][2]))
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('date\tkey\tcountry\tplace\ta\tb\tday\thow\n')
        for r in rows: f.write('\t'.join(r) + '\n')
    print('%d tables in A, %d in B; entries: %s' % (len(A), len(B), ', '.join('%s %d' % (k, counts[k]) for k in sorted(counts))))
    for n in notes: print(n)
