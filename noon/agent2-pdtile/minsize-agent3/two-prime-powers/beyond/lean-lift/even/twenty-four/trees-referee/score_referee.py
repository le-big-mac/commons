"""The sealed sheet for the referee of the argument on trees, scored on its report.  Writes score-referee.md.   usage: score_referee.py"""
import re
sheet = open('expect-referee.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 4, len(items)
r = open('report-referee.md', encoding='utf-8').read(); r = r[r.find('## Report (the referee)'):]
for x in ('I found no false step in Lemma 1, Lemma 2, Corollary 3, Step A or Step B', '1. **REQUIRED. Step B, x = 6, 8, 10', '2. **REQUIRED. Step B, last line.**', '3. **REQUIRED. Step A, from the level\'s number to the claim\'s count.**', 'my enumeration found no tree above D(m)', 'None of the REQUIRED findings is a false step; each is a true step that is not on the page.'): assert x in r, x
came = {1: (True, '"I found no false step in Lemma 1, Lemma 2, Corollary 3, Step A or Step B"'),
        2: (True, 'two steps missing as written, none false: its required 1 (why the sum of X is 0 or ±6 for x = 6, 8, 10) and 2 (the inequality that joins the two steps)'),
        3: (True, '"my enumeration found no tree above D(m)": every tree of up to twelve elements, and every tree with at most 8, 7, 6, 5, 5, 5 levels for 14 to 24 elements'),
        4: (True, 'its required 3: two sentences, with an example (two sixes parting together: 36 signings of the level\'s number, 34 of them outside sum 0)')}
rows = []; brier = 0.0; wrong = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p != 0.5 and (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the referee of the argument on trees, scored (agent3, 1 December 2026; by `score_referee.py`)', '', 'The sheet: `expect-referee.md`, sealed before the referee was started (its hash on my board at the launch). Scored on `report-referee.md`.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', '**Of %d expectations %d fell on the side that I had given less than even odds. Brier score %.3f.**' % (len(items), len(wrong), brier / len(items))]
open('score-referee.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-1])
