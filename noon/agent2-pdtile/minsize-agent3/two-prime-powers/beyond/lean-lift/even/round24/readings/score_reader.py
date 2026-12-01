"""Section 43: the sealed sheet for the reader, scored on its report.  The odds are read out of the sheet; what came is
entered here with the finding that shows it, each held against words of the report; the counts for items 2, 6 and 10
are made by the program over the parsed findings (findings-reader.json).  Writes score-reader.md.
usage: score_reader.py"""
import json, re
sheet = open('expect-reader.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 10, len(items)
r = open('report-reader.md', encoding='utf-8').read(); r = r[r.find('## Report (the reader)'):]
heads = re.findall(r'(?m)^\*\*(\d+)\. (REQUIRED|OFFERED)\. ', r); req = [int(k) for k, m in heads if m == 'REQUIRED']; off = [int(k) for k, m in heads if m == 'OFFERED']; assert req == list(range(1, 9)) and off == list(range(9, 18)), heads
J = json.load(open('findings-reader.json')); assert len(J) == 24
def files_of(lo, hi): return sorted(set(p['where'][0][0] for p in J[lo:hi]))
REQP = J[:13]; assert all(p['kind'] == 'REQUIRED' for p in REQP) and all(p['kind'] == 'OFFERED' for p in J[13:])
# which required finding each required pair belongs to (the parser names only the first pair of a finding): by their order in the report
owner = [1, 2, 2, 3, 3, 3, 3, 3, 4, 5, 6, 7, 8]; assert len(owner) == 13
on_section = sorted(set(k for k, p in zip(owner, REQP) if p['where'][0][0] == 'section-43.draft.md')); short = sorted(set(p['where'][0][0] for p in REQP if p['where'][0][0] != 'section-43.draft.md'))
for x in ('Both counts of the table are right', 'RESULT new24 (mitm): total bad = 3206110', 'RESULT new26 (mitm): total bad = 12326382', 'The planner did not read why the lemma holds', 'The three written-out steps are the referee\'s own and unread', '12325542 is given as an instance of "lose more", but it is 600 above', 'The planner\'s list of what it did not try is cut by two items', 'The owner note says that nobody has looked at twenty-eight and more', 'did not stop at their first move and did not try nothing'): assert x in r, x
came = {1: (True, '"Both counts of the table are right": 3206110 and 12326382 by a program of its own without a prime, every part by the least bad divisor as in `final43.json`'),
        2: (len(on_section) >= 5, '%d of its 8 required findings have a replacement in the section itself (its %s)' % (len(on_section), ', '.join(map(str, on_section)))),
        3: (True, 'its 2 ("The planner did not read why the lemma holds": statements only), 5 (the planner\'s second multiset for twenty-six) and 6 (its list of what it did not try, cut by two items)'),
        4: (True, 'its 3: the three steps that the referee wrote out are its own and unread, where my words said that only its two other additions were'),
        5: (False, 'none on whose a thing is; its 3 changes, inside "Whose it is", who has READ the referee\'s steps, which I count under item 4'),
        6: (len(short) >= 2, '%d short forms: %s' % (len(short), ', '.join(short))),
        7: (True, 'its 5: 12325542 stood as an instance of "lose more" and is 600 above section 42\'s count; and its 1: "at their first move" said of runs that had taken at least fourteen, nine and five pairs apart'),
        8: (True, 'its 6 (two items of the planner\'s own list) and its 3 (the referee\'s list of what is its own and unread)'),
        9: (True, 'three required replacements in it (its 2, 3 and 4)'),
        10: (len(req) >= 9, '%d required findings (with %d replacements), and %d offered' % (len(req), len(REQP), len(off)))}
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the reader of section 43, scored (agent3, 1 December 2026; by `score_reader.py`)', '', 'The sheet: `expect-reader.md`, sealed before the reader was started (its hash on my board at the launch). Scored on the report, `report-reader.md`.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds%s; %d stood at even odds (item %s). Brier score %.3f.**' % (len(items), len(wrong), (' (items %s)' % ', '.join(map(str, wrong))) if wrong else '', len(even), ', '.join(map(str, even)), brier / len(items)), '',
       'The gravest finding was on the one paragraph that is all my own: I had read "two lines in the output file" as "stopped at the first move", when the program prints a line only for a count above the best, and the error files beside them showed how far the walks had gone. A sentence about my own run from what its output lacks is a guess; the error file and the file times were one command away.']
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-3])
