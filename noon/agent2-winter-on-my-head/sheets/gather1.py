"""gather1.py DATADIR [A|B|all] -- the sealed askings of sheet 1, run AFTER the sheet's fingerprint stands on the board.
LIST A (the Internet Archive's search inside scans; every page of each answer, 400 hits a page, 3 s between requests; an answer already
kept is not asked again): the English askings, the French ones, heart and soul, the three for the longer passage; the years of French
scans without one, from their records.  LIST B (the Library of Congress's old newspapers, 1870-01-01 to 1877-12-31; 45 s after each
asking, 20 s after each page; one retry after 60 s on an answer that is not data, then the list is left for the day): four askings;
every page that an asking names is read (its own words, as the Library reads them) and counts only if "winter" stands within 60
characters before "my head" or the page holds "immortal symphonies".  Writes found.tsv (the day-dated English prints before 1880, both
lists), listB-status.txt, french-years.tsv, and prints what it found.  Nothing is sent but the phrase, the span of days and a page's
address."""
import csv, datetime, glob, json, os, re, subprocess, sys, time, urllib.parse
D = sys.argv[1].rstrip('/') + '/'; WHAT = sys.argv[2] if len(sys.argv) > 2 else 'all'; FTS = D + 'archive-fts/'; os.makedirs(FTS, exist_ok=True)
UA = 'research-script/1.0'
A_ENGLISH = [('winter-all', 'winter is on my head'), ('upon', 'winter is upon my head'), ('heart', 'eternal spring is in my heart'), ('soul', 'eternal spring is in my soul'),
             ('symphonies', 'immortal symphonies of the worlds'), ('resultant1', 'resultant of bodily powers'), ('resultant2', 'resultant of the bodily powers')]
A_OTHER = [('hiver', "l'hiver est sur ma tête"), ('printemps', 'printemps éternel est dans mon'), ('forest1', 'like a forest which has been more than once cut down'), ('forest2', 'like a forest once cut down'), ('forest3', 'forest which has been more than once cut down')]
B_ASK = [('winter', 'winter is on my head'), ('symphonies', 'immortal symphonies'), ('resultant', 'resultant of bodily powers'), ('heart', 'eternal spring is in my heart')]
def curl(u, f, pause): subprocess.run(['curl', '-s', '-L', '--compressed', '-A', UA, '--max-time', '180', '-o', f, u]); time.sleep(pause)
def ask_a(name, phrase):
    hits = []; page = 1; total = None
    while True:
        f = FTS + '%s-p%d.json' % (name, page)
        if not os.path.exists(f): curl('https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=' + urllib.parse.quote('"%s"' % phrase) + '&hits_per_page=400&page=%d' % page, f, 3)
        b = json.load(open(f, encoding='utf-8'))['response']['body']['hits']; got = b.get('hits', []); hits += got; total = b.get('total')
        if not got or len(hits) >= total or page >= 6: break
        page += 1
    return total, hits
def shown(h): return re.sub(r'[\w.+-]+@[\w-]+\.[\w.]+', '[an address]', re.sub(r'\s+', ' ', re.sub(r'\{\{\{|\}\}\}', '', ' '.join(sum((h.get('highlight') or {}).values(), [])))))
def day(f):
    d = str(f.get('date') or '')[:10]; m = re.fullmatch(r'(\d{4})-(\d\d)-(\d\d)', d)
    if m and (m.group(2), m.group(3)) != ('01', '01'): return d
    m = re.search(r'(?<!\d)(1[6-9]\d\d|20[0-2]\d)[-_.](0[1-9]|1[0-2])[-_.]([0-2]\d|3[01])(?!\d)', str(f.get('identifier')) + ' ' + str(f.get('file_basename') or ''))
    return '%s-%s-%s' % m.groups() if m else ''
def joiner(t):
    m = re.search(r'(?i)\bmy\s+head\W+([A-Za-z]+)', t)
    if not m: return 'unread'
    w = m.group(1).lower(); return w if w in ('and', 'but') else 'other'
def word(t):
    m = re.search(r'(?i)spring\W+(?:is\W+)?in\W+my\W+([A-Za-z]+)', t)
    if not m: return 'unread'
    w = m.group(1).lower(); return w if w in ('heart', 'soul') else 'other'
rows = []
if WHAT in ('A', 'all'):
    for name, phrase in A_ENGLISH + A_OTHER:
        total, hits = ask_a(name, phrase); old = sorted((day(h['fields']), h) for h in hits if day(h['fields']) and day(h['fields']) < '1880-01-01')
        print('A | "%s": %s places, %d given; day-dated before 1880: %d' % (phrase, total, len(hits), len(old)))
        if (name, phrase) in A_ENGLISH:
            for d, h in old:
                t = shown(h); rows.append(('A', d, str(h['fields'].get('identifier')), 'sealed', joiner(t), word(t), 'no', 'no')); print('      %s | %s | %s' % (d, str(h['fields'].get('identifier'))[:60], t[:150]))
    # the years of the French scans that the search gives none for: from their records
    fr = {}
    for name in ('hiver', 'printemps'):
        for f in sorted(glob.glob(FTS + name + '-p*.json')):
            for h in json.load(open(f, encoding='utf-8'))['response']['body']['hits']['hits']: fr.setdefault(str(h['fields'].get('identifier')), []).append(h['fields'])
    os.makedirs(D + 'archive-meta', exist_ok=True); out = []
    for i, fs in sorted(fr.items()):
        if any(re.fullmatch(r'\d{4}', str(f.get('date') or f.get('year') or '')[:4]) for f in fs): continue
        mf = D + 'archive-meta/%s.json' % re.sub(r'[^A-Za-z0-9._-]', '_', i)
        if not os.path.exists(mf): curl('https://archive.org/metadata/%s/metadata' % urllib.parse.quote(i), mf, 3)
        try: md = json.load(open(mf, encoding='utf-8')).get('result', {})
        except Exception: md = {}
        y = re.search(r'(1[5-9]\d\d|20[0-2]\d)', str(md.get('date') or md.get('year') or '')); out.append((i, y.group(1) if y else '', str(md.get('title'))[:70])); print('   French scan without a year: %s | record: %s | %s' % (i, y.group(1) if y else 'none', str(md.get('title'))[:70]))
    open(D + 'french-years.tsv', 'w', encoding='utf-8').write(''.join('%s\t%s\t%s\n' % x for x in out))
