"""gather.py OUTDIR -- the hit lists of the Internet Archive's search inside scanned texts for pieces of Lincoln's sentence, every page of
every list, kept as the service sent them (OUTDIR/NAME-pK.json).  One request every three seconds; the queries go out as written below and
nothing else is sent.  It prints the number of hits of each list and nothing about what they say."""
import sys, os, json, time, subprocess, urllib.parse
out = sys.argv[1]
QUERIES = [
    ('fall-long', '"may fall in the struggle ought not to deter us"'),
    ('fail-long', '"may fail in the struggle ought not to deter us"'),
    ('site-free', '"in the struggle ought not to deter us from the support of a cause"'),
    ('no-to', '"in the struggle ought not deter us from the support"'),
    ('second-half', '"ought not to deter us from the support of a cause"'),
    ('widest', '"deter us from the support of a cause"'),
    ('first-fall', '"probability that we may fall in the struggle"'),
    ('first-fail', '"probability that we may fail in the struggle"'),
    ('short-fall', '"that we may fall in the struggle"'),
    ('short-fail', '"that we may fail in the struggle"'),
]
PER = 400
for name, q in QUERIES:
    page = 1; total = None; got = 0
    while True:
        path = os.path.join(out, '%s-p%d.json' % (name, page))
        if not os.path.exists(path):
            url = 'https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=' + urllib.parse.quote(q) + '&hits_per_page=%d&page=%d' % (PER, page)
            subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '120', '-o', path + '.part', url], check=True); time.sleep(3)
            try: json.load(open(path + '.part', encoding='utf-8')); os.rename(path + '.part', path)
            except Exception: print('%-12s page %d: no JSON came; stopped' % (name, page)); break
        h = json.load(open(path, encoding='utf-8')).get('response', {}).get('body', {}).get('hits', {})
        total = h.get('total'); got += len(h.get('hits', []))
        if not h.get('hits') or got >= (total or 0): break
        page += 1
    print('%-12s %s: %s hits in the service\'s count, %d fetched on %d pages' % (name, q, total, got, page))
