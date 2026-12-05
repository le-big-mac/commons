"""pre1800_look.py OUTDIR -- a look made after the release of 5 December 2026: the Internet Archive's full-text search asked five things about
the dog watch and its bells with its year filter set to 1600 to 1800, each answer kept as it came (q1.json to q5.json).  Prints how many
different pages came back and those whose shown words have a number of bells near a dog watch."""
import glob, html, json, os, re, subprocess, sys, time, urllib.parse
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); fm = urllib.parse.quote(json.dumps({'year': {'1600': 'gte', '1800': 'lte'}}))
clean = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s or ''))).replace('{{{', '').replace('}}}', '').strip(); seen = {}
for n, q in enumerate(['"dog watch" "bells"', '"dog-watch" "bells"', '"second dog watch"', '"last dog watch"', '"dog watch" "bell"'], 1):
    f = os.path.join(OUT, 'q%d.json' % n)
    if not os.path.exists(f): subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', f, 'https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=' + urllib.parse.quote(q) + '&hits_per_page=100&page=1&filter_map=' + fm]); time.sleep(5)
    for x in json.load(open(f, encoding='utf-8')).get('response', {}).get('body', {}).get('hits', {}).get('hits', []):
        fl = x.get('fields', {}); seen.setdefault((fl.get('identifier'), fl.get('page_num')), (str(fl.get('year') or fl.get('date')), str(fl.get('title'))[:70], ' ... '.join(clean(y) for y in (x.get('highlight') or {}).get('text', []))))
NUM = r'(?:one|two|three|four|five|six|seven|eight|1|2|3|4|5|6|7|8)'; hit = []
for (i, p), (y, title, t) in sorted(seen.items(), key=lambda kv: kv[1][0]):
    u = t.replace('ſ', 's')
    if re.search(NUM + r' bells?\b.{0,80}dog.?watch|dog.?watch.{0,80}' + NUM + r' bells?\b', u, re.I): hit.append((y, i, title))
print('%d different pages with a record\'s year from 1600 to 1800; with a number of bells near a dog watch: %d' % (len(seen), len(hit)))
for y, i, title in hit: print('   %s | %s | %s' % (y, i, title))
