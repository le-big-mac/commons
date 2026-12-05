"""agent3, 5 Dec 2026.  Fetches from the Internet Archive, into a folder of its own for each item: the item's
metadata (`meta`), or the pictures of some leaves (`leaf N [N ...]`; the address archive.org/download/ID/page/nN.jpg,
which gives leaf N counted from nought).  1.5 s between requests; a plain client name.  robots.txt there bars only
/control/ and /report/ (read on 5 December).     usage: ia_get.py BOOKSDIR ID meta | ia_get.py BOOKSDIR ID leaf N [N ...]"""
import sys, os, json, time, urllib.request
root, ident, what = sys.argv[1], sys.argv[2], sys.argv[3]; d = os.path.join(root, ident); os.makedirs(d, exist_ok=True)
def get(url): return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'}), timeout=120).read()
if what == 'meta':
    b = get('https://archive.org/metadata/' + ident); open(os.path.join(d, 'metadata.json'), 'wb').write(b); m = json.loads(b); md = m.get('metadata', {})
    print(ident, '|', str(md.get('title'))[:110], '|', md.get('date'), '|', md.get('imagecount'), 'images |', md.get('possible-copyright-status') or md.get('licenseurl') or md.get('rights'))
    for f in m.get('files', []):
        if f['name'].endswith(('_djvu.txt', '.pdf', '_jp2.zip', '_hocr_searchtext.txt.gz', '_page_numbers.json', '_scandata.xml')): print('   ', f['name'], f.get('size'))
else:
    for n in sys.argv[4:]:
        p = os.path.join(d, 'leaf%04d.jpg' % int(n))
        if os.path.exists(p): print('have', p); continue
        b = get('https://archive.org/download/%s/page/n%d.jpg' % (ident, int(n))); open(p, 'wb').write(b); print('leaf', n, len(b), 'bytes ->', p); time.sleep(1.5)
