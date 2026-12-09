"""made_up1.py SCRATCH -- the ruler of score1.py: five made-up worlds whose answers I know (every line holds; ten lines fail; no line has a
verdict; only the first file is there; only the file of finds is there, and lines 5 to 8 fail), in the forms the real files have (a hit without a year, a year-only record, a full date in
the scan's name, words shown without a joiner, a widened find older than the sealed ones, a tie on the oldest day).  The scorer is run
on each and its verdicts are held against mine.  Prints one line for each world and RULER: ... all as expected."""
import json, os, shutil, subprocess, sys
S = sys.argv[1].rstrip('/') + '/'; HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
def hit(ident, date=None, year=None, text='', base=None):
    f = {'identifier': ident, 'title': ident}
    if date: f['date'] = date + 'T00:00:00Z'
    if year: f['year'] = str(year)
    if base: f['file_basename'] = base
    return {'fields': f, 'highlight': {'text': [text]}}
def put(d, name, hits, total=None):
    os.makedirs(d + 'archive-fts', exist_ok=True)
    json.dump({'response': {'body': {'hits': {'total': len(hits) if total is None else total, 'hits': hits}}}}, open(d + 'archive-fts/%s-p1.json' % name, 'w'))
J = {'and': 'Winter is on my {{{head}}}, and eternal spring is in my heart.', 'but': 'winter is on my head, but e-ternal spring is in my heart', 'other': 'Winter is on my head while yet eternal spring', 'none': 'he said that the winter is on my head'}
def winter(spec):
    """spec: period -> (and, but, other) by record year; and 'day' -> (and, but, other) day-dated in 1880-1949 among them"""
    hits = []; k = 0
    for (y0, counts) in spec['year']:
        for j, n in zip(('and', 'but', 'other'), counts):
            for _ in range(n): k += 1; hits.append(hit('scan%d' % k, date='%d-01-01' % y0, text=J[j]))
    for j, n in zip(('and', 'but', 'other'), spec['day']):
        for i in range(n): k += 1; hits.append(hit('sim_paper_1890-0%d-1%d_%d' % (1 + i % 9, i % 9, k), year=1890, text=J[j]) if i % 2 else hit('scan%d' % k, date='1905-06-%02d' % (1 + i % 27), text=J[j]))
    hits += [hit('noyear1', text=J['and']), hit('nojoiner1', date='1890-01-01', text=J['none']), hit('nojoiner2', date='1890-03-04', text=J['none'])]
    return hits
def tsv(d, rows):
    open(d + 'found.tsv', 'w').write('list\tdate\twhere\thow\tjoiner\tword\ttribune\thoussaye\n' + ''.join('\t'.join(r) + '\n' for r in rows))
def french(d, hv, pr, years):
    put(d, 'hiver', hv); put(d, 'printemps', pr); open(d + 'french-years.tsv', 'w').write(''.join('%s\t%s\n' % x for x in years))
