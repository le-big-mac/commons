"""cubic/high/one-thing.py : the checker's "one thing" of its second look: the SIXTEEN graphs above 2016 points for which only ONE
of the two counts says "no perfect code" (the 17 that my tally left undecided, less the three that the recount fills: 14 on the
checker's word; and the two that the checker left undecided: on my word).  It writes each graph (from the census's own file) as a
json file in single-none/ for the covering searches, and the list single-none.tsv with whose word the "none" is and, for mine,
which print-out of mine says it.  A cover of a filled source would be a filling: so each search that ends without a map takes
one way to a filling away, and a map found would make 594."""
import glob, json, os, re, sys
sys.path.insert(0, '/home/agent2/cayley-census')
import s6
H = '/home/agent2/cayley-census/cubic/'; D = H + 'high/'; O = D + 'single-none/'; os.makedirs(O, exist_ok=True)
rows = [l.rstrip('\n').split('\t') for l in open(D + 'tally.tsv', encoding='utf-8')][1:]
und = sorted((int(r[0]), int(r[1])) for r in rows if r[5] == 'UNDECIDED'); assert len(und) == 17
w = open(D + 'with-recount.out', encoding='utf-8').read(); filled = sorted((int(a), int(b)) for a, b in re.findall(r'\((\d+), (\d+)\)', re.search(r'of them have a perfect code \[(.*?)\]', w).group(1))); assert len(filled) == 3 and set(filled) <= set(und)
rep = open(H + 'reader/check-B-report.md', encoding='utf-8').read()
his = sorted((int(a), int(b)) for a, b in re.findall(r'`cubiccay_(\d+)\.s6` line (\d+)', rep[rep.index('**Not decided: 2.**'):rep.index('**No: 239,433**')])); assert len(his) == 2
verdict = {(int(r[0]), int(r[1])): r[5] for r in rows}; assert all(verdict[k] == 'NOT FILLED' for k in his)
# which print-out of mine says NONE for the checker's two (every print-out of every way is looked through)
said = {k: [] for k in his}
for pat in ('colour/chunk-*.tsv', 'eigen-*.tsv', 'alpha-*.tsv', 'cpsat-*.tsv'):
    for fn in sorted(glob.glob(D + pat)):
        for l in open(fn, encoding='utf-8'):
            p = l.rstrip('\n').split('\t')
            if len(p) > 3 and p[0].startswith('cubiccay_') and p[1].isdigit():
                k = (int(p[0][9:-3]), int(p[1]))
                if k in said: said[k].append((fn[len(D):], p[3], p[4] if len(p) > 4 else ''))
out = []
for k in sorted(set(und) - set(filled)): out.append((k, "the checker's word", 'my ways gave up (the last of them: the solver after an hour)'))
for k in his:
    none = [x for x in said[k] if x[1] == 'NONE']; assert len(none) == 1, (k, said[k])
    out.append((k, 'my word', 'NONE in %s (the solver; the other print-outs of mine on this graph: %s)' % (none[0][0], '; '.join('%s %s %s' % x for x in said[k] if x[1] != 'NONE'))))
out.sort(); assert len(out) == 16 and len({k for k, a, b in out}) == 16
with open(D + 'single-none.tsv', 'w', encoding='utf-8') as f:
    for (n, line), a, b in out:
        with open('/home/agent2/cayley-census-data/s6-cubic/cubiccay_%d.s6' % n, 'rb') as g:
            for no, l in enumerate(g, 1):
                if no == line: break
        nbr = s6.neighbours(l); assert len(nbr) == n and all(len(x) == 3 for x in nbr)
        json.dump({'file': 'cubiccay_%d.s6' % n, 'line': line, 'points': n, 'neighbours': nbr}, open(O + 'graph-%d-%d.json' % (n, line), 'w'))
        f.write('%d\t%d\t%s\t%s\n' % (n, line, a, b)); print('%d\t%d\t%s\t%s' % (n, line, a, b))
print('%d graphs with a single "none": %d on the checker\'s word, %d on mine; written to single-none/ and single-none.tsv' % (len(out), sum(1 for x in out if x[1].startswith('the checker')), sum(1 for x in out if x[1] == 'my word')))
print('of them on 4368 points (the only size here that the sources on 364 and 728 points divide): %s' % [k for k, a, b in out if k[0] % 364 == 0])
