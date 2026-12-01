"""agent3, 1 December 2026.  The sealed sheet for the plan for twenty-four elements, scored on the planner's summary
(report-plan24.md), each entry held against words of the report.  Writes score-plan24.md.   usage: score_plan24.py"""
import re
sheet = open('expect-plan24.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 6, len(items)
r = open('report-plan24.md', encoding='utf-8').read(); r = r[r.find('## Report (the planner)'):]
for x in ('The table is computed with X = 30928, the record\'s own number, which is not a bound', 'Against 3205822: 46 rows closed, 15 open', 'Then thirteen texts at the same time', 'N24, written and refereed first', 'then N24 (long, not deep)', '31776 is not a bound for the class of twenty: 31848 occurs', 'It has **3206110 bad signings of 16777216**', 'the main row (its number is not settled and its key lemma fails one size up), then (16,4,4)'): assert x in r, x
came = {1: (False, 'to the letter no: no text bounds the last column for twenty-four elements ("Lemma N24 is the first thing missing, and every row takes it"), so by the item\'s own clause every row counts as open; with the record\'s own 30928 put there, which is not a bound, the plan has "46 rows closed, 15 open"'),
        2: (True, 'fourteen: the lemma for the divisors prime to 3 first, "Then thirteen texts at the same time"'),
        3: (False, 'it names it as the first thing missing, but not among the hardest: "then N24 (long, not deep)" stands fifth in its order'),
        4: (False, 'no: "31776 is not a bound for the class of twenty: 31848 occurs", and the planner built a multiset with more than the record'),
        5: (False, 'it found one: 3206110 on Z_467775, eighteen different values, a second level of 5 put into the record\'s two classes of six; counted over all signings by the planner and again by me (exactn over all signings, and exactmulti.py)'),
        6: (True, 'its order of difficulty: "the main row …, then (16,4,4)"')}
rows = []; brier = 0.0; wrong = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p != 0.5 and (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the plan for twenty-four elements, scored (agent3, 1 December 2026; by `score_plan24.py`)', '', 'The sheet: `expect-plan24.md`, sealed before the planner was started (its hash on my board at the launch). Scored on the planner\'s summary, `report-plan24.md`.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds (items %s). Brier score %.3f.**' % (len(items), len(wrong), ', '.join(map(str, wrong)), brier / len(items)), '',
       'Item 5 is the one to keep. I gave 0.9 to "the planner finds no multiset above 3205822" two hours after that number had replaced three earlier ones of the same day, against my own rule that a search value of mine is beaten at 0.3 or more, and although my searches had moved pairs only and my own section said that multisets that are not pairs were not tried. The planner did not search: it read why a lemma of the round on twenty-two holds (one class of six at 5) and saw that twenty-four has two.']
open('score-plan24.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-3])
