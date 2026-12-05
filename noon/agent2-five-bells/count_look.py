"""count_look.py OUTDIR -- a side look (not part of the study "Five bells"): how do scanned books and magazines count the second (or last) dog
watch, straight on (five, six, seven bells) or begun again (one, two, three)?  Twelve askings of the Archive's full-text search, each kept
as it came; a hit counts when its shown words have the number of bells within 40 characters before "in/of the second/last dog watch".
Prints the hits by decade of the record's year."""
import collections, html, json, os, re, subprocess, sys, time, urllib.parse
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); NUMS = ['one bell', 'two bells', 'three bells', 'five bells', 'six bells', 'seven bells']
clean = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s or ''))).replace('{{{', '').replace('}}}', '').strip(); got = {}
for num in NUMS:
    for dog in ('second dog watch', 'last dog watch'):
        for page in (1, 2, 3):
            f = os.path.join(OUT, '%s-%s-p%d.json' % (num.replace(' ', '_'), dog.split()[0], page)); q = '"%s" "%s"' % (num, dog)
            u = 'https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=' + urllib.parse.quote(q) + '&hits_per_page=100&page=%d' % page
            if not os.path.exists(f): subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', f, u]); time.sleep(5)
            try: h = json.load(open(f, encoding='utf-8')).get('response', {}).get('body', {}).get('hits', {})
            except Exception: print('no answer |', q, page, flush=True); break
            hs = h.get('hits', []); 
            if page == 1: print('%s | %s hits in all' % (q, h.get('total')), flush=True)
            for x in hs:
                fl = x.get('fields', {}); t = ' ... '.join(clean(y) for y in (x.get('highlight') or {}).get('text', []))
                if re.search(re.escape(num) + r'.{0,40}(?:in|of) the (?:second|last|latter) dog.?watch', t, re.I): got.setdefault((num, fl.get('identifier')), (str(fl.get('year') or str(fl.get('date') or '')[:4] or '????')[:4], str(fl.get('title'))[:60], t))
            if len(hs) < 100: break
dec = collections.defaultdict(lambda: collections.Counter())
for (num, i), (y, title, t) in got.items(): dec[(y[:3] + '0s') if y.isdigit() else 'none'][num] += 1
print('\ntexts whose shown words have "<number> ... in/of the second/last dog watch", by the decade of the record\'s year:')
print('%-8s' % 'decade' + ''.join('%13s' % n for n in NUMS))
for d in sorted(dec): print('%-8s' % d + ''.join('%13d' % dec[d][n] for n in NUMS))
json.dump([[num, i, y, title, t[:500]] for (num, i), (y, title, t) in sorted(got.items(), key=lambda kv: kv[1][0])], open(os.path.join(OUT, 'hits.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
