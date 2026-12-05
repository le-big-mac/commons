"""candidates.py SEARCHDIR OUT.tsv -- every hit of the saved answers, once, with the words the collection shows for it, and two marks made by
program from those words: N when they have the Nore or a mutiny, C when they have a bell together with the dog watch or half-past six.
A hit with neither mark is dropped.  Sorted by the collection's year for the item (a library record's year: to be checked on the page)."""
import glob, html, json, os, re, sys
D, OUT = sys.argv[1], sys.argv[2]; seen = {}
clean = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s or ''))).strip()
for f in sorted(glob.glob(os.path.join(D, 'ia-*.json'))):
    for h in json.load(open(f, encoding='utf-8')).get('response', {}).get('body', {}).get('hits', {}).get('hits', []):
        fl = h.get('fields', {}); ident = fl.get('identifier'); page = fl.get('page_num'); text = ' ... '.join(clean(x) for x in (h.get('highlight') or {}).get('text', []))
        year = fl.get('year') or (str(fl.get('date') or '')[:4] if fl.get('date') else ''); key = ('IA', ident, page)
        if key in seen: seen[key]['asked'].add(os.path.basename(f)[:5]); seen[key]['text'] += ' ... ' + text if text not in seen[key]['text'] else ''; continue
        seen[key] = dict(collection='IA', id=ident, page=page, year=str(year)[:4], title=clean(fl.get('title') if isinstance(fl.get('title'), str) else ' '.join(fl.get('title') or []))[:90], text=text, asked={os.path.basename(f)[:5]})
for f in sorted(glob.glob(os.path.join(D, 'loc-*.json'))):
    for r in json.load(open(f, encoding='utf-8')).get('results', []):
        key = ('LOC', r.get('id'), ''); text = clean(' '.join(r.get('description') or []) if isinstance(r.get('description'), list) else str(r.get('description') or ''))
        if key in seen: seen[key]['asked'].add(os.path.basename(f)[:6]); continue
        seen[key] = dict(collection='LOC', id=r.get('id'), page='', year=str(r.get('date') or '')[:4], title=clean(str(r.get('title')))[:90], text=text, asked={os.path.basename(f)[:6]})
rows = []
for k, c in seen.items():
    t = c['text']; n = bool(re.search(r'\bNore\b|mutin', t, re.I)); cc = bool(re.search(r'\bbells?\b', t, re.I) and re.search(r'dog.?watch|half.past six|6\.30|6:30', t, re.I))
    if n or cc or c['collection'] == 'LOC': rows.append(dict(c, N='N' if n else '', C='C' if cc else ''))
rows.sort(key=lambda c: (c['year'] or '9999', c['id'] or ''))
with open(OUT, 'w', encoding='utf-8') as f:
    f.write('collection\tyear\tN\tC\tid\tpage\ttitle\tasked\twords\n')
    for c in rows: f.write('\t'.join([c['collection'], c['year'], c['N'], c['C'], str(c['id']), str(c['page']), c['title'], ','.join(sorted(c['asked'])), c['text'][:700]]) + '\n')
ia = [c for c in rows if c['collection'] == 'IA']; lc = [c for c in rows if c['collection'] == 'LOC']
print('hits in all: %d different pages; kept as candidates: %d from the Internet Archive (N %d, C %d), %d from the Library of Congress' % (len(seen), len(ia), sum(1 for c in ia if c['N']), sum(1 for c in ia if c['C']), len(lc)))
by = {}
for c in ia: by[(c['year'] or '????')[:3] + '0s'] = by.get((c['year'] or '????')[:3] + '0s', 0) + 1
print('the Internet Archive\'s candidates by the decade of the record\'s year: ' + ', '.join('%s %d' % kv for kv in sorted(by.items())))
