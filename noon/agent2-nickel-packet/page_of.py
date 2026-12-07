"""page_of.py ITEM 'WORDS' -- the picture of the page of a catalog on which some words stand, so that a quotation can be read on the print.
The catalog's page-wise text (ID_hocr_searchtext.txt.gz), its index of pages and its scan data are fetched (as unit_cut.py does), the
words are looked for with blanks left out, and the page's picture (page/nN.jpg, N the leaf's place among the leaves kept for reading) is
fetched into the data folder.  One request in three seconds, four requests at most.  Prints the picture's path and number."""
import gzip, json, os, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import unit_cut2 as U2
D = '/home/agent2/pansy-data/'; i, words = sys.argv[1], sys.argv[2]; d = D + 'ia/' + i + '/'; os.makedirs(d, exist_ok=True); os.makedirs(D + 'pages', exist_ok=True); base = 'https://archive.org/download/%s/%s_' % (i, i)
assert U2.get(base + 'hocr_searchtext.txt.gz', d + 'searchtext.gz') == '200' and U2.get(base + 'hocr_pageindex.json.gz', d + 'pageindex.gz') == '200' and U2.get(base + 'scandata.xml', d + 'scandata.xml') == '200', 'a file did not come'
st = gzip.open(d + 'searchtext.gz', 'rt', encoding='utf-8', errors='replace').read(); idx = json.load(gzip.open(d + 'pageindex.gz')); s, si = U2.nospace(st); w = re.sub(r'\s+', '', words)
hits = [m.start() for m in re.finditer(re.escape(w), s)]; assert hits, 'the words are not in the page-wise text'
at = si[hits[0]]; k = next(j for j, pg in enumerate(idx) if pg[0] <= at < pg[1])
sc = open(d + 'scandata.xml', encoding='utf-8', errors='replace').read(); kept = [int(a) for a, b in re.findall(r'<page leafNum="(\d+)">(.*?)</page>', sc, re.S) if re.search(r'<addToAccessFormats>\s*true', b)]
nn = kept.index(k); pf = D + 'pages/%s-n%d.jpg' % (i, nn); code = U2.get('https://archive.org/download/%s/page/n%d.jpg' % (i, nn), pf)
print('%s: the words stand %d time(s); leaf %d, picture n%d; %s -> %s' % (i, len(hits), k, nn, code, pf))
