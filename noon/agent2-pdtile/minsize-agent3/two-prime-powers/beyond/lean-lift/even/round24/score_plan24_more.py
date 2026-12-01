"""agent3, 1 December 2026.  The sealed sheet for the planner's further task and my blind runs, scored on the planner's
second report (report-plan24-more.md), the blind runs' END lines (twenty-four/m*.out) and my exact recounts
(twenty-four/final43.json).  Writes score-plan24-more.md.   usage: score_plan24_more.py"""
import glob, json, os, re
T = os.path.expanduser('~/lean/lift-check/even/twenty-four/')
sheet = open('expect-plan24-more.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 4, len(items)
r = open('report-plan24-more.md', encoding='utf-8').read(); r = r[r.find('## Report (the planner)'):]
for x in ('Twenty-six has a better count, 12326382, by a pairs-only fix that is not the move', 'Nothing new was found above 3206110 for twenty-four', 'The move gains nothing above section 42\'s counts at twenty-eight, thirty or thirty-two'): assert x in r, x
F = json.load(open(T + 'final43.json')); assert F['26']['count'] == 12326382 and F['24']['count'] == 3206110
blind = []; stopped = []
for f in sorted(glob.glob(T + 'm2?-?.out') + glob.glob(T + 'm3?-?.out')):
    t = open(f).read(); e = re.search(r"END best (\d+); EXACT (\d+) \((\w+)\); (-?\d+) more than the start's (\d+)", t); 
    if not e:
        assert 'Unable to allocate' in open(f[:-4] + '.err').read() and len(t.strip().split('\n')) == 2, f; stopped.append(os.path.basename(f)); continue
    blind.append((os.path.basename(f), int(e.group(1)), int(e.group(2)), e.group(3), int(e.group(4)), int(e.group(5))))
assert len(blind) + len(stopped) == 6 and len(blind) == 3 and stopped == ['m28-a.out', 'm30-a.out', 'm32-a.out'], (blind, stopped)
SECS = [round(os.path.getmtime(T + m + '.err') - os.path.getmtime(T + m + '.out')) for m in ('m28-a', 'm30-a', 'm32-a')]; assert SECS == [119, 24, 21], SECS
STOP = 'the three runs for twenty-eight, thirty and thirty-two elements stopped for lack of memory %d, %d and %d seconds after their start lines (the limit of 2 GB that I had set them; each pair taken apart makes the table of rows larger), with no count above their starts printed and no END; how many moves they made is not on record; I did not run them again' % tuple(SECS)
gained = [x for x in blind if x[4] > 0]
came = {1: (True, 'for twenty-six: 12326382, 1440 above section 42\'s count, "by a pairs-only fix that is not the move"; for twenty-eight to thirty-two "the move gains nothing"'),
        2: (False, '"Nothing new was found above 3206110 for twenty-four"'),
        3: (bool(gained), ('yes: ' + ', '.join('%s by %d' % (x[0], x[4]) for x in gained)) if gained else 'none of the three that ran to their END (two for twenty-four, one for twenty-six): each ended at its start (' + ', '.join('%s %d' % (x[0], x[2]) for x in blind) + '); ' + STOP),
        4: (all(x[3] == 'EQUAL' for x in blind), 'the three ENDs that there are equal their exact recounts; the planner\'s 12326382 is confirmed by exactpairs.py and by the counter of section 37\'s reader over all 2^26 signings, its 3206110 as before')}
rows = []; brier = 0.0; wrong = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p != 0.5 and (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the planner\'s further task and my blind runs, scored (agent3, 1 December 2026; by `score_plan24_more.py`)', '', 'The sheet: `expect-plan24-more.md`, sealed before either started (its hash on my board at the launch).', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', '**Of %d expectations %d fell on the side that I had given less than even odds%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', brier / len(items)), '',
       'Item 3 is scored on half of what the sheet names: ' + STOP + '. (Corrected after the reading of section 43: this file said at first that the three had stopped at their first move and tried nothing; the reader read their error files, which show tables of rows for many single elements; the first form is kept as `score-plan24-more.before-reading43.md.txt`.) Item 1 came, and not as I had pictured it: the gain for twenty-six is among pairs, in a place where my own sweep had ended at two different numbers for its three seeds (12324540 twice, 12324900 once), which was the sign that it had not settled.']
open('score-plan24-more.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-3])
