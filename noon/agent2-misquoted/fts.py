"""fts.py QUERY OUT.json [N] -- one query of the Internet Archive's search inside scanned books; prints year, identifier, title and the
matching words, oldest first.  The query goes out as it is given; nothing else is sent."""
import sys, json, re, subprocess, urllib.parse
q = sys.argv[1]; out = sys.argv[2]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 60
url = 'https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=' + urllib.parse.quote(q) + '&hits_per_page=%d' % n
subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '90', '-o', out, url], check=True)
j = json.load(open(out)); body = j.get('response', {}).get('body', {}).get('hits', {}); hits = body.get('hits', [])
print('%d hits shown; total %s' % (len(hits), body.get('total')))
rows = []
for h in hits:
    f = h.get('fields', {}); hl = h.get('highlight', {}); txt = ' '.join(sum(hl.values(), [])) if isinstance(hl, dict) else ''
    rows.append((str(f.get('year') or f.get('date') or '')[:4], str(f.get('identifier'))[:44], str(f.get('title'))[:50], re.sub(r'\s+', ' ', re.sub(r'\{\{\{|\}\}\}', '', txt))[:190]))
for r in sorted(rows): print(' | '.join(r))
