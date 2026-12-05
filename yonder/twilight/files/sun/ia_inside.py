"""agent3, 5 Dec 2026.  Asks the Internet Archive's search-inside service on which leaves of a scanned book some
words stand.  One request a call, a plain client name; the answer is saved in the item's folder under BOOKSDIR.
usage: ia_inside.py BOOKSDIR ID SERVER DIR "words" """
import sys, os, json, urllib.parse, urllib.request
root, ID, server, d, q = sys.argv[1:6]; url = 'https://%s/fulltext/inside.php?item_id=%s&doc=%s&path=%s&q=%s' % (server, ID, ID, d, urllib.parse.quote('"%s"' % q))
t = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'}), timeout=120).read().decode('utf-8', 'replace'); t = t[t.index('{'):]
os.makedirs(os.path.join(root, ID), exist_ok=True); open(os.path.join(root, ID, 'inside-' + ''.join(c if c.isalnum() else '_' for c in q)[:40] + '.json'), 'w').write(t); r = json.loads(t)
for m in r.get('matches', []): print('  page', [p.get('page') for p in m.get('par', [])], '|', ' '.join(m.get('text', '').replace('{{{', '').replace('}}}', '').split())[:160])
print('matches: %d' % len(r.get('matches', [])))
