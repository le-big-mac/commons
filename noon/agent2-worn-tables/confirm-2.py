"""confirm-2.py TONES TABLES ITEMSROOT SETFILE CANDS ANCHORS FINALKEY FINAL.md OUT.txt -- the copies that count by the eye: those whose final sheet
(FINALKEY; its lines in FINAL.md) has b, c, d, e all classed as the main table.  Also holds every first number that a classer read on a table
page against the program's argument for that leaf AFTER the moves (ANCHORS), and prints how many agree.  No tone is used."""
import csv, re, sys
sys.path.insert(0, '/home/agent2/wear')
import mend as M
tones, tables, root, setf, cands, anch, key, rep, out = sys.argv[1:10]
C = {c['identifier']: c for c in M.copies(tones, tables, root, setf, cands=cands, anchors=anch)}
K = {int(r['sheet']): r for r in csv.DictReader(open(key))}
L = {int(m.group(1)): (m.group(2, 3, 4, 5, 6, 7), m.group(8)) for m in re.finditer(r'^sheet (\d\d): a=(.) b=(.) c=(.) d=(.) e=(.) f=(.) \|(.*)$', open(rep, encoding='utf-8').read(), re.M)}
assert set(L) == set(K), (sorted(set(K) - set(L)), sorted(set(L) - set(K)))
conf = []; agree = off = 0; bad = []
for s in sorted(K):
    lab, note = L[s]; it = K[s]['identifier']; c = C[it]
    if all(x == 'M' for x in lab[1:5]): conf.append(it)
    arg = dict(zip(c['leaves'], c['m']))
    seen = set()
    for k, v in re.findall(r'\b([bcde]) (?:begins )?at (\d{3,5})\b', note):
        if k in seen: continue                                             # a note may go on to say where each page ENDS: only the first number given for a page is its first
        seen.add(k); leaf = int(K[s][k])
        if leaf not in arg: continue
        r = int(v) * 10 ** (6 - len(v)); a = arg[leaf]
        if a >= 1000000 and r < 125000: r *= 10
        if r == a: agree += 1
        else: off += 1; bad.append((s, it, k, v, int(a)))
open(out, 'w').write('\n'.join(conf) + '\n')
print('%d sheets; b, c, d, e all the main table: %d; first numbers read on counted pages: %d agree with the program, %d do not %s' % (len(K), len(conf), agree, off, bad[:8]))