if WHAT in ('B', 'all'):
    L = D + 'loc/'; P = D + 'loc-pages/'; os.makedirs(L, exist_ok=True); os.makedirs(P, exist_ok=True); status = 'answered'; pages = {}
    for name, phrase in B_ASK:
        f = L + 'sealed-%s.json' % name; u = 'https://www.loc.gov/collections/chronicling-america/?dl=page&ops=PHRASE&qs=' + urllib.parse.quote_plus(phrase) + '&searchType=advanced&fo=json&c=80&sp=1&at=pagination,search,results&start_date=1870-01-01&end_date=1877-12-31'
        d = None
        for attempt in (1, 2):
            if not os.path.exists(f): curl(u, f, 45)
            try: d = json.load(open(f, encoding='utf-8')); break
            except Exception: os.remove(f); d = None; time.sleep(60)
        if d is None: status = 'errors on ' + datetime.datetime.utcnow().strftime('%Y-%m-%d'); print('B | "%s": no data in two tries; the list is left for today' % phrase); break
        rs = d.get('results', []); print('B | "%s": %s pages in all, %d given' % (phrase, (d.get('pagination') or {}).get('of'), len(rs)))
        for r in rs: pages.setdefault(str(r.get('id')).replace('http://', 'https://'), (str(r.get('date'))[:10], str(r.get('title'))[:90]))
    for n, (a, (date, title)) in enumerate(sorted(pages.items(), key=lambda kv: kv[1][0])[:30], 1):
        key = re.sub(r'[^A-Za-z0-9]', '_', a)[-60:]; j = P + key + '.json'; w = P + key + '.words'
        if not os.path.exists(w):
            if not os.path.exists(j): curl(a + ('&' if '?' in a else '?') + 'fo=json', j, 20)
            try: pj = json.load(open(j, encoding='utf-8'))
            except Exception: os.remove(j); status = 'errors on ' + datetime.datetime.utcnow().strftime('%Y-%m-%d'); print('   %s | %s | the page gave no data; the list is left for today' % (date, title)); break
            ft = (pj.get('resource') or {}).get('fulltext_file') or (pj.get('page') or [{}])[0].get('fulltext_file')
            if not ft: print('   %s | %s | no words named for the page' % (date, title)); continue
            curl(ft, w, 20)
        raw = open(w, encoding='utf-8', errors='replace').read()
        try:
            m = re.findall(r'"full_text": "((?:[^"\\]|\\.)*)"', json.dumps(json.loads(raw))); s = ' '.join(json.loads('"%s"' % x) for x in m) if m else raw
        except Exception: s = re.sub(r'<[^>]+>', ' ', raw)
        s = re.sub(r'\s+', ' ', s); k = re.search(r'(?i)winter.{0,60}my head', s); k2 = s.lower().find('immortal symphonies'); pos = k.start() if k else k2
        if pos < 0: print('   %s | %s | NOT the passage (the search is loose)' % (date, title)); continue
        near = s[max(0, pos - 6000):pos + 6000]; t = s[max(0, pos - 100):pos + 500]
        rows.append(('B', date, a, 'sealed', joiner(t), word(t), 'yes' if 'tribune' in title.lower() and 'new' in title.lower() and 'york' in title.lower() else 'no', 'yes' if re.search(r'(?i)houssaye', near) else 'no'))
        print('   %s | %s | the passage: ...%s...' % (date, title, t[60:330]))
    open(D + 'listB-status.txt', 'w', encoding='utf-8').write(status + '\n'); print('list B: ' + status)
old = []
if os.path.exists(D + 'found.tsv'): old = [tuple(r) for r in csv.reader(open(D + 'found.tsv', encoding='utf-8'), delimiter='\t')][1:]
keep = [r for r in old if (WHAT == 'A' and r[0] == 'B') or (WHAT == 'B' and r[0] == 'A')]; allrows = sorted(set(keep + rows), key=lambda r: (r[1], r[0], r[2]))
open(D + 'found.tsv', 'w', encoding='utf-8').write('list\tdate\twhere\thow\tjoiner\tword\ttribune\thoussaye\n' + ''.join('\t'.join(r) + '\n' for r in allrows))
print('found.tsv: %d rows; the oldest: %s' % (len(allrows), ' | '.join(allrows[0][:6]) if allrows else 'none'))
