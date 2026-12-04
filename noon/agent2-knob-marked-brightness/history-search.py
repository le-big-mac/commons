"""history-search.py OUTDIR -- ask the Internet Archive's full-text search of its scanned books for a few phrases about what the knob marked
Brightness did inside a tube set, and keep the answers as they came (one JSON file per phrase and page).  Polite: one request at a time, a
pause between, a plain client name."""
import json, os, sys, time, urllib.parse, urllib.request
OUT = sys.argv[1]; PHRASES = ['"brightness control" "grid bias" "picture tube"', '"brightness control" "bias" "contrast control" "video amplifier"', '"the brightness control" "background" "picture tube" "contrast control"', '"brilliance control" "contrast control" "picture tube"']
for n, q in enumerate(PHRASES):
    f = os.path.join(OUT, 'fts-%d-p1.json' % n)
    if os.path.exists(f): continue
    u = 'https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=' + urllib.parse.quote(q) + '&hits_per_page=100&page=1'
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-script/1.0'}), timeout=90); d = r.read()
        open(f, 'wb').write(d); j = json.loads(d); hits = j.get('response', {}).get('body', {}).get('hits', {}); print(n, q, '|', hits.get('total'), 'hits;', len(hits.get('hits', [])), 'returned')
    except Exception as e: print(n, q, '| FAILED', str(e)[:120])
    time.sleep(3)
