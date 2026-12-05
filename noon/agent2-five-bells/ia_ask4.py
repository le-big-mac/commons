"""ia_ask4.py OUTDIR -- a fourth unsealed look at the Internet Archive's full-text search, in the words of the article that the Marietta Journal
took from the Chicago Record in June 1896.  Each answer kept as it came; EVERY hit is printed with the record's year, earliest first."""
import html, json, os, re, subprocess, sys, time, urllib.parse
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
ASK = ['"largest bell ever put aboard a ship"', '"cruiser New York" "bell" "600 pounds" "mariner\'s clock"', '"mariner\'s clock" "five bells" "mutineers"', '"esteemed disgraced" "starboard"', '"mutineers rose to slay"', '"naval mutinies of 1797" "bells"', '"stroke of five bells" "mutineers"']
clean = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s or ''))).strip(); seen = {}
for n, q in enumerate(ASK, 1):
    for page in (1, 2, 3):
        f = os.path.join(OUT, 'ia-%d-p%d.json' % (n, page)); u = 'https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=' + urllib.parse.quote(q) + '&hits_per_page=100&page=%d' % page
        if not os.path.exists(f): subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', f, u]); time.sleep(5)
        try: h = json.load(open(f, encoding='utf-8')).get('response', {}).get('body', {}).get('hits', {})
        except Exception as e: print('%d page %d: no answer | %s' % (n, page, q), flush=True); break
        hs = h.get('hits', []); print('%d page %d: %s hits in all, %d on this page | %s' % (n, page, h.get('total'), len(hs), q), flush=True)
        for x in hs:
            fl = x.get('fields', {}); t = ' ... '.join(clean(y) for y in (x.get('highlight') or {}).get('text', [])); key = (fl.get('identifier'), fl.get('page_num'))
            if key not in seen: seen[key] = (str(fl.get('year') or str(fl.get('date') or '')[:4] or '????')[:4], clean(fl.get('title') if isinstance(fl.get('title'), str) else ' '.join(fl.get('title') or []))[:80], t)
        if len(hs) < 100: break
keep = [(v[0], k[0], k[1], v[1], v[2]) for k, v in seen.items() if re.search(r'mutin|600 pounds|disgraced', v[2], re.I)]
print('different pages: %d; with a bell, a dog watch and a mutiny, the Nore or "never struck" in the shown words: %d' % (len(seen), len(keep)))
for y, i, p, title, t in sorted(keep): print('== %s | %s | p.%s | %s\n   %s\n' % (y, i, p, title, t[:900]))
