"""later.py PRINTINGS.json META-DIR INSIDE-LATER-DIR OUT.json -- for the checker's item S9: the speech's later sentence ("if after all, we shall
fail, be it so") on the page.  Every printing whose paragraph has "fall" there (twelve), and as many drawn by lot (seed 1839) from those that
have "fail" there: the Archive's search inside the scan for "be it so", the paragraph of it that holds "after all", and the boxes of the found
words, for a strip.  One request a second.  Names by lot (l01, ...).  Prints how many were found."""
import sys, os, json, re, time, random, subprocess, urllib.parse
D = json.load(open(sys.argv[1], encoding='utf-8')); P = D['printings']; md, idr, out = sys.argv[2], sys.argv[3], sys.argv[4]; rng = random.Random(1839)
para = sorted([r for r in P if 'paragraph' in r['sources'] and r.get('strip')], key=lambda r: r['ids'][0])
fall = [r for r in para if r['later'] == 'fall']; fail = rng.sample([r for r in para if r['later'] == 'fail'], len(fall)); items = []
for r in fall + fail:
    i = r['strip']['id']; m = json.load(open(os.path.join(md, i + '.json'), encoding='utf-8')); p = os.path.join(idr, i + '.json')
    if not os.path.exists(p):
        url = 'https://%s/fulltext/inside.php?item_id=%s&doc=%s&path=%s&q=%s' % (m['server'], urllib.parse.quote(i), urllib.parse.quote(i), urllib.parse.quote(m['dir']), urllib.parse.quote('"be it so"'))
        subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '90', '-o', p, url]); time.sleep(1.0)
    try: j = json.load(open(p, encoding='utf-8'))
    except Exception: continue
    for mt in j.get('matches', []):
        t = re.sub(r'\s+', ' ', re.sub(r'</?IA_FTS_MATCH>', '', mt.get('text', ''))).lower()
        if re.search(r'after all,? we shall', t):
            par = (mt.get('par') or [{}])[0]
            if par.get('page') is not None: items.append(dict(key=r['ids'][0], later=r['later'], year=r['year'], title=r['title'][:70], strip=dict(id=i, page=par['page'], box=[par.get(k) for k in ('l', 't', 'r', 'b')] + [par.get('page_width'), par.get('page_height')]))); break
rng.shuffle(items)
for k, it in enumerate(items): it['name'] = 'l%02d' % (k + 1)
json.dump(items, open(out, 'w', encoding='utf-8'), indent=0); print('LATER: %d printings with "fall" there and %d drawn with "fail"; the sentence found again in %d and %d' % (len(fall), len(fail), sum(1 for it in items if it['later'] == 'fall'), sum(1 for it in items if it['later'] == 'fail')))
