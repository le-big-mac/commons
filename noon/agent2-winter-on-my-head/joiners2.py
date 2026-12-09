"""joiners2.py DATADIR [others] -- an UNSEALED look, written after the checker's report of 9 December 2026.
The sealed scorer of sheet 1 took the first word after the FIRST "my head" in all the words the search shows for a scan; the passage
has "The sunshine is on my head." a few lines earlier, so for some scans it read the wrong place.  Here the joiner is the first
word after the phrase the search itself marks ("Winter is on my head"), in the first fragment where a word follows the mark.
A joiner that is neither "and" nor "but" is printed with its fragment (argument "others") to be read by eye; EYE below holds what
I read there, each a machine's misreading of one of the two words or a scan where the marked place is not the line.
Two tables: scans dated to a DAY (the sealed day() rule: a full date in the record that is not 1 January, or a date in the scan's
name), by decade; and all scans by the record's year, by the sealed periods (those years are not to be trusted for bundles)."""
import collections, glob, json, re, sys
D = sys.argv[1].rstrip('/') + '/'; OTHERS = len(sys.argv) > 2 and sys.argv[2] == 'others'
hits = []
for f in sorted(glob.glob(D + 'archive-fts/winter-all-p*.json')): hits += json.load(open(f, encoding='utf-8'))['response']['body']['hits'].get('hits', [])
def year(f):
    y = str(f.get('date') or f.get('year') or '')[:4]; return int(y) if re.fullmatch(r'\d{4}', y) else None
def day(f):
    d = str(f.get('date') or '')[:10]; m = re.fullmatch(r'(\d{4})-(\d\d)-(\d\d)', d)
    if m and (m.group(2), m.group(3)) != ('01', '01'): return d
    m = re.search(r'(?<!\d)(1[6-9]\d\d|20[0-2]\d)[-_.](0[1-9]|1[0-2])[-_.]([0-2]\d|3[01])(?!\d)', str(f.get('identifier')) + ' ' + str(f.get('file_basename') or ''))
    return '%s-%s-%s' % m.groups() if m else ''
def fragments(h): return [re.sub(r'\s+', ' ', t) for t in sum((h.get('highlight') or {}).values(), [])]
def after_mark(h):
    # every fragment's first word after the mark; a fragment where that word is "and" or "but" goes before one where it is
    # another (a heading above the passage, "WINTER IS ON MY HEAD, SPRING IN MY HEART", is one such other)
    found = []
    for t in fragments(h):
        for m in re.finditer(r'\{\{\{(.*?)\}\}\}', t):
            if 'head' not in m.group(1).lower(): continue
            w = re.search(r"[A-Za-z']+", t[m.end():].replace('{{{', '').replace('}}}', ''))
            if w: found.append((w.group(0).lower(), t))
    for w, t in found:
        if w in ('and', 'but'): return w, t
    return found[0] if found else (None, (fragments(h) or [''])[0])
# read by eye from the fragments printed with "others" (9 December 2026): the machine's misreadings of the two words
EYE_WORD = {}
EYE_SCAN = {}
def cls(h):
    w, t = after_mark(h); i = h['fields'].get('identifier')
    if w in ('and', 'but'): return w, w, t
    if i in EYE_SCAN: return EYE_SCAN[i], w, t
    if w in EYE_WORD: return EYE_WORD[w], w, t
    return ('none' if w is None else 'other'), w, t
if __name__ == '__main__':
    import os
    eye = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'joiners2_eye.py')
    if os.path.exists(eye):
        ns = {}; exec(compile(open(eye, encoding='utf-8').read(), eye, 'exec'), ns); EYE_WORD.update(ns['EYE_WORD']); EYE_SCAN.update(ns['EYE_SCAN'])
    print('scans in the kept answer: %d; by-eye readings applied: %d words, %d scans' % (len(hits), len(EYE_WORD), len(EYE_SCAN)))
    C = [(cls(h), h) for h in hits]
    if OTHERS:
        for (c, w, t), h in sorted(C, key=lambda x: (day(x[1]['fields']) or str(year(x[1]['fields']) or 9999))):
            if c in ('other', 'none'): f = h['fields']; print('%s | %s | %s | %s | %r | %s' % (c, day(f) or '-', year(f) or '?', f.get('identifier'), w, t[:330]))
        sys.exit()
    dd = [(day(h['fields']), c) for (c, w, t), h in C if day(h['fields'])]
    print('DAY-DATED scans: %d' % len(dd)); dec = collections.defaultdict(collections.Counter)
    for d, c in dd: dec[int(d[:4]) // 10 * 10][c] += 1
    print('decade | and | but | other | no word | but in 100 of and+but')
    for k in sorted(dec):
        a, b = dec[k]['and'], dec[k]['but']; print('%ds | %d | %d | %d | %d | %s' % (k, a, b, dec[k]['other'], dec[k]['none'], ('%.0f' % (100 * b / (a + b))) if a + b else '-'))
    fb = sorted(d for d, c in dd if c == 'but'); print('the oldest day-dated "but": %s; day-dated "and" in all: %d, "but" in all: %d' % (fb[0] if fb else 'none', sum(1 for d, c in dd if c == 'and'), len(fb)))
    print('ALL scans by the RECORD\'S year (bundles\' years are not to be trusted)')
    for name, lo, hi in [('before 1880', 0, 1879), ('1880-1899', 1880, 1899), ('1900-1949', 1900, 1949), ('1950-1999', 1950, 1999), ('2000 on', 2000, 2099)]:
        c = collections.Counter(cc for (cc, w, t), h in C if year(h['fields']) is not None and lo <= year(h['fields']) <= hi); n = c['and'] + c['but']
        print('%s | and %d | but %d | other %d | no word %d | and in 100 of and+but: %s' % (name, c['and'], c['but'], c['other'], c['none'], ('%.1f' % (100 * c['and'] / n)) if n else '-'))
    print('scans without a year in the record: %d' % sum(1 for (cc, w, t), h in C if year(h['fields']) is None))
