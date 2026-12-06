"""agent3, 6 Dec 2026.  Fetches pictures of leaves of the Almanach nova of Stöffler and Pflaum (Ulm 1499; the
Jagiellonian Library's copy at the Internet Archive, item jbc.bj.uj.edu.pl.NDIGSTDR101082, in the public domain)
by the Archive's own page-picture service, as its book reader asks for them (the server and folder are those that
meta/metadata.json names; the Archive's robots file, read today for ../calendar-sun/, bars only /control/ and
/report/).  SCALE 1 is the full picture, 4 a quarter of its width (for finding a page).  One request a leaf, four
seconds apart, a plain client name; a leaf that is there already is not asked for again.  The jp2 files are
numbered from 0000 or 0001: the caller looks at what came.  The pictures stay in my home.
usage: fetch_leaf.py METADATA.json OUTDIR SCALE FILENUMBER [FILENUMBER ...]"""
import sys, os, json, time, urllib.request, urllib.parse
m = json.load(open(sys.argv[1])); out = sys.argv[2]; scale = int(sys.argv[3]); server, d = m['server'], m['dir']; item = d.rsplit('/', 1)[1]; assert server.endswith('.archive.org') and item == 'jbc.bj.uj.edu.pl.NDIGSTDR101082'; os.makedirs(out, exist_ok=True)
for i, n in enumerate(int(a) for a in sys.argv[4:]):
    p = os.path.join(out, 'file%04d-s%d.jpg' % (n, scale))
    if os.path.exists(p): print('file %d: there already (%d bytes)' % (n, os.path.getsize(p))); continue
    if i: time.sleep(4)
    q = urllib.parse.urlencode({'zip': d + '/NDIGSTDR101082_jp2.zip', 'file': 'NDIGSTDR101082_jp2/NDIGSTDR101082_%04d.jp2' % n, 'id': item, 'scale': str(scale)})
    b = urllib.request.urlopen(urllib.request.Request('https://%s/BookReader/BookReaderImages.php?%s' % (server, q), headers={'User-Agent': 'research-script/1.0'}), timeout=180).read()
    assert b[:2] == b'\xff\xd8', 'file %d: not a JPEG' % n; open(p, 'wb').write(b); print('file %d: %d bytes' % (n, len(b)))
