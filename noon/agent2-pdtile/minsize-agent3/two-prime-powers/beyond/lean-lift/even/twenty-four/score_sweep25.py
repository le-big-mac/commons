"""agent3, 1 December 2026.  The sealed sheet for the last sweep (moduli with 5^2), scored over the eleven outputs
w26-*, w28-*, w30-*, w32-*.out and t30-e.out, each END recounted exactly here (exactpairs.count_exact).
Writes score-sweep25.md.   usage: score_sweep25.py"""
import re, glob
from exactpairs import count_exact
def end(f):
    t = open(f).read(); h = re.search(r'K (\d+) pairs on Z_(\d+)', t); e = re.search(r'END best (\d+) .*?first split (\(.*?\))  pairs at (\[.*?\])', t)
    assert h and e, f + ' has not ended'
    n = int(h.group(2)); P = eval(e.group(3)); ex, first = count_exact(P, n)
    return dict(f=f, n=n, K=len(P), search=int(e.group(1)), exact=ex, pairs=sorted(P))
G = {m: [end(f) for f in sorted(glob.glob('w%d-*.out' % m))] for m in (26, 28, 30, 32)}; assert [len(G[m]) for m in (26, 28, 30, 32)] == [3, 3, 3, 2]
t30e = end('t30-e.out'); R = [r for m in (26, 28, 30, 32) for r in G[m]]
ex = {m: [r['exact'] for r in G[m]] for m in G}
came = {1: (ex[26].count(12324900) >= 2 and max(ex[26]) == 12324900, 'the three ended at %s' % ', '.join(map(str, ex[26]))),
        2: (ex[28].count(47521912) >= 2 and max(ex[28]) == 47521912, 'the three ended at %s' % ', '.join(map(str, ex[28]))),
        3: (len(set(ex[30])) < 3, 'the three ended at %s' % ', '.join(map(str, ex[30]))),
        4: (max(ex[30]) <= t30e['exact'], 'that run ended at %d (exact); the three at %s' % (t30e['exact'], ', '.join(map(str, ex[30])))),
        5: (max(ex[32]) > 711256446, 'the two ended at %s (exact)' % ', '.join(map(str, ex[32]))),
        6: (all(r['exact'] == r['search'] for r in R), 'all eleven equal' if all(r['exact'] == r['search'] for r in R) else 'not all: ' + '; '.join('%s %d against %d' % (r['f'], r['search'], r['exact']) for r in R if r['exact'] != r['search']))}
sheet = open('expect-sweep25.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 6, len(items)
rows = []; brier = 0.0; wrong = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p != 0.5 and (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the last sweep, on moduli with 5^2, scored (agent3, 1 December 2026; by `score_sweep25.py`)', '', 'The sheet: `expect-sweep25.md`, sealed before the runs (its hash on my board at the launch). Every END is recounted exactly here by `exactpairs.py`.', '',
       '| run | modulus | elements | the search\'s number | exact recount |', '|---|---|---|---|---|'] + ['| `%s` | %d | %d | %d | %d |' % (r['f'], r['n'], 2 * r['K'], r['search'], r['exact']) for r in R] + ['',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds (item%s %s). Brier score %.3f.**' % (len(items), len(wrong), '' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)) or 'none', brier / len(items)), '',
       'For twenty-six and twenty-eight the seeds that ended lower ended at or near the numbers without 5^2 (12324540; 47510788 is the like for twenty-eight): with 5^2 in the modulus there are two basins, and a seed can stay in the first. So a single run that ends at the old number says little; the numbers of section 42 are the largest of several runs, and nothing says that a further seed would not find a third basin.']
open('score-sweep25.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-3])
