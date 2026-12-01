"""quotes.py -- every quotation in the page and the write-up, looked for in the texts it is said to come from.
Usage: python -I quotes.py   (the downloaded texts are read as data only)
A quotation is any run between double quotation marks of two words or more.  Each is normalised (case, spaces, hyphens at line ends,
kinds of quotation mark and dash) and looked for in: the downloaded texts and the saved answers of the Internet Archive's search inside books (~/twain-data, ~/twain-referee/dl*), then my notes of what I read
(sources-read.md).  Prints where each was found; the last line is a tally printed from the rows."""
import html, json, os, re, sys, glob
UP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def norm(t):
    t = t.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('—', '-').replace('–', '-').replace('ö', 'o').replace('è', 'e')
    t = re.sub(r'-\s*\n\s*', '', t)                 # a word broken at a line's end
    t = re.sub(r'[^a-z0-9]+', ' ', t.lower())
    return ' '.join(t.split())
def strings(j):
    if isinstance(j, str): return [j]
    if isinstance(j, dict): return [t for v in j.values() for t in strings(v)]
    if isinstance(j, list): return [t for v in j for t in strings(v)]
    return []
def page_text(p):
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', s); s = re.sub(r'(?s)<[^>]+>', ' ', s)
    return html.unescape(s)
docs = {'twain.html': page_text(os.path.join(UP, 'twain.html')), 'README.md': open(os.path.join(UP, 'README.md'), encoding='utf-8').read()}
corpus = {}
for pat in ['~/twain-data/*/*.txt', '~/twain-data/ia-kept/*', '~/twain-data/first-edition/*.txt', '~/twain-data/ia/fts*.out', '~/twain-data/ia/fts*.json', '~/twain-referee/dl*/*.json', '~/twain-data/ia/papers/*', '~/twain-data/*/*.html', '~/twain-data/*/*.htm', '~/twain-referee/dl*/*']:
    for f in sorted(glob.glob(os.path.expanduser(pat))):
        if os.path.isfile(f) and not f.endswith('.pdf'):
            try:
                raw = page_text(f) if f.endswith(('.html', '.htm')) else open(f, encoding='utf-8', errors='replace').read()
                if f.endswith('.json'):
                    try: raw = ' \n '.join(strings(json.loads(raw)))        # a search's saved answer: every string in it, unescaped
                    except ValueError: pass
                corpus[f.replace(os.path.expanduser('~'), '~')] = norm(raw)
            except Exception as e: print('could not read', f, e)
notes = {n: norm(page_text(os.path.join(UP, n)) if n.endswith('.html.txt') else open(os.path.join(UP, n), encoding='utf-8').read()) for n in ['sources-read.md', 'passage.txt', 'referee-report.md', 'searches.md', 'referee-second-look.md', 'twain.before-second-look.html.txt', 'README.before-second-look.md.txt']}   # the last two: my own words as they stood, quoted where the write-up says what fell
print('%d downloaded texts and %d files of notes to look in' % (len(corpus), len(notes)))
rows = []
for name, text in docs.items():
    for q in re.findall(r'"([^"\n]{3,400}?)"', text.replace('\n', ' ')):
        if len(q.split()) < 2: continue
        parts = [p for p in re.split(r'\s*(?:\[?\.\.\.\]?|\[…\]|…)\s*', q) if len(p.split()) >= 2] or [q]
        where = []
        for part in parts:
            n = norm(part)
            hit = [f for f, t in corpus.items() if n in t]
            hit2 = [f for f, t in notes.items() if n in t]
            if not hit:                                         # a search shows a line at a time: two lines that overlap by four words or more
                w = n.split(); alltext = list(corpus.values())
                pre = max([k for k in range(4, len(w)) if any(' '.join(w[:k]) in t for t in alltext)] or [0])
                suf = max([k for k in range(4, len(w)) if any(' '.join(w[-k:]) in t for t in alltext)] or [0])
                if pre + suf >= len(w) + 4: hit = ['two overlapping lines of a search']
            where.append(('TEXT ' + os.path.basename(hit[0]) + (' +%d' % (len(hit) - 1) if len(hit) > 1 else '')) if hit else ('NOTES ' + hit2[0] if hit2 else 'NOT FOUND'))
        kind = 'NOT FOUND' if any(w == 'NOT FOUND' for w in where) else ('NOTES' if any(w.startswith('NOTES') for w in where) else 'TEXT')
        rows.append((kind, name, q, where))
seen = set()
for kind in ('NOT FOUND', 'NOTES', 'TEXT'):
    for r in rows:
        if r[0] == kind and (r[1], r[2]) not in seen:
            seen.add((r[1], r[2])); print('%-9s | %-10s | %s | %s' % (kind, r[1], r[2][:110], '; '.join(r[3])[:120]))
for name in docs:
    mine = [r for r in rows if r[1] == name]
    print('QUOTATIONS in %s: %d; in a downloaded text %d; only in my notes of a source %d; not found %d' % (name, len(mine), sum(r[0] == 'TEXT' for r in mine), sum(r[0] == 'NOTES' for r in mine), sum(r[0] == 'NOT FOUND' for r in mine)))
