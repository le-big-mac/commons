"""printings.py UNION.json META-DIR INSIDE-DIR OUT.json -- the table the study counts on: one row for each PRINTING, not for each scan.
A scan's reading is what sites.py finds in the first paragraph of that scan that holds the sentence (the Archive's search inside it); for
a restricted scan, or one whose paragraph did not come, the word alone is read from the lines that the open search showed (the other
places are 'unknown').  Scans with the same title, year, volume and author are taken for one printing; its reading at each place is the
one most of its scans have (an equal split is 'mixed'; 'unclear', 'absent' and 'unknown' do not vote unless nothing else is there).
It prints counts of rows only."""
import sys, os, json, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sites
SITES = ('word', 'ought', 'cause', 'goes', 'opens', 'later', 'form')
def norm(s, n): return re.sub(r'[^a-z0-9]', '', str(s or '').lower())[:n]
def first(x): return x[0] if isinstance(x, list) and x else x
def word_of_snippets(snips):
    """the word before 'in the struggle' in the open search's lines: the one most of them have"""
    c = collections.Counter()
    for s in snips:
        for m in re.finditer(r'(\S+)\W+in\W+the\W+strug', sites.clean(s), re.I):
            w = sites.letters(m.group(1)); c[w if w in ('fall', 'fail') else 'unclear'] += 1
    if not c: return 'absent'
    top = c.most_common(); return 'mixed' if len(top) > 1 and top[0][1] == top[1][1] else top[0][0]
def scan_row(u, md, idr):
    i = u['identifier']; mp = os.path.join(md, i + '.json'); ip = os.path.join(idr, i + '.json')
    m = (json.load(open(mp, encoding='utf-8')).get('metadata') or {}) if os.path.exists(mp) else {}
    date = str(first(m.get('date')) or u.get('date') or ''); y = re.search(r'(1[5-9]\d\d|20[0-2]\d)', date); year = int(y.group(1)) if y else (int(u['year']) if u.get('year') else None)
    r = dict(id=i, title=str(first(m.get('title')) or u.get('title') or ''), year=year, volume=str(first(m.get('volume')) or ''), creator=str(first(m.get('creator')) or first(u.get('creator')) or ''),
             publisher=str(first(m.get('publisher')) or ''), restricted=str(m.get('access-restricted-item')).lower() == 'true', source='none', all_words=[], page=None, box=None)
    for k in SITES: r[k] = 'unknown'
    r['marks'] = []
    j = json.load(open(ip, encoding='utf-8')) if os.path.exists(ip) else None; got = []
    for mt in (j or {}).get('matches', []):
        for e in sites.read(mt.get('text', '')):
            par = (mt.get('par') or [{}])[0]; e['page'] = par.get('page'); e['box'] = [par.get(k) for k in ('l', 't', 'r', 'b')] + [par.get('page_width'), par.get('page_height')]; got.append(e)
    if got:
        e = got[0]; r['source'] = 'paragraph'; r['all_words'] = [x['word'] for x in got]; r['page'] = e['page']; r['box'] = e['box']; r['marks'] = e['marks']; r['words'] = e['words']
        for k in SITES: r[k] = e[k]
    else:
        snips = [s for v in (u.get('snippets') or {}).values() for s in v]
        if snips: r['source'] = 'search line'; r['word'] = word_of_snippets(snips); r['words'] = sites.clean(snips[0])[:200]
    return r
def vote(vals):
    real = [v for v in vals if v not in ('unclear', 'absent', 'unknown', 'mixed')]
    if not real: return collections.Counter(vals).most_common(1)[0][0]
    top = collections.Counter(real).most_common(); return 'mixed' if len(top) > 1 and top[0][1] == top[1][1] else top[0][0]
def table(union, md, idr):
    scans = [scan_row(u, md, idr) for u in union]; groups = collections.OrderedDict()
    for s in scans: groups.setdefault((norm(s['title'], 60), s['year'], norm(s['volume'], 8), norm(s['creator'], 30)), []).append(s)
    rows = []
    for key, g in groups.items():
        r = dict(title=g[0]['title'], year=g[0]['year'], creator=g[0]['creator'], publisher=g[0]['publisher'], n_scans=len(g), ids=[s['id'] for s in g], restricted_only=all(s['restricted'] for s in g),
                 sources=sorted(set(s['source'] for s in g)), scan_words=[s['word'] for s in g], marks=sorted(set(k for s in g for k in s['marks'])), words=next((s.get('words') for s in g if s.get('words')), ''))
        for k in SITES: r[k] = vote([s[k] for s in g])
        best = next((s for s in g if s['source'] == 'paragraph' and s['word'] == r['word']), None) or next((s for s in g if s['source'] == 'paragraph'), None)
        r['strip'] = dict(id=best['id'], page=best['page'], box=best['box']) if best else None
        rows.append(r)
    return scans, rows
if __name__ == '__main__':
    union, md, idr, out = json.load(open(sys.argv[1], encoding='utf-8')), sys.argv[2], sys.argv[3], sys.argv[4]
    scans, rows = table(union, md, idr); json.dump(dict(scans=scans, printings=rows), open(out, 'w', encoding='utf-8'), indent=0)
    print('PRINTINGS: %d scans make %d printings; %d printings stand on more than one scan; a paragraph was read for %d scans, a search line only for %d, nothing for %d'
          % (len(scans), len(rows), sum(1 for r in rows if r['n_scans'] > 1), sum(1 for s in scans if s['source'] == 'paragraph'), sum(1 for s in scans if s['source'] == 'search line'), sum(1 for s in scans if s['source'] == 'none')))
