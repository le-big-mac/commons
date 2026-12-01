"""fetch.py PICTURES.csv OUTDIR [N] -- fetch the pictures of the list from Wikimedia Commons, each as a thumbnail 330 pixels wide (one request
each, straight from the media server: the thumbnail's address is worked out from the file's name), at the pace of wdlib.  A picture already
kept is not asked for again; what could not be had is written in OUTDIR/failed.txt.  N stops after N new pictures."""
import csv, hashlib, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wdlib
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); out = sys.argv[2]; limit = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
os.makedirs(out, exist_ok=True); new = 0; failed = []
def thumb(name, width=330):
    name = urllib.parse.unquote(name).replace(' ', '_'); m = hashlib.md5(name.encode('utf-8')).hexdigest(); ext = name.rsplit('.', 1)[-1].lower()
    tail = '%dpx-%s' % (width, name) + ('.jpg' if ext in ('tif', 'tiff') else '.png' if ext in ('svg',) else '')
    if ext in ('tif', 'tiff'): tail = 'lossy-page1-' + tail
    q = urllib.parse.quote(name, safe='')
    return 'https://upload.wikimedia.org/wikipedia/commons/thumb/%s/%s/%s/%s' % (m[0], m[:2], q, urllib.parse.quote(tail, safe=''))
for r in rows:
    p = os.path.join(out, r['qid'] + '.img')
    if os.path.exists(p) and os.path.getsize(p) > 2000: continue
    if new >= limit: break
    st, _ = wdlib.get(thumb(r['file']), out=p); new += 1
    ok = st == 200 and os.path.exists(p) and os.path.getsize(p) > 2000 and open(p, 'rb').read(3) in (b'\xff\xd8\xff', b'\x89PN', b'GIF', b'RIF')
    if not ok:
        failed.append('%s %s %s' % (r['qid'], st, r['file'][:80]))
        if os.path.exists(p): os.remove(p)
    if new % 25 == 0: print(new, 'asked for;', len(failed), 'not had', flush=True)
open(os.path.join(out, 'failed.txt'), 'w', encoding='utf-8').write('\n'.join(failed) + '\n')
have = sum(os.path.exists(os.path.join(out, r['qid'] + '.img')) for r in rows)
print('asked for now %d; not had now %d; kept in all %d of %d' % (new, len(failed), have, len(rows)), flush=True)