FR = lambda i, y, w: hit(i, date=('%d-01-01' % y) if y else None, text="L'hiver est sur ma tête, le printemps éternel est dans mon %s" % w)
worlds = {}
# ---- every line holds.  By the record's year: 1880-1899 and in 21 of 25 and more with the day-dated ones; the share of but rises 1880-1899 <
#      1900-1949 < 1950-1999 < 2000 on (all but there); the first decade with but in more than half is the 1920s
d = S + 'hold/'; put(d, 'winter-all', winter({'year': [(1885, (21, 2, 2)), (1920, (4, 16, 0)), (1970, (1, 11, 0)), (2005, (0, 12, 0))], 'day': (19, 1, 2)}))
tsv(d, [('A', '1877-01-06', 'a weekly', 'sealed', 'and', 'heart', 'no', 'no'), ('B', '1875-12-28', 'New-York Tribune', 'sealed', 'and', 'heart', 'yes', 'yes'), ('B', '1875-12-28', 'another paper of that day', 'sealed', 'unread', 'heart', 'no', 'no'), ('B', '1875-11-01', 'a widened find', 'widened', 'but', 'soul', 'no', 'no')])
open(d + 'listB-status.txt', 'w').write('answered\n'); french(d, [FR('f1', 1881, 'âme'), FR('f2', 1888, 'àme'), FR('f3', None, 'ame')], [FR('f1', 1881, 'âme'), FR('f4', 1902, '')], [('f3', '1876')])
put(d, 'heart', [], 1000); put(d, 'soul', [], 12); put(d, 'forest1', [hit('g1', date='1878-01-01', text='like a forest')], 8); put(d, 'forest2', [], 5); put(d, 'forest3', [], 0)
worlds['hold'] = {n: 'HELD' for n in range(1, 13)}
# ---- every line fails
d = S + 'fail/'; put(d, 'winter-all', winter({'year': [(1885, (15, 8, 2)), (1920, (16, 2, 0)), (1970, (2, 10, 0)), (2005, (8, 4, 0))], 'day': (15, 5, 2)}))
tsv(d, [('B', '1876-03-18', 'a paper', 'sealed', 'but', 'soul', 'no', 'no'), ('B', '1876-02-10', 'New-York Tribune', 'sealed', 'and', 'heart', 'yes', 'yes'), ('A', '1877-01-06', 'a weekly', 'sealed', 'and', 'heart', 'no', 'no')])
open(d + 'listB-status.txt', 'w').write('answered\n'); french(d, [FR('f1', 1881, 'âme'), FR('f2', 1888, 'cœur'), FR('f3', None, 'âme')], [FR('f4', 1902, 'âme')], [('f3', '1885')])
put(d, 'heart', [], 100); put(d, 'soul', [], 30); put(d, 'forest1', [hit('g1', date='1882-05-06', text='like a forest')], 8); put(d, 'forest2', [], 5); put(d, 'forest3', [], 0)
worlds['fail'] = {n: 'FAILED' for n in range(1, 13)}; worlds['fail'][5] = 'FAILED'
# in the failing world the oldest sealed find is the Tribune's of 10 February 1876: outside line 5's two months, and its joiner and word
# are "and" and "heart", so lines 7 and 8 HOLD there; line 6 fails because the Tribune's page is outside its span
worlds['fail'][7] = 'HELD'; worlds['fail'][8] = 'HELD'
# ---- no line has a verdict
d = S + 'void/'; put(d, 'winter-all', winter({'year': [(1885, (6, 2, 0)), (1920, (5, 1, 0)), (1970, (3, 1, 0)), (2005, (2, 2, 0))], 'day': (2, 1, 0)}))
tsv(d, [('B', '1875-11-01', 'a widened find', 'widened', 'but', 'soul', 'no', 'no')]); open(d + 'listB-status.txt', 'w').write('errors on two days\n')
french(d, [FR('f1', None, ''), FR('f2', None, ''), FR('f3', None, '')], [FR('f4', 1902, '')], [])
put(d, 'heart', [], 0); put(d, 'soul', [], 0); put(d, 'forest1', [], 2); put(d, 'forest2', [], 1); put(d, 'forest3', [], 0)
worlds['void'] = {n: 'NO VERDICT' for n in range(1, 13)}
# ---- only the first file is there: only lines 1 to 4 may be printed
d = S + 'first-only/'; put(d, 'winter-all', winter({'year': [(1885, (21, 2, 2)), (1920, (4, 16, 0)), (1970, (1, 11, 0)), (2005, (0, 12, 0))], 'day': (19, 1, 2)}))
worlds['first-only'] = {n: 'HELD' for n in range(1, 5)}
# ---- only the file of finds is there, and its oldest sealed find has "but" and "soul": lines 5 to 8 all fail, and no other is printed
d = S + 'finds-only/'; os.makedirs(d, exist_ok=True); tsv(d, [('B', '1876-03-18', 'a paper', 'sealed', 'but', 'soul', 'no', 'no'), ('A', '1877-01-06', 'a weekly', 'sealed', 'and', 'heart', 'no', 'no')])
worlds['finds-only'] = {5: 'FAILED', 6: 'FAILED', 7: 'FAILED', 8: 'FAILED'}
good = 0
for w, want in worlds.items():
    out = subprocess.run([sys.executable, '-I', HERE + 'score1.py', S + w], capture_output=True, text=True); got = {}
    for l in out.stdout.split('\n'):
        if l.startswith('LINE'): got[int(l[4:7])] = l.split('): ')[1].split('|')[0].strip()
    ok = got == want; good += ok
    print('%-10s %s: %d lines printed; %s' % (w, 'as expected' if ok else 'NOT AS EXPECTED', len(got), '' if ok else 'differences: ' + '; '.join('line %d wanted %s got %s' % (n, want.get(n), got.get(n)) for n in sorted(set(want) | set(got)) if want.get(n) != got.get(n)) + ' ' + out.stderr[-300:]))
print('RULER: %d worlds; %d as expected' % (len(worlds), good)); sys.exit(0 if good == len(worlds) else 1)
