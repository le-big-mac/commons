"""sweep2.py CANDIDATES.tsv OUTDIR FROM BEFORE [unknown] -- like sweep.py, for every candidate text with either mark whose record's year is
FROM or later and before BEFORE (with the word "unknown": those whose record has no year instead).  Asks the Archive for the paragraphs inside
it that have "dog watch" or "dog-watch" and prints, as it goes, those that have a bell and either a mutiny or the Nore (marked N) or "one bell",
"two bells" or "three bells" with the second, last or latter dog watch (marked C).  Lent books are left alone.  One request at a time, 2.5 s apart;
what was fetched before is not fetched again."""
import csv, json, os, re, sys, time, urllib.parse, urllib.request
TSV, OUT, FROM, BEFORE = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); UNK = len(sys.argv) > 5 and sys.argv[5] == 'unknown'; os.makedirs(OUT, exist_ok=True)
rows = [r for r in csv.DictReader(open(TSV, encoding='utf-8'), delimiter='\t') if r['collection'] == 'IA' and (r['N'] or r['C']) and ((not r['year'].isdigit()) if UNK else (r['year'].isdigit() and FROM <= int(r['year']) < BEFORE))]
ids = []
for r in rows:
    if r['id'] not in ids: ids.append(r['id'])
def get(u, f):
    if not os.path.exists(f):
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-script/1.0'}), timeout=90); d = r.read(); open(f + '.part', 'wb').write(d); os.replace(f + '.part', f); time.sleep(2.5)
    return json.load(open(f, encoding='utf-8'))
print('%d texts to look inside (%s)' % (len(ids), 'record without a year' if UNK else 'record\'s year %d to %d' % (FROM, BEFORE - 1)), flush=True); lent = none = found = failed = 0
for i in ids:
    try:
        m = get('https://archive.org/metadata/' + i, os.path.join(OUT, 'meta-%s.json' % i)); md = m.get('metadata', {})
        if md.get('access-restricted-item') in ('true', True): lent += 1; continue
        doc = next((f['name'][:-len('_djvu.txt')] for f in m.get('files', []) if f['name'].endswith('_djvu.txt')), None)
        if not doc: none += 1; continue
        ms = []
        for q in ('dog watch', 'dog-watch'):
            u = 'https://%s/fulltext/inside.php?item_id=%s&doc=%s&path=%s&q=%s' % (m['server'], i, urllib.parse.quote(doc), urllib.parse.quote(m['dir']), urllib.parse.quote('"' + q + '"'))
            ms += get(u, os.path.join(OUT, 'inside-%s-%s.json' % (i, q.replace(' ', '_')))).get('matches', [])
        for x in ms:
            t = re.sub(r'\s+', ' ', re.sub(r'</?IA_FTS_MATCH>|\{\{\{|\}\}\}', '', x.get('text', '')))
            c = bool(re.search(r'\b(?:one bell|two bells|three bells)\b', t, re.I) and re.search(r'(?:second|last|latter) dog', t, re.I)); n = bool(re.search(r'\bbells?\b', t, re.I) and re.search(r'mutin|\bNore\b', t))
            if c or n: found += 1; print('== %s%s | %s | %s | %s | p.%s\n   %s\n' % ('N' if n else '', 'C' if c else '', i, str(md.get('title'))[:70], md.get('date') or md.get('year'), x.get('par', [{}])[0].get('page', '?'), t[:1300]), flush=True)
    except Exception as e: failed += 1; print('== %s | FAILED %s' % (i, str(e)[:120]), flush=True)
print('looked inside %d texts; lent books left alone: %d; without recognised text: %d; failed: %d; paragraphs printed: %d' % (len(ids) - lent - none - failed, lent, none, failed, found), flush=True)
