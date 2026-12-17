"""cubic/high/make-with-recount.py : a SECOND tally for the graphs above 2016 points, in the folder with-recount/: my own tally (tally.tsv) with
the graphs that my ways left UNDECIDED given the blind recount's verdict (the checker's report, parts 2: its list of graphs with a
perfect code, by file and line; its two graphs not decided; every other graph of the 213 files it calls "no", having done every
file whole).  Nothing else is changed: where my ways have a verdict it stands.  It STOPS if the recount contradicts a verdict of
mine anywhere (a perfect code where I say none, or the other way round).
The scorer (score5000.py with-recount) can then say what the sealed sheet's lines come to WITH the recount, beside the score by
the letter, which rests on my print-outs alone.  For the covering line the graphs that only the recount fills are given to the
covering search in C from the census's own file (the search needs the graph, not the filling)."""
import json, os, re, subprocess, sys
sys.path.insert(0, '/home/agent2/cayley-census')
import s6
H = '/home/agent2/cayley-census/cubic/'; D = H + 'high/'; O = D + 'with-recount/'; os.makedirs(O, exist_ok=True)
rep = open(H + 'reader/check-B-report.md', encoding='utf-8').read(); yes = set()
for a, b, c, d in re.findall(r'(?m)^- `(cubiccay_(\d+)\.s6)` \((\d+)\): ([\d, ]+)$', rep):
    assert len(d.split(',')) == int(c); yes |= {(int(b), int(x)) for x in d.split(',')}
yes = {k for k in yes if k[0] > 2016}; und = {(int(a), int(b)) for a, b in re.findall(r'`cubiccay_(\d+)\.s6` line (\d+)', rep[rep.index('**Not decided: 2.**'):rep.index('**No: 239,433**')])}
assert len(yes) == 487 and len(und) == 2 and 'All 239,922 graphs were read' in rep
rows = [l.rstrip('\n').split('\t') for l in open(D + 'tally.tsv', encoding='utf-8')]; head, rows = rows[0], rows[1:]; assert len(rows) == 239922
clash = []; changed = {'FILLED': [], 'NOT FILLED': [], 'UNDECIDED': []}; out = []
for r in rows:
    k = (int(r[0]), int(r[1])); v = r[5]
    if v == 'FILLED' and k not in yes and k not in und: clash.append((k, 'mine FILLED, the recount none'))
    if v == 'NOT FILLED' and k in yes: clash.append((k, 'mine NOT FILLED, the recount a perfect code'))
    if v == 'UNDECIDED':
        v = 'FILLED' if k in yes else ('UNDECIDED' if k in und else 'NOT FILLED'); changed[v].append(k)
    out.append(r[:5] + [v] + r[6:])
assert not clash, ('THE RECOUNT CONTRADICTS MY VERDICTS', clash[:5])
open(O + 'tally.tsv', 'w', encoding='utf-8').write('\t'.join(head) + '\n' + ''.join('\t'.join(r) + '\n' for r in out))
# the covering word for every filled graph: mine from covers.tsv; the recount's own by the C search on the census's graph
cov = {tuple(int(x) for x in l.split('\t')[:2]): l.rstrip('\n').split('\t')[2] for l in open(D + 'covers.tsv', encoding='utf-8') if l.strip()}
new = sorted(changed['FILLED']); files = []
for n, line in new:
    with open('/home/agent2/cayley-census-data/s6-cubic/cubiccay_%d.s6' % n, 'rb') as f:
        for no, l in enumerate(f, 1):
            if no == line: break
    p = O + 'graph-%d-%d.json' % (n, line); json.dump({'file': 'cubiccay_%d.s6' % n, 'line': line, 'points': n, 'neighbours': s6.neighbours(l)}, open(p, 'w')); files.append(p)
if files:
    r = subprocess.run([sys.executable, '-I', H + 'covers-cox-c.py', '5000000'] + files, capture_output=True, text=True); assert r.returncode == 0, r.stderr[-300:]
    open(O + 'covers-cox-recount-only.by-c.out', 'w', encoding='utf-8').write(r.stdout)
    for n, l, w in re.findall(r'(?m)^cubiccay_(\d+)\.s6 line (\d+) \(\d+ points\): (covers|does NOT cover|GAVE UP) CVT\[28,6\]', r.stdout): cov[(int(n), int(l))] = w + ' CVT[28,6]'
F = sorted((int(r[0]), int(r[1])) for r in out if r[5] == 'FILLED'); assert all(k in cov for k in F), [k for k in F if k not in cov][:4]
open(O + 'covers.tsv', 'w', encoding='utf-8').write(''.join('%d\t%d\t%s\n' % (n, l, cov[(n, l)]) for n, l in F))
print('my tally left %d graphs undecided; with the recount: %d of them have a perfect code %s, %d have none, %d stay undecided %s; no verdict of mine is contradicted' % (sum(len(v) for v in changed.values()), len(changed['FILLED']), new, len(changed['NOT FILLED']), len(changed['UNDECIDED']), changed['UNDECIDED']))
print('filled graphs above 2016 points with the recount: %d; the recount-only ones and the Coxeter graph: %s' % (len(F), [(k, cov[k]) for k in new]))
