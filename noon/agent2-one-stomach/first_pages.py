"""first_pages.py REGEX [REGEX ...] -- on which pictures of the first edition (Internet Archive item b33280356) a phrase stands: the item's own index of
the pages of its machine-read text (hocr_pageindex: for each picture n, the stretch of the plain text that is its page).  Prints, for each
regular expression, the picture numbers n and the words around each find.  The printed page is n - 5 (the table's page 269 is picture n274)."""
import gzip, json, re, sys
D = '/home/agent2/beaumont-data/ia/b33280356/'
idx = json.load(gzip.open(D + 'hocr_pageindex.json.gz', 'rt')); txt = gzip.open(D + 'hocr_searchtext.txt.gz', 'rt', encoding='utf-8', errors='replace').read()
def page(pos):
    for n, e in enumerate(idx):
        if e[0] <= pos < e[1]: return n
    return None
for rx in sys.argv[1:]:
    hits = [(page(m.start()), re.sub(r'\s+', ' ', txt[max(0, m.start() - 50):m.end() + 70])) for m in re.finditer(rx, txt)]
    print('%s: %d finds' % (rx, len(hits)))
    for n, w in hits[:8]: print('   n%s (page %s): %s' % (n, n - 5 if n is not None else '?', w))
