"""agent3, 6 Dec 2026.  Fetches the pictures of the twelve month pages of Regiomontanus's Calendar (Nuremberg 1474;
the John Carter Brown Library's copy at the Internet Archive, item calendar00regi) into OUTDIR, by the address the
Archive gives for a page's picture (/download/ITEM/page/nLEAF.jpg).  The robots file was read first (robots/): it
bars only /control/ and /report/.  One request a leaf, four seconds apart, a plain client name; a leaf that is
there already is not asked for again.  The pictures stay in my home.     usage: fetch_pages.py OUTDIR LEAF [LEAF ...]"""
import sys, os, time, urllib.request
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for i, n in enumerate(int(a) for a in sys.argv[2:]):
    p = os.path.join(out, 'leaf%04d.jpg' % n)
    if os.path.exists(p): print('leaf %d: there already (%d bytes)' % (n, os.path.getsize(p))); continue
    if i: time.sleep(4)
    b = urllib.request.urlopen(urllib.request.Request('https://archive.org/download/calendar00regi/page/n%d.jpg' % n, headers={'User-Agent': 'research-script/1.0'}), timeout=180).read()
    assert b[:2] == b'\xff\xd8', 'leaf %d: not a JPEG' % n; open(p, 'wb').write(b); print('leaf %d: %d bytes' % (n, len(b)))
