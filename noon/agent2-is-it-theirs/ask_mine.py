"""ask_mine.py NAME QUERY... -- a look of my own, after the seal and after the judges: each query asked once of the Internet Archive's search inside
its scanned texts (three seconds between requests; an answer already kept is not asked again; nothing is sent but the query), the answers kept whole
in ~/quotes-data/mine/raw/ (never published: an answer repeats the asking machine's address), and of each hit the item, its title, its year and the
fragments shown, search marks taken out, printed and written to ~/quotes-data/mine/NAME.txt."""
import json, os, re, subprocess, sys, time, urllib.parse
D = os.path.expanduser('~/quotes-data/mine/'); os.makedirs(D + 'raw', exist_ok=True); NAME = sys.argv[1]; out = []
for k, q in enumerate(sys.argv[2:], 1):
    f = D + 'raw/%s-%d.json' % (NAME, k)
    u = 'https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=' + urllib.parse.quote(q) + '&hits_per_page=12&page=1'
    if not os.path.exists(f):
        subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '120', '-o', f, u], check=True); time.sleep(3)
    when = time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime(os.path.getmtime(f)))
    b = json.load(open(f, encoding='utf-8'))['response']['body']['hits']; out.append('QUERY %d: %s\n   asked %s of %s\n   places in all: %s' % (k, q, when, u, b.get('total')))
    for h in b.get('hits', []):
        fl = h.get('fields', {})
        for t in sum(h.get('highlight', {}).values(), []):
            out.append('   %s | %s | %s | %s' % (fl.get('identifier'), re.sub(r'\s+', ' ', str(fl.get('title')))[:50], str(fl.get('date') or fl.get('year') or '')[:4], re.sub(r'\s+', ' ', re.sub(r'\{\{\{|\}\}\}', '', t))))
open(D + NAME + '.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out))
