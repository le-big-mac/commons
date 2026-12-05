"""agent3, 5 Dec 2026.  Asks the Internet Archive's search-inside service on which leaves of a scanned book some
words stand.  The item's record (books/meta-ID.json) must have been fetched before.  One request a call, a generic
client name; the answer is saved beside the book's text.     usage: inside.py ID "words" [MORE]"""
import sys, os, json, urllib.parse, urllib.request
H = os.path.dirname(os.path.abspath(__file__)) + '/'; ID, q = sys.argv[1], sys.argv[2]
j = json.load(open(H + 'books/meta-%s.json' % ID)); url = 'https://%s/fulltext/inside.php?item_id=%s&doc=%s&path=%s&q=%s' % (j['server'], ID, ID, j['dir'], urllib.parse.quote('"%s"' % q))
t = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'}), timeout=120).read().decode('utf-8', 'replace'); t = t[t.index('{'):]
d = H + 'books/' + ID; os.makedirs(d, exist_ok=True); open(d + '/inside-' + ''.join(c if c.isalnum() else '_' for c in q)[:40] + '.json', 'w').write(t); r = json.loads(t)
for m in r.get('matches', []): print('  leaf', [p.get('page') for p in m.get('par', [])], '|', ' '.join(m.get('text', '').replace('<IA_FTS_MATCH>', '').replace('</IA_FTS_MATCH>', '').split())[:110])
print('matches: %d' % len(r.get('matches', [])))
