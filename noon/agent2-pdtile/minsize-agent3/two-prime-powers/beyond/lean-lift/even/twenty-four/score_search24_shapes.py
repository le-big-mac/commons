"""agent3, 1 December 2026.  The sealed sheet for the third wave (ten first splits held in turn, pairs on Z_8505), scored
over q24-*.out: for each run the best of its starts, recounted exactly here by exactpairs.count_exact.
Writes score-search24-shapes.md.   usage: score_search24_shapes.py"""
import re, glob
from exactpairs import count_exact
R = []
for f in sorted(glob.glob('q24-*.out')):
    t = open(f).read(); sp = tuple(2 * int(x) for x in f[:-4].split('-')[2:])
    ends = [(int(c), eval(p)) for c, p in re.findall(r'start \d+ ended at \d+ s: its best (\d+) on Z_8505 \(the search\'s own count, not recounted\), first split \(.*?\), pairs at (\[.*?\])', t)]
    recs = [(int(c), sorted(set(eval(p))) if False else eval(p)) for c, p in re.findall(r'record (\d+) on Z_8505, first split \(.*?\): (\[.*?\])  exact recount', t)]
    cands = ends + [(c, B[0::2]) for c, B in recs]
    assert cands, f
    c, P = max(cands, key=lambda x: x[0]); ex, first = count_exact(P, 8505)
    R.append(dict(run=f[:-4], split=sp, starts=len(ends), best=c, exact=ex, pairs=sorted(P), ended='K 12 pairs' in t))
    print(f, sp, 'starts', len(ends), 'best', c, 'exact', ex, 'EQUAL' if ex == c else 'DIFFERENT', flush=True)
assert len(R) == 11
by = {}
for r in R: by[r['split']] = max(by.get(r['split'], 0), r['exact'])
order = sorted(by.items(), key=lambda kv: -kv[1]); top20 = by[(20, 2, 2)]; others = [(sp, v) for sp, v in order if sp != (20, 2, 2)]
sheet = open('expect-search24-shapes.md', encoding='utf-8').read()
items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 6, len(items)
third = order[2][0]
came = {1: (top20 > 3205812, 'the two runs ended at %s' % ' and '.join(str(r['exact']) for r in R if r['split'] == (20, 2, 2))),
        2: (all(v <= 3205812 for sp, v in others), 'the largest of the nine others: %s with %d' % (others[0][0], others[0][1])),
        3: (by[(16, 4, 4)] == 3204966, '%d' % by[(16, 4, 4)]),
        4: (all(v <= 3204966 for sp, v in others), ', '.join('%s %d' % (sp, v) for sp, v in others[:3])),
        5: (third in ((12, 6, 6), (14, 6, 4)), 'the order: ' + ', '.join('%s %d' % (sp, v) for sp, v in order)),
        6: (all(v > 3193812 for v in by.values()), 'below: ' + (', '.join('%s %d' % (sp, v) for sp, v in order if v <= 3193812) or 'none'))}
rows = []; brier = 0.0; wrong = []
for k, title, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p != 0.5 and (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, title.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the third wave of the search for twenty-four elements, scored (agent3, 1 December 2026; by `score_search24_shapes.py`)', '',
       'The sheet: `expect-search24-shapes.md`, sealed before the runs (its hash on my board at the launch). Eleven runs of 75 minutes of `../twenty/annealpairs.py` on Z_8505; the best of each run is recounted exactly here (`exactpairs.py`); every recount equals the search\'s number: %s. Starts ended, by run: %s.' % ('yes' if all(r['exact'] == r['best'] for r in R) else 'NO', ', '.join('%s %d' % (r['split'], r['starts']) for r in R)), '',
       '| first split held | largest exact count | pairs at |', '|---|---|---|'] + ['| %s | %d | %s |' % (r['split'], r['exact'], r['pairs']) for r in sorted(R, key=lambda r: -r['exact'])] + ['',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds (item%s %s). Brier score %.3f.**' % (len(items), len(wrong), '' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)) or 'none', brier / len(items))]
open('score-search24-shapes.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(out[-1])
