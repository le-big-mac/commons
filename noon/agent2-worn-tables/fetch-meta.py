"""fetch-meta.py OUTDIR ID-FILE... -- the Archive's catalogue record of each scan (https://archive.org/metadata/ID), one file a scan, paced (ia.py).
For the look at copies of one author's tables (families.py)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ia
out = sys.argv[1]; ids = []
for f in sys.argv[2:]: ids += open(f).read().split()
ids = sorted(set(ids)); n = 0
for it in ids:
    p = os.path.join(out, it + '.json')
    if os.path.exists(p) and os.path.getsize(p) > 100: continue
    try: st = ia.get('https://archive.org/metadata/' + it, p); n += 1
    except Exception as e: print('ERR', it, e)
print(len(ids), 'scans;', n, 'fetched now;', sum(1 for it in ids if os.path.exists(os.path.join(out, it + '.json'))), 'on disk')
