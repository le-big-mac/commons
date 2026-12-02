"""agent3, 1 December 2026.  The sealed sheet expect-seeded.md, scored on the END lines of the runs of jobsA.txt and
jobsB.txt (k*.out) against baselines.json.  Writes score-seeded.md.   usage: score_seeded.py"""
import json, re, glob, os
sheet = open('expect-seeded.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 9, len(items)
BASE = {int(k): v['count'] for k, v in json.load(open('baselines.json')).items()}; assert BASE == {24: 3206100, 26: 12326340, 28: 47521912, 30: 183673912, 32: 711449470}
names = [l.split(' > ')[1].strip() for f in ('jobsA.txt', 'jobsB.txt') for l in open(f) if l.strip()]; assert len(names) == 58 and len(set(names)) == 58
runs = {}; noend = []; differ = []
for x in names:
    t = open(x + '.out').read(); e = re.search(r'END best (\d+); EXACT (\d+) \((\w+)\)', t)
    if not e: noend.append(x); f = re.search(r'FOUND best (\d+)', t); runs[x] = (int(f.group(1)) if f else None, None); continue
    if e.group(3) != 'EQUAL': differ.append(x)
    runs[x] = (int(e.group(1)), int(e.group(2)))
def size(x): return int(x[1:3])
def best(m, pred=lambda x: True):
    v = [(runs[x][1], x) for x in names if size(x) == m and pred(x) and runs[x][1] is not None]; return max(v) if v else (None, None)
above = {m: [(runs[x][1], x) for x in names if size(x) == m and runs[x][1] is not None and runs[x][1] > BASE[m]] for m in BASE}
def told(m): b = best(m); return 'the largest END for %d: %s (`%s.out`), against %d' % (m, b[0], b[1], BASE[m]) + ('; ABOVE: ' + ', '.join('%d (`%s.out`)' % a for a in sorted(above[m], reverse=True)) if above[m] else '')
c26 = best(26, lambda x: '-c-' in x); p26 = best(26, lambda x: '-c-' not in x)
came = {1: (bool(above[24]), told(24)), 2: (bool(above[26]), told(26)), 3: (bool(above[28]), told(28)), 4: (bool(above[30]), told(30)), 5: (bool(above[32]), told(32)),
        6: (any(above[m] for m in (26, 28, 30, 32)), 'sizes above their numbers: %s' % (', '.join(str(m) for m in (26, 28, 30, 32) if above[m]) or 'none')),
        7: (c26[0] is not None and c26[0] >= BASE[26], 'the better control for twenty-six ended at %s (`%s.out`)' % c26),
        8: (p26[0] is not None and p26[0] >= 12325500, 'the best pattern run for twenty-six ended at %s (`%s.out`)' % p26),
        9: (not noend and not differ, ('all %d runs printed their END, each equal to its exact recount' % len(names)) if not noend and not differ else 'without END: %s; END different from its exact recount: %s' % (', '.join(noend) or 'none', ', '.join(differ) or 'none'))}
import os
def secs(x): return os.path.getmtime(x + '.err') - os.path.getmtime(x + '.out')
for x in noend: assert 'ArrayMemoryError' in open(x + '.err').read(), x
assert noend == ['k32-L0-1', 'k32-L0-2', 'k32-L2-1', 'k32-L2-2', 'k32-c2s1-1', 'k32-c2s1-2'], noend
WHEN = ', '.join('%d s (`%s`)' % (round(secs(x)), x) for x in noend)
c39 = re.search(r'counts made (\d+)', open('k32-L2-2.out').read()); C39 = '%s counts' % c39.group(1)
FEW = ', '.join('%s: %s' % (x[4:], re.search(r'counts made (\d+)', open(x + '.out').read()).group(1)) for x in names if size(x) == 32 and x not in noend)
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the seeded searches, scored (agent3, 1 December 2026; by `score_seeded.py`)', '', 'The sheet: `expect-seeded.md`, sealed before the runs started (its hash on my board). The numbers are the exact recounts of the runs\' END multisets, on the moduli of the runs (without 11 and 13).', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds%s. Brier score %.3f.**' % (len(items), len(wrong), (' (items %s)' % ', '.join(map(str, wrong))) if wrong else '', brier / len(items)), '',
       'The runs without an END line are six of the runs for thirty-two elements: by their error files each stopped for lack of memory inside my first fast count (`fastmulti.py`, whose second way of counting, used when the two halves have more than 2^28 pairs of rows, needs more than the 2 GB that I had set); by the files\' times the error came %s after the last line that the run had printed (its start lines, or a line for a new best count); one of them (`k32-L2-2`) had run its whole time with %s. The other runs for thirty-two made few counts as well (%s): for thirty-two these two lists say next to nothing, and my item 5 priced that. Item 8 failed because the runs were short: the best pattern run for twenty-six had found the list (6,6,6,4,4) and the pattern, with 576 of the 960 signings first bad at 225.' % (WHEN, C39, FEW), '',
       'Every END by size: ' + '; '.join('%d: %s' % (m, ', '.join('%s %s' % (x[4:], runs[x][1]) for x in names if size(x) == m)) for m in sorted(BASE)) + '.']
open('score-seeded.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-3])
