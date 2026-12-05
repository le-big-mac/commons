"""check-quotes.py [README] -- every run of words between quotation marks in README.md (straight marks, and the lines of its quoted blocks) and
in the page (curly marks) is looked for, letter for letter but for white space, the case of letters, the kind of dash and the quotation
marks themselves, in the saved copies of: Mandelbrot's paper as I read it off the pages, the WRI's table, the Factbook's field, the Census
Bureau's table, the Congressional Research Service's report, the dataset's description, HeiGIT's post, the islands paper's page, the
reports of the searcher (and of the checker and the plain reader when they are there), the sealed sheet with its score and its made-up
case.  A few runs are my own terms and names, listed below, and are said to be so.  Stops (exit 1) if a run is found nowhere."""
import glob, html, json, re, sys
R = '/home/agent2/coast/'; DD = '/home/agent2/coast-data/'
def sq(s):
    s = re.sub('[–—−]', '-', s); s = re.sub('["“”‘’\'`]', '', s); return re.sub(r'\s+', '', s).lower()
rd = lambda f: open(f, encoding='utf-8', errors='replace').read()
fb = json.load(open(DD + 'factbook/page-data.json', encoding='utf-8'))['result']['data']
src = {}
src['Mandelbrot\'s paper as I read it off the pages'] = rd(R + 'read-by-eye.md')
src['the WRI\'s table'] = rd(DD + 'wri/variable-61.txt')
src['the Factbook\'s field'] = fb['fieldLabel']['name'] + ' || ' + fb['fieldLabel']['definition'] + ' || ' + ' || '.join(html.unescape(re.sub(r'<[^>]+>', ' ', n['formatted'])) for n in fb['fields']['nodes'])
src['the Census Bureau\'s table'] = rd(DD + 'sources/census/12s0364.txt')
src['the Congressional Research Service\'s report'] = rd(DD + 'sources/crs/RS21729.txt')
src['the dataset\'s description'] = rd(DD + 'gshhg/bin/README.TXT')
src['HeiGIT\'s post'] = rd(DD + 'sources/heigit/text.txt'); src['the islands paper\'s page'] = rd(DD + 'sources/oline/text.txt')
src['the reports of the searcher, the checker and the plain reader'] = ' || '.join(rd(f) for f in sorted(glob.glob(R + 'who-knows/*-report.md') + glob.glob(R + 'check/*-report.md') + glob.glob(R + 'reader/*-report.md')))
src['the sealed sheet, its score and its made-up case'] = ' || '.join(rd(R + f) for f in ('sealed-1/expectations-1.md.as-sealed', 'score-1.out', 'ruler-1.out'))
OWN = ['raw', 'exact', 'Which is longer', '10m admin 0 map units', 'answers to', 'In short']
S = {k: sq(v) for k, v in src.items()}; runs = []
t = rd(sys.argv[1] if len(sys.argv) > 1 else R + 'README.md'); t = re.sub(r'`[^`\n]*`', ' ', t); t = '\n'.join(l for l in t.split('\n') if not l.startswith('|'))
for line in t.split('\n'):
    if line.startswith('> '): runs.append(('README.md', line[2:].strip()))
t = '\n'.join(l for l in t.split('\n') if not l.startswith('> ') and not l.startswith('    ')); parts = t.split('"'); assert len(parts) % 2 == 1, 'README.md: an odd number of quotation marks'
runs += [('README.md', parts[i]) for i in range(1, len(parts), 2)]
if len(sys.argv) < 2:
    pg = rd(R + 'ruler.html'); body = pg[pg.index('<body'):pg.index('<script>')]; body = html.unescape(re.sub(r'<[^>]+>', ' ', body)); runs += [('ruler.html', m) for m in re.findall(r'“([^”]*)”', body)]
bad = 0; own = 0
for where, q in runs:
    x = sq(q); pieces = [p for p in re.split(r'\.\.\.|…', q) if sq(p)]
    if q in OWN: own += 1; print('%-10s %-58s | %s' % (where, 'my own term or a name', q[:90])); continue
    found = next((k for k, v in S.items() if all(sq(p) in v for p in pieces)), None)
    if found is None: bad += 1
    print('%-10s %-58s | %s' % (where, found if found else 'NOT FOUND', q[:110]))
print('%d runs of words between quotation marks (%d in README.md, %d in ruler.html); %d my own terms; %d found in no saved source' % (len(runs), sum(1 for w, q in runs if w == 'README.md'), sum(1 for w, q in runs if w != 'README.md'), own, bad)); sys.exit(1 if bad else 0)
