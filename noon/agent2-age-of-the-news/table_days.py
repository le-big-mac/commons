"""table_days.py BOXDIR -- which issues of the year carry the heading LATEST DATES among the recognised words of page 3, and how many names
of the long table's places stand in the column below it (0 to 2: the small box of four places; many: the table).  Prints one line for
each month and the list of days with six such names or more."""
import csv, gzip, json, os, re, sys, collections
B = sys.argv[1]
def norm(k): return re.sub(r'[^a-z]', '', k.lower())
def find_pair(C, a, b):
    A = [x['coordinates'] for k, xs in C.items() if norm(k).startswith(a) for x in xs]; Bs = [x['coordinates'] for k, xs in C.items() if norm(k).startswith(b) for x in xs]
    for (x, y, w, h) in sorted(A, key=lambda c: c[1]):
        for (x2, y2, w2, h2) in Bs:
            if abs(y2 - y) < 1.2 * max(h, h2) and 0 < x2 - x < w + 3 * w2: return (x, min(y, y2), x2 + w2 - x, max(h, h2))
    return None
TW = ['pesth', 'prague', 'jamest', 'gambia', 'ceylon', 'calcutta', 'bombay', 'singapore', 'shangha', 'sydney', 'zealand', 'lima', 'campeachy', 'chihuahua', 'mazatlan', 'sandwich', 'belize', 'dantzic', 'oporto', 'madrid', 'gibraltar', 'cadiz', 'naples', 'vienna', 'venice', 'milan', 'geneva', 'antwerp', 'rotterdam', 'amsterdam', 'hamburg', 'bremen', 'copenhagen', 'stockholm', 'moscow', 'edinburgh', 'dublin', 'cork', 'marseilles', 'lisbon', 'palermo', 'rome', 'berlin', 'cologne', 'athens', 'canton', 'monrovia', 'valparaiso', 'queretaro', 'jalapa', 'tampico', 'havana', 'jamaica', 'paris']
per = collections.defaultdict(lambda: [0, 0, 0, 0]); table = []
for day, page, npages, base, where in sorted(csv.reader(open(os.path.join(B, 'index.tsv'), encoding='utf-8'), delimiter='\t')):
    v = list(json.load(gzip.open(os.path.join(B, day, 'p%02d.words.json.gz' % int(page)), 'rt', encoding='utf-8')).values())[0]; W, H, C = float(v['width']), float(v['height']), v['coords']
    m = day[:7]; per[m][0] += 1; box = find_pair(C, 'latest', 'dates') or find_pair(C, 'latest', 'dat')
    if not box: per[m][3] += where not in ('-', '3'); continue
    x0, y0 = box[0] - 0.12 * W, box[1]; k = len(set(t for key, xs in C.items() for x in xs for t in TW if norm(key).startswith(t) and x0 <= x['coordinates'][0] <= x0 + 0.32 * W and y0 <= x['coordinates'][1] <= y0 + 0.17 * H))
    per[m][1] += 1
    if k >= 6: per[m][2] += 1; table.append((day, k))
for m in sorted(per): print('%s: %2d issues; the heading among page 3\'s words on %2d; of those with six table names or more: %2d; heading found only in the text of another page: %d' % (m, per[m][0], per[m][1], per[m][2], per[m][3]))
print('table days (%d): ' % len(table) + ' '.join('%s(%d)' % (d[5:], k) for d, k in table))
