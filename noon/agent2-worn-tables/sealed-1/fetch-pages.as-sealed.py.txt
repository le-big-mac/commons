"""fetch-pages.py PLAN.csv ROOT [FROM TO] -- fetch the planned leaves (items FROM..TO-1 of the plan's order of items; all without them) as JPEGs at
least 350 pixels wide (page/leafN_w350.jpg) into ROOT/ITEM/pages/leafNNNN.jpg.  An item whose page is refused (401, 403) is left alone and noted in
ROOT/ITEM/refused.txt; a leaf that is not there (404, 500) is skipped.  One line per item."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ia
plan, root = sys.argv[1], sys.argv[2]
items, leaves = [], {}
for r in csv.DictReader(open(plan)):
    if r['identifier'] not in leaves: items.append(r['identifier']); leaves[r['identifier']] = []
    leaves[r['identifier']].append(int(r['leaf']))
if len(sys.argv) > 4: items = items[int(sys.argv[3]):int(sys.argv[4])]
for it in items:
    d = os.path.join(root, it, 'pages'); os.makedirs(d, exist_ok=True); got = have = miss = 0
    if os.path.exists(os.path.join(root, it, 'refused.txt')): print(it, 'refused before', flush=True); continue
    for leaf in leaves[it]:
        out = os.path.join(d, 'leaf%04d.jpg' % leaf)
        if os.path.exists(out): have += 1; continue
        c = ia.get('https://archive.org/download/%s/page/leaf%d_w350.jpg' % (it, leaf), out)
        if c == 200: got += 1
        elif c in (401, 403):
            open(os.path.join(root, it, 'refused.txt'), 'w').write('status %d at leaf %d\n' % (c, leaf)); break
        else: miss += 1
    print(it, 'planned', len(leaves[it]), 'fetched', got, 'had', have, 'missing', miss, flush=True)
