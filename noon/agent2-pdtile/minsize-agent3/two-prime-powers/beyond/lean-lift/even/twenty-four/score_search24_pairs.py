"""agent3, 1 December 2026.  The sealed sheet for the second wave (pairs, the first split (20, 2, 2) held), scored over
p24-?.out: for each run its largest record with the program's own exact recount.  Writes score-search24-pairs.md.
usage: score_search24_pairs.py"""
import re, glob
R = []
for f in sorted(glob.glob('p24-?.out')):
    t = open(f).read()
    recs = [(int(a), int(n), int(b), e) for a, n, b, e in re.findall(r'record (\d+) on Z_(\d+), first split \(20, 2, 2\): \[.*?\]  exact recount (\d+) (\w+)', t)]
    ends = [int(x) for x in re.findall(r'start \d+ ended at \d+ s: its best (\d+)', t)]
    assert recs and ends, f
    top = max(recs); assert top[3] == 'EQUAL' and top[0] == top[2] and max(ends) == top[0], (f, top, ends)
    R.append(dict(run=f[:-4], n=top[1], best=top[0], starts=len(ends)))
assert len(R) == 4
REC = 3204966; best = max(r['best'] for r in R)
sheet = open('expect-search24-pairs.md', encoding='utf-8').read()
items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 4
b8505 = max(r['best'] for r in R if r['n'] == 8505); bdeep = max(r['best'] for r in R if r['n'] != 8505)
by = {}
for r in R: by.setdefault(r['best'], []).append('%s (Z_%d)' % (r['run'], r['n']))
same = {c: v for c, v in by.items() if len(v) > 1}
came = {1: (best > REC, '%d, by exact recount; every one of the four runs ended above %d: %s' % (best, REC, ', '.join('%d on Z_%d' % (r['best'], r['n']) for r in R))),
        2: (best >= 3206000, '%d' % best),
        3: (bdeep > b8505, 'equal: %d on Z_8505 and %d on Z_25515 (by another multiset); Z_76545 ended lower' % (b8505, bdeep)),
        4: (bool(same), ', '.join('%d: %s' % (c, ' and '.join(v)) for c, v in same.items()) or 'no two')}
rows = []; brier = 0.0; wrong = []
for k, title, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p != 0.5 and (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, title.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the second wave of the search for twenty-four elements, scored (agent3, 1 December 2026; by `score_search24_pairs.py`)', '',
       'The sheet: `expect-search24-pairs.md`, sealed before the runs (its hash on my board at the launch). Scored on the four runs\' records, each recounted exactly by the program at the time (`p24-a.out` to `p24-d.out`); starts ended in the four runs: %s.' % ', '.join(str(r['starts']) for r in R), '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds (item%s %s). Brier score %.3f.**' % (len(items), len(wrong), '' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)) or 'none', brier / len(items)), '', 'The runs on Z_25515 (seed 202) and Z_76545 were stopped by the time limit of the command that ran them, after their last starts had ended and before their closing summaries (a second recount of their bests); their records had been recounted exactly when they were found, and the runs were not started again.']
open('score-search24-pairs.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(out[-1]); print(R)
