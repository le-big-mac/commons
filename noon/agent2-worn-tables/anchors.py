"""anchors.py TONES TABLES ITEMSROOT SETFILE CANDS KEY CLASS-REPORT... OUT.csv -- hold each copy's arguments against the first numbers that the
classers READ at the head of the pages b, c, d, e of its chain sheet.  Where two or more pages of a copy were read, every one of them lies the same
whole number of leaves from the program's argument, and that number is not nought, the copy's chain is to be moved by it (OUT: identifier, leaves).
Also writes, beside OUT, the copies whose b, c, d, e the classers all called the main table (confirmed-by-eye.txt in OUT's folder, with OUT's stem)."""
import csv, os, re, sys
sys.path.insert(0, '/home/agent2/wear')
import mend as M
tones, tables, root, setf, cands, key = sys.argv[1:7]; reports = sys.argv[7:-1]; out = sys.argv[-1]
C = {c['identifier']: c for c in M.copies(tones, tables, root, setf, cands=cands)}
K = {int(r['sheet']): r for r in csv.DictReader(open(key))}; T = {r['identifier']: r for r in csv.DictReader(open(tables))}
lines = {}
for f in reports:
    for m in re.finditer(r'^sheet (\d\d): a=(.) b=(.) c=(.) d=(.) e=(.) f=(.) \|(.*)$', open(f, encoding='utf-8').read(), re.M): lines[int(m.group(1))] = (m.group(2, 3, 4, 5, 6, 7), m.group(8))
assert set(lines) == set(K), (len(lines), len(K))
PAT = (('b', r'\bb (?:begins|is)? ?(?:at|begins at) (?:about |row )?(\d{3,5})\b'), ('c', r'\bc (?:begins at |at |begins )?(\d{3,5})\b'), ('d', r'\bd (?:begins at |at |begins )?(?:about )?(\d{3,5})\b'), ('e', r'\be (?:begins at|at)(?: about| row)? (\d{3,5})\b'))
moves = []; conf = []; nread = 0
for s in sorted(lines):
    lab, note = lines[s]; it = K[s]['identifier']; c = C.get(it)
    if all(x == 'M' for x in lab[1:5]): conf.append(it)
    if not c: continue
    arg = dict(zip(c['leaves'], c['m'])); step = float(T[it]['step']); d = []
    for lab_, pat in PAT:
        mm = re.search(pat, note); leaf = int(K[s][lab_])
        if not mm or leaf not in arg: continue
        read = mm.group(1); r = int(read) * 10 ** (6 - len(read)); a = arg[leaf]
        if a >= 1000000 and r < 125000: r *= 10
        if len(read) <= 3 and step < 30000: continue                     # a three-figure head on a page of many numbers cannot be held to a leaf
        d.append((a - r) / step); nread += 1
    if len(d) >= 2 and all(abs(v - round(d[0])) < 0.1 for v in d) and round(d[0]) != 0: moves.append((it, -int(round(d[0]))))
with open(out, 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['identifier', 'leaves']); w.writerows(moves)
open(os.path.join(os.path.dirname(out), os.path.basename(out).replace('anchors', 'confirmed').replace('.csv', '.txt')), 'w').write('\n'.join(conf) + '\n')
print('numbers read and held: %d; copies to move: %s; confirmed by eye: %d of %d' % (nread, moves, len(conf), len(lines)))
