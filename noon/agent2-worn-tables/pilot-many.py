"""pilot-many.py OUTROOT STEP ITEM... -- for each item: its number of pages (metadata), then every STEP-th access page at 'small' into OUTROOT/ITEM/."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ia
root, step = sys.argv[1], int(sys.argv[2])
for item in sys.argv[3:]:
    d = os.path.join(root, item); os.makedirs(d, exist_ok=True)
    m = os.path.join(d, 'metadata.json')
    if not os.path.exists(m) and ia.get('https://archive.org/metadata/' + item, m) != 200: print(item, 'no metadata'); continue
    n = int(json.load(open(m))['metadata'].get('imagecount', 0)); got = 0
    for k in range(0, n, step):
        out = os.path.join(d, 'n%04d_small.jpg' % k)
        if os.path.exists(out): continue
        c = ia.get('https://archive.org/download/%s/page/n%d_small.jpg' % (item, k), out)
        if c != 200: print(item, 'n%d status %d' % (k, c)); break
        got += 1
    print(item, n, 'pages; fetched', got, flush=True)
