"""check_quotes_search4.py : my own check of the quotations of the fourth search, made by the third searcher (who-knows/wedge-report.md), against the texts it saved.
The searcher lists each quotation with a file X.norm.txt that it made itself from the text as fetched.  I look for each quotation in the
text AS FETCHED beside it (X.txt: pdftotext of the saved PDF, or the page's text), after my own normalising (Unicode NFKC, curly quotes
to straight, runs of white space to one space, a word broken at a line's end rejoined), and only then in the searcher's own file.  A
quotation that the searcher typed from a scan can be held against nothing but the picture: it is named, not counted as found.
Then: is each quotation of the list in the report's words?"""
import re, os, unicodedata
D = '/home/agent2/hopper-data/who-knows-4/'; R = '/home/agent2/hopper/who-knows/wedge-report.md'
def norm(s, join=False):
    s = unicodedata.normalize('NFKC', s).replace('‘', "'").replace('’', "'").replace('“', '"').replace('”', '"').replace('–', '-').replace('—', '-')
    if join: s = re.sub(r'(\w)-\s*\n\s*(\w)', r'\1\2', s)
    return re.sub(r'\s+', ' ', s).strip()
rows = [l.rstrip('\n').split('\t') for l in open(D + '_log/quotations.tsv', encoding='utf-8') if l.strip()][1:]
rep = norm(open(R, encoding='utf-8').read()); raw = own = typed = bad = inrep = 0
for n, f, q in rows:
    fr = D + f.replace('.norm.txt', '.txt')
    if not os.path.exists(fr): fr = D + f.replace('.norm.txt', '.raw.txt')          # one copied source's text as fetched is named so
    t = open(fr, encoding='utf-8', errors='replace').read() if os.path.exists(fr) else ''
    if 'typed-by-the-searcher' in f: typed += 1; print('TYPED BY THE SEARCHER from a scan (to be held against the picture): Q%s: %s' % (n, q[:90]))
    elif norm(q) in norm(t) or norm(q) in norm(t, True): raw += 1
    elif norm(q) in norm(open(D + f, encoding='utf-8', errors='replace').read()): own += 1; print('only in the searcher\'s own normalised file: Q%s in %s: %s' % (n, f, q[:80]))
    else: bad += 1; print('NOT FOUND: Q%s in %s: %s' % (n, f, q[:80]))
    if norm(q) in rep: inrep += 1
    else: print('not in the report word for word: Q%s: %s' % (n, q[:80]))
print('FOURTH SEARCH: %d quotations in its list; %d found in the texts as fetched, %d only in its own normalised files, %d typed by it from a scan, %d not found; %d of them stand word for word in its report' % (len(rows), raw, own, typed, bad, inrep))
