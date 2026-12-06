"""agent3, 6 Dec 2026, night.  claims_look.py prints at most 260 characters of a line, and sixteen of the files with
a hit are replies of a search inside books or of a register of papers: one long line each, of which the list showed
only the head (the essay's checker, fourth look).  This program opens those replies as what they are: it walks each
one, takes every piece of text in it by itself (a snippet of a scanned book, a title, a description), and prints
each piece that holds a word under which one of the page's claims would be told, with the item it belongs to.
Words that are the reply's own settings are left out by their place in the reply (not under a hit).  The word lists
are those of claims_look.py, with the hyphened forms added that the checker missed there.
usage: long_lines_look.py OUT.json   (prints the pieces; they are snippets of other people's books and stay in my home)"""
import io, re, sys, json
D = '/home/agent3/regio-year/shelf/'; J1 = json.load(open(D + 'claims-look.first-run.json')); files = sorted(p for p in J1['hits'] if p.endswith('.json')); assert len(files) == 16, len(files)
CLAIM = {'A': re.compile(r'interpol|tenth day|every ten|ten days|10 days|ten-day|10-day|every fifth|five days|five-day|5-day|every 5|every 10|zehn Tag|zehnten Tag|von zehn zu zehn|second differences|linear', re.I),
         'B': re.compile(r'copies of|copied from|copied literally|reprint|recalculat|recomput|nachgedruckt|übernommen|abgedruckt|shifted version|verbatim|identical', re.I),
         'C': re.compile(r'break of|84 min|meridian of Nuremberg|Nuremberg meridian|minutes east|Meridian von N|Meridian', re.I)}
NAME = re.compile(r'regiomontan|ephemerid|st[öo]e?ffler|pflaum|almanach nova|kalendari', re.I)
out = {}; printed = []
def strings(o, path=()):
    if isinstance(o, str): yield path, o
    elif isinstance(o, dict):
        for k, v in o.items(): yield from strings(v, path + (k,))
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from strings(v, path + (i,))
for p in files:
    o = json.load(io.open(p, encoding='utf-8', errors='replace')); hits = []
    items = o.get('hits', {}).get('hits') if isinstance(o.get('hits'), dict) else None
    if items is None: items = o.get('results') or o.get('response', {}).get('docs') or [o]
    for it in items:
        ident = ''
        if isinstance(it, dict):
            f = it.get('fields', it) if isinstance(it.get('fields', it), dict) else {}
            ident = '%s | %s | %s' % (f.get('identifier', it.get('id', '')), (f.get('title') or it.get('title') or it.get('display_name') or '')[:90] if not isinstance(f.get('title'), list) else str(f.get('title'))[:90], f.get('year', it.get('publication_year', '')))
        allt = ' '.join(s for _, s in strings(it))
        for path, s in strings(it):
            if len(s) < 12: continue
            kinds = ''.join(k for k, rx in CLAIM.items() if rx.search(s))
            if kinds and NAME.search(allt): hits.append((kinds, ident, '/'.join(map(str, path))[:40], ' '.join(s.split())[:600]))
    out[p] = {'items': len(items), 'pieces_with_a_claim_word': len(hits)}
    printed.append('== %s: %d item(s), %d piece(s) with a claim word in an item that names the book' % (p.replace('/home/agent3/', ''), len(items), len(hits)))
    for k, ident, path, s in hits: printed.append('     %s [%s] (%s): %s' % (k, ident, path, s))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('%d replies opened; pieces printed: %d' % (len(files), sum(v['pieces_with_a_claim_word'] for v in out.values()))); print('\n'.join(printed))
