"""quotes.py -- every run of four or more words between quotation marks in README.md and in the page, held against the files it can
come from (letters and digits only, lower case, the long s as s): the scans' texts, the Act's section, Jones's paper, Deddington
History's file, Wikipedia's text, the sealed sheet, and the reports of the fresh instances.  Quotation marks are paired in order
within a paragraph.  Prints the runs it does not find."""
import re, glob, os, html
R = '/home/agent2/fairs/'; DATA = '/home/agent2/fairs-data/'
def sq(s): return re.sub(r'[^a-z0-9]', '', html.unescape(s).replace('ſ', 's').lower())
SOURCES = glob.glob(DATA + 'texts/*/text.txt') + [DATA + 'act/section4.xml', DATA + 'witnesses/jones/jones.txt', DATA + 'witnesses/deddington/fairs-1800-1819.txt', DATA + 'wikipedia/michaelmas.wikitext',
          R + 'expectations-1.md', R + 'who-knows-report.md', R + 'second/second-report.md', R + 'eye/eye-report.md', R + 'referee/blind-answers.txt', R + 'referee/blind-method.md', R + 'referee/reading-report.md', R + 'reader/plain-reader-report.md', R + 'reader2/plain-reader-2-report.md', R + 'reader3/plain-reader-3-report.md'] + glob.glob(R + 'referee/second-look-report.md') + glob.glob(R + 'referee/last-look-report.md')
def load(p):
    s = re.sub(r'<[^>]+>', ' ', open(p, encoding='utf-8', errors='replace').read())
    if 'blind-answers' in p: s = re.sub(r'(?m)^Q\d+:', ' ', s)                        # its lines begin "Qn:"
    if 'bim_eighteenth' in p: s = re.sub(r'\bO[RdaQ&cK]\.', 'Oct.', s)                 # the ligature of "Oct." as the scans read it
    return sq(s)
src = {os.path.relpath(p, '/home/agent2'): load(p) for p in SOURCES}
# the Deddington file gives the long s of the newspaper as f: allow that reading too
src['deddington, f read as s'] = src['fairs-data/witnesses/deddington/fairs-1800-1819.txt'].replace('f', 's')
OWN = ['giveusourelevendays', 'lessernexttonone']            # a title cited, and my own words taken up again
n = bad = 0
for name in ('README.md', 'old-michaelmas.html'):
    t = open(R + name, encoding='utf-8').read()
    if name.endswith('.html'): t = re.sub(r'<script.*?</script>', ' ', t, flags=re.S); t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    for para in (t.split('\n\n') if name.endswith('.md') else [t]):
        para = re.sub(r'\s+', ' ', para)
        segs = re.split(r'["“”]', para)
        for q in segs[1::2]:
            if len(q.split()) < 4: continue
            n += 1; parts = [x for x in re.split(r'\s*(?:…|\.\.\.)\s*', q) if len(x.split()) >= 2]
            where = [k for k, v in src.items() if all(sq(x) in v or sq(x).replace('f', 's') in v for x in parts)]
            if not where and not any(o in sq(q) for o in OWN): bad += 1; print('NOT FOUND in %s: "%s"' % (name, q[:150]))
print('%d runs of four or more words between quotation marks in README.md and old-michaelmas.html; %d not accounted for' % (n, bad))
