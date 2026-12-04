"""history-inside.py OUTDIR PHRASE ID [ID ...] -- for each scanned book named, ask the Internet Archive what it is (and leave it alone if it is
a lent book: "access-restricted-item"), then search inside it for the phrase and keep the answer as it came.  Prints each paragraph found."""
import json, os, re, sys, time, urllib.parse, urllib.request
OUT, PHRASE, IDS = sys.argv[1], sys.argv[2], sys.argv[3:]
def get(u, f):
    if not os.path.exists(f):
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-script/1.0'}), timeout=60); open(f, 'wb').write(r.read()); time.sleep(2)
    return json.load(open(f, encoding='utf-8'))
for i in IDS:
    try:
        m = get('https://archive.org/metadata/' + i, os.path.join(OUT, 'meta-%s.json' % i)); md = m.get('metadata', {})
        if md.get('access-restricted-item') in ('true', True): print('==', i, '| a lent book: left alone'); continue
        doc = next((f['name'][:-len('_djvu.txt')] for f in m.get('files', []) if f['name'].endswith('_djvu.txt')), None)
        if not doc: print('==', i, '| no recognised text'); continue
        u = 'https://%s/fulltext/inside.php?item_id=%s&doc=%s&path=%s&q=%s' % (m['server'], i, urllib.parse.quote(doc), urllib.parse.quote(m['dir']), urllib.parse.quote('"' + PHRASE + '"'))
        d = get(u, os.path.join(OUT, 'inside-%s-%s.json' % (i, re.sub(r'\W+', '-', PHRASE))))
        ms = d.get('matches', []); print('==', i, '|', md.get('title'), '|', md.get('date') or md.get('year'), '|', md.get('creator'), '|', len(ms), 'paragraphs with "%s"' % PHRASE)
        for x in ms[:int(os.environ.get('SHOW', '6'))]: print('   p.%s: %s' % (x.get('par', [{}])[0].get('page', '?'), re.sub(r'\s+', ' ', re.sub(r'\{\{\{|\}\}\}', '', x.get('text', '')))[:900])); print()
    except Exception as e: print('==', i, '| FAILED', str(e)[:150])
