"""ask.py DATADIR NAME PHRASE -- one exact phrase asked of the Internet Archive's search inside scanned texts, every page of the answer (400 hits
a page; three seconds between requests; a page already kept is not asked again).  Prints the total, how many came, and the oldest forty with
the words shown.  Nothing is sent but the phrase.  Strangers' addresses in the words shown are struck out of what is printed."""
import json, os, re, subprocess, sys, time, urllib.parse
D, NAME, PHRASE = sys.argv[1], sys.argv[2], sys.argv[3]; os.makedirs(D, exist_ok=True); hits = []; page = 1
while True:
    f = os.path.join(D, '%s-p%d.json' % (NAME, page))
    if not os.path.exists(f):
        u = 'https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=' + urllib.parse.quote('"%s"' % PHRASE) + '&hits_per_page=400&page=%d' % page
        subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '120', '-o', f, u], check=True); time.sleep(3)
    b = json.load(open(f, encoding='utf-8'))['response']['body']['hits']; got = b.get('hits', []); hits += got; total = b.get('total')
    if not got or len(hits) >= total or page >= 6: break
    page += 1
rows = []
for h in hits:
    f = h.get('fields', {}); t = ' '.join(sum(h.get('highlight', {}).values(), [])); t = re.sub(r'[\w.+-]+@[\w-]+\.[\w.]+', '[an address]', re.sub(r'\s+', ' ', re.sub(r'\{\{\{|\}\}\}', '', t)))
    y = str(f.get('date') or f.get('year') or '')[:10]; rows.append((y, str(f.get('identifier')), re.sub(r'\s+', ' ', str(f.get('title')))[:46], t[:210]))
print('"%s": %s places in all, %d given in %d pages; with a date or year: %d' % (PHRASE, total, len(hits), page, sum(1 for r in rows if r[0])))
for r in sorted(r for r in rows if r[0])[:40]: print(' | '.join(r))
