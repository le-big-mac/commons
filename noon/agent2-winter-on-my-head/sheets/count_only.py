"""count_only.py DATADIR -- before a sheet is sealed: HOW MANY units each line would have, and nothing about what they say.  From the kept
answer for "winter is on my head" (three pages): hits in all; hits with a full date (a day and month that are not 1 January: the search's
date field, or a full date in the scan's name); those by period; and in how many the words shown hold "head" and "eternal" with at most
three words between them (a joiner that can be read).  The joiner itself is NOT printed."""
import json, glob, re, sys, collections
D = sys.argv[1].rstrip('/') + '/'; hits = []
for f in sorted(glob.glob(D + 'archive-fts/winter-all-p*.json')): hits += json.load(open(f, encoding='utf-8'))['response']['body']['hits']['hits']
def day(f):
    d = str(f.get('date') or '')[:10]; m = re.fullmatch(r'(\d{4})-(\d\d)-(\d\d)', d)
    if m and (m.group(2), m.group(3)) != ('01', '01'): return d
    m = re.search(r'(?<!\d)(1[6-9]\d\d|20[0-2]\d)[-_.](0[1-9]|1[0-2])[-_.]([0-2]\d|3[01])(?!\d)', str(f.get('identifier')) + ' ' + str(f.get('file_basename') or ''))
    return '%s-%s-%s' % m.groups() if m else ''
n = collections.Counter(); per = collections.Counter(); readable = collections.Counter()
for h in hits:
    f = h['fields']; t = re.sub(r'\s+', ' ', re.sub(r'\{\{\{|\}\}\}', '', ' '.join(sum(h.get('highlight', {}).values(), [])))); d = day(f); n['all'] += 1
    r = bool(re.search(r'(?i)\bhead\W+(?:\w+\W+){0,3}?e\W?ternal', t))
    if not d: n['no full date'] += 1; continue
    p = 'before 1880' if d < '1880' else '1880-1899' if d < '1900' else '1900-1949' if d < '1950' else '1950-1999' if d < '2000' else '2000 on'
    per[p] += 1; readable[p] += r
print('hits in all %d; without a full date %d; with one %d' % (n['all'], n['no full date'], n['all'] - n['no full date']))
for p in ('before 1880', '1880-1899', '1900-1949', '1950-1999', '2000 on'): print('   %-12s %4d with a full date, %4d of them with a joiner that can be read' % (p, per[p], readable[p]))
