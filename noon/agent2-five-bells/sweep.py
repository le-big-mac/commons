"""sweep.py CANDIDATES.tsv OUTDIR KIND BEFORE -- for every candidate with the mark KIND (C or N) whose record's year is before BEFORE (or
unknown, with UNKNOWN=1), ask the Archive for the paragraphs inside it that have "dog watch" or "dog-watch", and print those that also have
a bell and (for C) "one bell", "two bells" or "three bells" with the second or last dog watch, (for N) a mutiny or the Nore.  Lent books are
left alone.  One request at a time."""
import csv, json, os, re, sys, time, urllib.parse, urllib.request
TSV, OUT, KIND, BEFORE = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]); os.makedirs(OUT, exist_ok=True)
rows = [r for r in csv.DictReader(open(TSV, encoding='utf-8'), delimiter='\t') if r['collection'] == 'IA' and r[KIND] and ((r['year'].isdigit() and int(r['year']) < BEFORE) or (not r['year'].isdigit() and os.environ.get('UNKNOWN')))]
ids = []
for r in rows:
    if r['id'] not in ids: ids.append(r['id'])
def get(u, f):
    if not os.path.exists(f):
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-script/1.0'}), timeout=90); open(f, 'wb').write(r.read()); time.sleep(2.5)
    return json.load(open(f, encoding='utf-8'))
print('%d texts to look inside (mark %s, record\'s year before %d)' % (len(ids), KIND, BEFORE)); lent = none = 0; found = 0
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
            ok = (re.search(r'\b(?:one bell|two bells|three bells)\b', t, re.I) and re.search(r'(?:second|last|latter) dog', t, re.I)) if KIND == 'C' else (re.search(r'\bbells?\b', t, re.I) and re.search(r'mutin|\bNore\b', t))
            if ok: found += 1; print('== %s | %s | %s | p.%s\n   %s\n' % (i, str(md.get('title'))[:70], md.get('date') or md.get('year'), x.get('par', [{}])[0].get('page', '?'), t[:1100]))
    except Exception as e: print('== %s | FAILED %s' % (i, str(e)[:120]))
print('looked inside %d texts; lent books left alone: %d; without recognised text: %d; paragraphs printed: %d' % (len(ids) - lent - none, lent, none, found))
