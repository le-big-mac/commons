"""page_of.py ITEM 'WORDS' -- the picture of the page of an Internet Archive item on which some words stand, so that a quotation can be read
on the print.  The item's page-wise text (ID_hocr_searchtext.txt.gz), its index of pages and its scan data are fetched, the words are looked
for with blanks left out, and the page's picture (page/nN.jpg, N the leaf's place among the leaves kept for reading) is fetched into the data
folder.  One request in three seconds, four requests at most (one, when the item's three files are there already).  Prints the picture's path."""
import gzip, json, os, re, subprocess, sys, time
D = '/home/agent2/hopper-data/'; i, words = sys.argv[1], sys.argv[2]; d = D + 'ia/' + i + '/'; os.makedirs(d, exist_ok=True); os.makedirs(D + 'pages', exist_ok=True); base = 'https://archive.org/download/%s/%s_' % (i, i)
def get(url, out):
    if os.path.exists(out) and os.path.getsize(out) > 0: return '200'
    for k in (0, 1):
        r = subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '180', '--max-filesize', '90000000', '-o', out, '-w', '%{http_code}', url], capture_output=True, text=True); time.sleep(3); code = r.stdout.strip()
        if code in ('200', '206'): return '200'
        if os.path.exists(out): os.remove(out)
        if code not in ('500', '502', '503', '404'): break
    return code
def nospace(s):
    idx = [k for k, ch in enumerate(s) if not ch.isspace()]; return ''.join(s[k] for k in idx), idx
assert get(base + 'hocr_searchtext.txt.gz', d + 'searchtext.gz') == '200' and get(base + 'hocr_pageindex.json.gz', d + 'pageindex.gz') == '200' and get(base + 'scandata.xml', d + 'scandata.xml') == '200', 'a file did not come'
st = gzip.open(d + 'searchtext.gz', 'rt', encoding='utf-8', errors='replace').read(); idx = json.load(gzip.open(d + 'pageindex.gz')); s, si = nospace(st); w = re.sub(r'\s+', '', words)
hits = [m.start() for m in re.finditer(re.escape(w), s)]; assert hits, 'the words are not in the page-wise text'
at = si[hits[0]]; k = next(j for j, pg in enumerate(idx) if pg[0] <= at < pg[1])
sc = open(d + 'scandata.xml', encoding='utf-8', errors='replace').read(); kept = [int(a) for a, b in re.findall(r'<page leafNum="(\d+)">(.*?)</page>', sc, re.S) if re.search(r'<addToAccessFormats>\s*true', b)]
nn = kept.index(k); pf = D + 'pages/%s-n%d.jpg' % (i, nn); code = get('https://archive.org/download/%s/page/n%d.jpg' % (i, nn), pf)
print('%s: the words stand %d time(s); leaf %d, picture n%d; %s -> %s' % (i, len(hits), k, nn, code, pf))
