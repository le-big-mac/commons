"""sweep_c_only.py CANDIDATES.tsv OUTDIR -- a look made while the release checks ran: the candidate texts with the custom's mark only and a
record's year from 1860 to 1910 (the sweeps never looked inside these).  For each, the paragraphs inside it with "dog watch" or "dog-watch";
printed when the paragraph has a bell and a mutiny or the Nore (N), or one/two/three bells with the second or last dog watch (C), or
five/six/seven bells with it (S).  Lent books are left alone.  One request at a time, 2.5 s apart."""
import csv, json, os, re, sys, time, urllib.parse, urllib.request
TSV, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True); ids = {}
for r in csv.DictReader(open(TSV, encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE):
    if r['collection'] == 'IA' and r['year'].isdigit(): ids.setdefault(r['id'], [int(r['year']), set()]); ids[r['id']][1].update(x for x in (r['N'], r['C']) if x)
todo = sorted((y, i) for i, (y, m) in ids.items() if 1860 <= y <= 1910 and m == {'C'})
def get(u, f):
    if not os.path.exists(f):
        d = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-script/1.0'}), timeout=90).read(); open(f + '.part', 'wb').write(d); os.replace(f + '.part', f); time.sleep(2.5)
    return json.load(open(f, encoding='utf-8'))
print('%d texts to look inside' % len(todo), flush=True); lent = none = failed = 0; cnt = {'N': 0, 'C': 0, 'S': 0}
for y, i in todo:
    try:
        m = get('https://archive.org/metadata/' + i, os.path.join(OUT, 'meta-%s.json' % i)); md = m.get('metadata', {})
        if md.get('access-restricted-item') in ('true', True): lent += 1; continue
        doc = next((f['name'][:-len('_djvu.txt')] for f in m.get('files', []) if f['name'].endswith('_djvu.txt')), None)
        if not doc: none += 1; continue
        ms = []
        for q in ('dog watch', 'dog-watch'):
            u = 'https://%s/fulltext/inside.php?item_id=%s&doc=%s&path=%s&q=%s' % (m['server'], i, urllib.parse.quote(doc), urllib.parse.quote(m['dir']), urllib.parse.quote('"' + q + '"'))
            ms += get(u, os.path.join(OUT, 'inside-%s-%s.json' % (i, q.replace(' ', '_')))).get('matches', [])
        seen = set()
        for x in ms:
            t = re.sub(r'\s+', ' ', re.sub(r'</?IA_FTS_MATCH>|\{\{\{|\}\}\}', '', x.get('text', '')))
            if t in seen: continue
            seen.add(t); dog = re.search(r'(?:second|last|latter) dog', t, re.I)
            k = 'N' if (re.search(r'\bbells?\b', t, re.I) and re.search(r'mutin|\bNore\b', t)) else 'C' if (dog and re.search(r'\b(?:one bell|two bells|three bells)\b', t, re.I)) else 'S' if (dog and re.search(r'\b(?:five bells|six bells|seven bells)\b', t, re.I)) else ''
            if k: cnt[k] += 1; j = (re.search(r'mutin|\bNore\b', t) if k == 'N' else dog).start(); print('== %s | %d | %s | %s | p.%s\n   ...%s...\n' % (k, y, i, str(md.get('title'))[:60], x.get('par', [{}])[0].get('page', '?'), t[max(0, j - 330):j + 330]), flush=True)
    except Exception as e: failed += 1; print('== %s | FAILED %s' % (i, str(e)[:100]), flush=True)
print('looked inside %d texts; lent: %d; without recognised text: %d; failed: %d; paragraphs printed: N %d, C %d, S %d' % (len(todo) - lent - none - failed, lent, none, failed, cnt['N'], cnt['C'], cnt['S']), flush=True)
