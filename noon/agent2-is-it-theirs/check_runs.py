"""check_runs.py -- the four searchers' tables put together and held against their saved passages: every row's source_words must stand in the file it
names (white space made single; typographic quotation marks and dashes read as plain ones), every OWN or BORROWED row must have evidence P or S and a
saved file where the evidence is P, and every id of quotes.tsv must have exactly one row.  Writes verdicts-as-given.tsv (the five columns the scorer
reads, then the rest) and prints what is not as it should be."""
import csv, os, re, sys
O = os.path.expanduser('~/quotes/'); D = os.path.expanduser('~/quotes-data/')
Q = {r['id']: r for r in csv.DictReader(open(O + 'quotes.tsv', encoding='utf-8'), delimiter='\t')}
norm = lambda s: re.sub(r'\s+', ' ', s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('—', '-').replace('–', '-').replace(' ', ' ')).strip()
rows = {}; bad = []
for k in (1, 2, 3, 4):
    p = D + 'searcher-%d/verdicts.tsv' % k
    if not os.path.exists(p): bad.append('searcher %d: no table yet' % k); continue
    for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        r = {a: (b or '').strip() for a, b in r.items() if a}; i = r.get('id', '')
        if i not in Q: bad.append('searcher %d: a row for %r, which is not a quotation of the list' % (k, i)); continue
        if i in rows: bad.append('%s: two rows' % i); continue
        r['searcher'] = str(k); rows[i] = r
        if r['attribution'] in ('OWN', 'BORROWED') and r['evidence'] not in ('P', 'S'): bad.append('%s: %s without evidence P or S' % (i, r['attribution']))
        if r['evidence'] == 'P' and not r.get('saved_file'): bad.append('%s: evidence P without a saved file' % i)
        if r.get('source_words') and r.get('saved_file'):
            f = D + 'searcher-%d/found/%s' % (k, os.path.basename(r['saved_file'].split(';')[0].split(',')[0].strip()))
            if not os.path.exists(f): bad.append('%s: the saved file %s is not there' % (i, r['saved_file']))
            elif norm(r['source_words']).strip('"\' ') not in norm(open(f, encoding='utf-8', errors='replace').read()): bad.append('%s: the quoted run does not stand in %s: %s' % (i, os.path.basename(f), r['source_words'][:70]))
        elif r['attribution'] in ('OWN', 'BORROWED') and r['evidence'] == 'P': bad.append('%s: no quoted run or no file for a primary source' % i)
for i in Q:
    if i not in rows: bad.append('%s: no row' % i)
cols = ['id', 'kind', 'attribution', 'wording', 'evidence', 'searcher', 'source', 'source_words', 'url', 'saved_file', 'earlier_source', 'note']
if len(rows) == len(Q):
    with open(O + 'verdicts-as-given.tsv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', quoting=csv.QUOTE_NONE, escapechar='\\'); w.writerow(cols)
        for i in sorted(rows): w.writerow([rows[i].get(c, '') for c in cols])
for b in bad: print('NOT AS IT SHOULD BE: ' + b)
print('CHECK: %d of %d quotations have a row; %d things not as they should be%s' % (len(rows), len(Q), len(bad), '; verdicts-as-given.tsv written' if len(rows) == len(Q) else ''))
