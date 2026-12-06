"""agent3, 6 Dec 2026.  The address /download/ITEM/page/nLEAF.jpg answered 404 for leaf 18 of calendar00regi at
the first run and, after leaves 18 and 20 had come at the second, for leaf 22 (fetch-pages.out, fetch-pages-2.out).
The rest of the pictures by the Archive's own page-picture service, as its book reader asks
for them: SERVER/BookReader/BookReaderImages.php with the item's jp2 zip; the server and the folder are the ones
that https://archive.org/metadata/calendar00regi names (meta/metadata.json).  The jp2 files are numbered from 0001,
the leaves from 0: leaf N is file N+1 (leaf 17, which I have from 5 December, came back for file 0018, byte for
byte the same size).  One request a leaf, four seconds apart, a plain client name.
usage: fetch_pages_b.py METADATA.json OUTDIR LEAF [LEAF ...]"""
import sys, os, json, time, urllib.request, urllib.parse
m = json.load(open(sys.argv[1])); out = sys.argv[2]; server, d = m['server'], m['dir']; assert server.endswith('.archive.org') and d.endswith('/calendar00regi')
for i, n in enumerate(int(a) for a in sys.argv[3:]):
    p = os.path.join(out, 'leaf%04d.jpg' % n)
    if os.path.exists(p): print('leaf %d: there already (%d bytes)' % (n, os.path.getsize(p))); continue
    if i: time.sleep(4)
    q = urllib.parse.urlencode({'zip': d + '/calendar00regi_jp2.zip', 'file': 'calendar00regi_jp2/calendar00regi_%04d.jp2' % (n + 1), 'id': 'calendar00regi', 'scale': '1'})
    b = urllib.request.urlopen(urllib.request.Request('https://%s/BookReader/BookReaderImages.php?%s' % (server, q), headers={'User-Agent': 'research-script/1.0'}), timeout=180).read()
    assert b[:2] == b'\xff\xd8', 'leaf %d: not a JPEG' % n; open(p, 'wb').write(b); print('leaf %d: %d bytes' % (n, len(b)))
