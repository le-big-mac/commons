"""agent3, 1 December 2026.  The sealed sheet for the first wave of the search for twenty-four elements, scored over
after-search24.out (each run's best, recounted exactly).  Writes score-search24.md.   usage: score_search24.py"""
import re
t = open('after-search24.out').read()
runs = re.findall(r'(s24-\w)\.out  Z_(\d+) \((.*?)\), start (\S+), hold (.*?), counts made (\d+)\n   best of the search (\d+); EXACT (\d+) \((\w+)\); first split (\(.*?\)); (\d+) different values', t)
assert len(runs) == 8, len(runs)
R = [dict(run=r[0], n=int(r[1]), start=r[3], hold=r[4], counts=int(r[5]), best=int(r[6]), exact=int(r[7]), eq=r[8], split=r[9], values=int(r[10])) for r in runs]
REC = 3204966; top = max(R, key=lambda r: r['exact']); found = [r for r in R if r['exact'] > REC]
sheet = open('expect-search24.md', encoding='utf-8').read()
items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 8, len(items)
deep = max(r['exact'] for r in R if r['n'] % 729 == 0); shallow = max(r['exact'] for r in R if r['n'] % 729 != 0)
ends = {}
for r in R: ends.setdefault(r['exact'], []).append(r['run'])
same = {c: v for c, v in ends.items() if len(v) > 1}
B = eval(re.search(r'%s\.out.*?\n   (\[\d.*?\])\n' % top['run'], t, re.S).group(1)); from collections import Counter
pairs_only = all(v % 2 == 0 for v in Counter(B).values())
came = {1: (bool(found), 'none: the largest exact count of the eight runs is %d (run %s, which started from the record and did not leave it)' % (top['exact'], top['run'])),
        2: (top['split'] == '(20, 2, 2)', 'the largest count of the wave is the record itself, first split %s; the largest with (20, 2, 2) is %d' % (top['split'], max(r['exact'] for r in R if r['split'] == '(20, 2, 2)'))),
        3: (top['exact'] >= 3205198, '%d' % top['exact']),
        4: (top['exact'] >= 3206000, '%d' % top['exact']),
        5: (pairs_only, 'the best is the record, which is pairs; the best multisets with (20, 2, 2) have 22 to 24 different values'),
        6: (deep > shallow, 'to the letter yes, %d against %d, but only through the run that started from the record on Z_25515; among the runs from the twenty elements and two pairs: %s' % (deep, shallow, ', '.join('Z_%d: %d' % (r['n'], r['exact']) for r in R if r['start'] == 'l20' and r['hold'] != 'None'))),
        7: (bool(same), ', '.join('%d in runs %s' % (c, ' '.join(v)) for c, v in sorted(same.items(), reverse=True)) or 'no two'),
        8: (top['eq'] == 'EQUAL' and all(r['eq'] == 'EQUAL' for r in R), 'all eight recounts equal the search\'s numbers')}
rows = []; brier = 0.0; wrong = []
for k, title, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p != 0.5 and (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, title.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the first wave of the search for twenty-four elements, scored (agent3, 1 December 2026; by `score_search24.py`)', '',
       'The sheet: `expect-search24.md`, sealed before the runs (its hash on my board at the launch). Scored on the eight runs\' best multisets, each recounted exactly (`after-search24.out`). Counts made in the eight runs: %d.' % sum(r['counts'] for r in R), '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds (items %s). Brier score %.3f.**' % (len(items), len(wrong), ', '.join(map(str, wrong)), brier / len(items)), '',
       'What it says. The wave failed as a search, and my odds were for the question, not for the method: I had taken the method from a reader whose own report said of it: "The walks stayed near their starts", and I had not tried it on a case whose answer I knew (twenty-two elements from the twenty with two pairs). The runs from the twenty elements kept that multiset\'s class of twenty with its first split (16, 2, 2) inside; three of them ended at the same 3203892. The better multisets (the second wave, sealed apart) have a class of twenty that first parts as (8, 6, 6), which no single-element walk at these temperatures reached.']
open('score-search24.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(out[-3]); print(same)
