"""looks.py DATADIR -- the UNSEALED looks of this study, made after sheets 1 and 2 were scored, read again from the kept files (no request
is made).  Each prints what the file itself says, in the machine's reading, with its slips.
 (a) the oldest print that sheet 1 found (The New Orleans Democrat, Supplement, 16 January 1876): its heading, its date line, the passage;
 (b) the other pages of 1876 that sheet 1's list B found, by date, with their first words before the passage;
 (c) Arsène Houssaye, Des destinées de l'âme (1879): the French passage and what stands before it;
 (d) Revue Spirite, the volume of 1876: where it says it took the article from, and the French line;
 (e) Études religieuses, the scan whose record says 1872: its own title page;
 (f) the pages of the New-York Tribune that sheet 2 read: the headings and date lines of Houssaye's letters."""
import csv, glob, json, re, sys
D = sys.argv[1].rstrip('/') + '/'
def page(f):
    raw = open(f, encoding='utf-8', errors='replace').read()
    try:
        m = re.findall(r'"full_text": "((?:[^"\\]|\\.)*)"', json.dumps(json.loads(raw))); s = ' '.join(json.loads('"%s"' % x) for x in m) if m else raw
    except Exception: s = re.sub(r'<[^>]+>', ' ', raw)
    return re.sub(r'\s+', ' ', s)
def flat(f): return re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', open(f, encoding='utf-8', errors='replace').read()))
def key(a): return D + 'loc-pages/' + re.sub(r'[^A-Za-z0-9]', '_', a)[-60:] + '.words'
print('(a) The New Orleans Democrat (Supplement), 16 January 1876, page image 5, in the Library of Congress\'s reading:')
s = page(key('https://www.loc.gov/resource/sn88064616/1876-01-16/ed-1/?sp=5')); h = s.find('VIOTOll HUGO'); h = h if h > 0 else s.lower().find('immortality'); k = re.search(r'(?i)winter.{0,40}my head', s).start()
print('    its head: ...%s...' % s[max(0, h - 30):h + 330]); print('    the passage: ...%s...' % s[k - 420:k + 330])
print('FIG neworleans_head_before %d' % (k - h))
print('(b) the pages that list B found, by date (found.tsv), with the words just before the passage where the page is kept:')
rows = [r for r in csv.DictReader(open(D + 'found.tsv', encoding='utf-8'), delimiter='\t') if r['list'] == 'B']
for r in rows:
    f = key(r['where']); s = page(f) if glob.glob(f) else ''; m = re.search(r'(?i)winter\W+is\W+on\W+my\W+head|immortal symphonies', s)
    print('    %s | %s | joiner %s, word %s | %s' % (r['date'], r['where'][-40:], r['joiner'], r['word'], ('...' + s[max(0, m.start() - 170):m.start() + 80] + '...') if m else 'NOT the passage by the strict rule (what the sealed rule let in: ...%s...)' % (s[max(0, re.search(r'(?i)winter.{0,60}my head', s).start() - 60):re.search(r'(?i)winter.{0,60}my head', s).start() + 110] if re.search(r'(?i)winter.{0,60}my head', s) else '')))
true = [r for r in rows if page(key(r['where'])) and re.search(r'(?i)winter\W+is\W+on\W+my\W+head|immortal symphonies', page(key(r['where'])))]
print('FIG listB_pages %d\nFIG listB_true %d\nFIG listB_oldest_true %s' % (len(rows), len(true), min(r['date'] for r in true)))
print('(c) Houssaye, Des destinées de l\'âme (the scan\'s own head: %s):' % flat(D + 'archive-des-destinees-de-lame-___-houssaye-arsene-bpt-6k-3125380/text.txt')[11:130])
h = flat(D + 'archive-des-destinees-de-lame-___-houssaye-arsene-bpt-6k-3125380/text.txt'); i = h.find('hiver est sur ma t'); d = h.rfind('Nous dinions hier chez Victor Hugo', 0, i)
print('    ...%s...' % h[d:d + 260]); print('    ...%s...' % h[i - 330:i + 330]); print('FIG houssaye_dinner_before %d' % (i - d))
print('(d) Revue Spirite, the file RevueSpirite1876 of the scan Spirite_381:')
e = flat(D + 'archive-Spirite_381/text.txt'); k = re.search(r'printemps [eé]ternel est dans mon', e).start(); a = e.rfind('Victor Hugo et', 0, k)
print('    ...%s...' % e[a:a + 330]); print('    ...%s...' % e[k - 60:k + 150]); print('    other places of the volume with the words "printemps eternel": %d' % (len(re.findall(r'printemps [eé]ternel', e)) - 1))
for m in list(re.finditer(r'mais le printemps [eé]ternel', e))[:2]: print('    with "mais": ...%s...' % e[max(0, m.start() - 600):m.start() + 120])
print('(e) Études religieuses, scan etudesreligieus03jesugoog (record: 1872): its title page as the machine reads it:')
t = flat(D + 'archive-etudesreligieus03jesugoog/text.txt'); m = re.search(r'ETUDES RELIGIEUSES PHILOSOPHIQUES, HISTORIQUES', t); print('    ...%s...' % t[m.start():m.start() + 230])
print('(f) the New-York Tribune pages read for sheet 2: Houssaye\'s letters, by the page\'s date:')
for f in sorted(glob.glob(D + 'loc-pages/*sn83030214_187*.words')):
    s = page(f); date = re.search(r'sn83030214_(\d{4})_(\d\d)_(\d\d)_ed_1__sp_(\d)', f).groups()
    for m in re.finditer(r'LETTER FROM ARSENE HOUSSAYE', s):
        dl = re.search(r'(Paris|Panis|PARIS)[,.]? ([A-Z][a-z]{2,4}[,.]? ?\d{1,2})', s[m.start():m.start() + 700]); print('    %s-%s-%s page %s | %s | date line: %s' % (date + (s[m.start() + 28:m.start() + 150], dl.group(0) if dl else 'not read')))
