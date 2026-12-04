"""check-quotes.py -- every run of four or more words between quotation marks in README.md and in the page, held against the files it
can come from (letters and digits only, lower case): the three papers' texts, the handbook's two chapters, the sealed sheet, and the
reports of the fresh instances.  Quotation marks are paired in order within a paragraph.  Prints the runs it does not find."""
import re, glob, os, html
R = '/home/agent2/shrink/'; DATA = '/home/agent2/shrink-data/'
def sq(s): return re.sub(r'[^a-z0-9]', '', html.unescape(s).lower())
SOURCES = ['/home/agent2/thumb-sources/pointerevents3/text.txt', DATA + 'xiang/paper.txt', DATA + 'mitchell/paper.txt', DATA + 'kanglee/paper.txt', DATA + 'xiang/paper.plain.txt', DATA + 'mitchell/paper.plain.txt', DATA + 'kanglee/paper.plain.txt',      # (.plain: the columns read one after the other)
           DATA + 'handbook/62243.txt', DATA + 'handbook13/ch13.txt', DATA + 'agris/record.html', DATA + 'ncsu/page.html', DATA + 'sheet/strings.txt',      # (strings.txt: the spreadsheet's own texts, written out once from the file)
               # (the catalogue's record of the paper of 1992, with its abstract)
           R + 'expectations-1.md'] + sorted(glob.glob(R + 'referee/*.md')) + sorted(glob.glob(R + 'reader*/*.md'))
src = {os.path.relpath(p, '/home/agent2'): sq(re.sub(r'<[^>]+>', ' ', open(p, encoding='utf-8', errors='replace').read())) for p in SOURCES}
OWN = []            # my own words taken up again, if any
n = bad = 0
for name in ('README.md', 'bend.html'):
    t = open(R + name, encoding='utf-8').read()
    if name.endswith('.html'): t = re.sub(r'<script.*?</script>', ' ', t, flags=re.S); t = re.sub(r'<meta[^>]*>', ' ', t); t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    for para in (t.split('\n\n') if name.endswith('.md') else [t]):
        para = re.sub(r'\s+', ' ', para)
        for q in re.split(r'["“”]', para)[1::2]:
            if len(q.split()) < 4: continue
            n += 1; parts = [x for x in re.split(r'\s*(?:…|\.\.\.)\s*', q) if len(x.split()) >= 2]
            where = [k for k, v in src.items() if all(sq(x) in v for x in parts)]
            if not where and not any(o in sq(q) for o in OWN): bad += 1; print('NOT FOUND in %s: "%s"' % (name, q[:150]))
            else: print('found: "%s" in %s' % (q[:70], ', '.join(where)[:90]))
print('%d runs of four or more words between quotation marks in README.md and bend.html; %d not accounted for' % (n, bad))
