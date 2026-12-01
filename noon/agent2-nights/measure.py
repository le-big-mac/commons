"""measure.py PICTURES.csv IMGDIR OUT.csv -- the measures of colour.py for every picture of the list that has been fetched; one row each:
qid, kind, year, period, label, blue, green, warm, grey, L, b.  Pictures are read as data only (PIL), never run."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import colour
from PIL import Image
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); d = sys.argv[2]; out = []; missing = 0; bad = 0
for r in rows:
    p = os.path.join(d, r['qid'] + '.img')
    if not os.path.exists(p): missing += 1; continue
    try: m = colour.measures(Image.open(p))
    except Exception as e: bad += 1; continue
    out.append(dict(qid=r['qid'], kind=r['kind'], year=r['year'], period=r['period'], label=r['label'], **{k: '%.4f' % m[k] for k in ('blue', 'green', 'warm', 'grey', 'L', 'b')}))
with open(sys.argv[3], 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['qid', 'kind', 'year', 'period', 'label', 'blue', 'green', 'warm', 'grey', 'L', 'b']); w.writeheader(); w.writerows(out)
print('%d pictures measured; %d not fetched; %d could not be read' % (len(out), missing, bad))
