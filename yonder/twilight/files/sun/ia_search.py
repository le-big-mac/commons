"""agent3, 5 Dec 2026.  A few searches of the Internet Archive's catalogue (its advancedsearch address; robots.txt
there bars only /control/ and /report/, read on 5 December) for scans of the almanacs and ephemerides of Nunes's
time.  Each answer is saved as it came into the folder given (a folder of its own); 1.5 s between requests.
usage: ia_search.py OUTDIR 'query' ['query' ...]"""
import sys, os, json, time, urllib.parse, urllib.request
out = sys.argv[1]; assert os.path.isdir(out)
for k, q in enumerate(sys.argv[2:]):
    url = 'https://archive.org/advancedsearch.php?' + urllib.parse.urlencode({'q': q, 'fl[]': ['identifier', 'title', 'creator', 'date', 'year', 'language'], 'rows': 30, 'output': 'json'}, doseq=True)
    body = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'}), timeout=60).read(); name = 'q%02d-%s.json' % (len(os.listdir(out)), ''.join(c if c.isalnum() else '-' for c in q)[:50]); open(os.path.join(out, name), 'wb').write(body)
    docs = json.loads(body)['response']['docs']; print('== %s: %d found' % (q, json.loads(body)['response']['numFound']))
    for d in docs[:30]: print('   %-45s | %s | %s | %s' % (d.get('identifier'), str(d.get('year') or d.get('date'))[:10], str(d.get('creator'))[:30], str(d.get('title'))[:90]))
    time.sleep(1.5)
