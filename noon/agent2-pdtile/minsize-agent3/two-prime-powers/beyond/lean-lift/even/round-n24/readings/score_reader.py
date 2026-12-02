"""Section 44: the sealed sheet for the reader, scored on its report.  The odds are read out of the sheet; what came is
entered here with the finding that shows it, each held against words of the report; the counts for items 1, 6 and 9
are made by the program over the parsed findings (findings-reader.json).  Writes score-reader.md.   usage: score_reader.py"""
import json, re
sheet = open('expect-reader.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 9, len(items)
r = open('report-reader.md', encoding='utf-8').read(); r = r[r.find('## Report (the reader)'):]
heads = re.findall(r'(?m)^\*\*(\d+)\. (REQUIRED|OFFERED)\.', r); req = [int(k) for k, m in heads if m == 'REQUIRED']; off = [int(k) for k, m in heads if m == 'OFFERED']; assert req == list(range(1, 17)) and off == list(range(17, 32)), heads
J = json.load(open('findings-reader.json')); REQP = [p for p in J if p['kind'] == 'REQUIRED']; assert len(J) == 42 and len(REQP) == 25
owner = [1, 2, 3, 4, 4, 5, 5, 5, 6, 7, 7, 8, 9, 10, 10, 10, 11, 11, 12, 12, 12, 13, 14, 15, 16]; assert len(owner) == 25
on_section = sorted(set(k for k, p in zip(owner, REQP) if p['where'][0][0] == 'section-44.draft.md')); short = sorted(set(p['where'][0][0] for p in REQP if p['where'][0][0] != 'section-44.draft.md'))
for x in ('I found no number of the section that a record contradicts', '"For twenty-four the search finds its known case" is not true of the lists', 'The reading of the last step is claimed wider than it was', 'Two readings given to referee n24b were made by copies of it', 'A credit that fails, and the wrong pair of multisets named', 'The owner note: "nothing was proved" is false', '"58 runs of it": a count without its kind', 'What the lemma is given is short by an item: the program of tables', 'How far the plan\'s first search is made'): assert x in r, x
came = {1: (len(on_section) >= 6, '%d of its 16 required findings have a replacement in the section itself (its %s)' % (len(on_section), ', '.join(map(str, on_section)))),
        2: (True, 'its 2 ("The reading of the last step is claimed wider than it was") and its 3 ("Two readings given to referee n24b were made by copies of it, and \'No referee read the proofs\' is false")'),
        3: (True, 'none contradicted by a record ("I found no number of the section that a record contradicts"), but two said of the wrong thing: its 9 ("58 runs of it": 34 with the pattern, 16 with a second, 8 controls) and its 4 (30928 said of "section 43\'s two multisets", one of which has twenty-six elements)'),
        4: (True, 'its 4 (of the two multisets from below called mine one is the planner\'s), its 6 (words given as the author\'s are a referee\'s) and its 13'),
        5: (True, 'its 1 (the gravest: "For twenty-four the search finds its known case" is not true of the lists), its 7 and its 9'),
        6: (len(short) >= 2, '%d short forms: %s' % (len(short), ', '.join(short))),
        7: (True, 'its 5: three replacements, among them the sentence "nothing was proved"'),
        8: (True, 'its 2 (no count has met the signings of the proof\'s tight cases), its 8 (the program of tables), its 10 (three cautions at the sheets) and its 14 (how far the plan\'s first search is made)'),
        9: (len(req) >= 11, '%d required findings (with %d replacements), and %d offered' % (len(req), len(REQP), len(off)))}
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the reader of section 44, scored (agent3, 1 December 2026; by `score_reader.py`)', '', 'The sheet: `expect-reader.md`, sealed before the reader was started (its hash on my board at the launch). Scored on the report, `report-reader.md`.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds%s; %d stood at even odds (items %s). Brier score %.3f.**' % (len(items), len(wrong), (' (items %s)' % ', '.join(map(str, wrong))) if wrong else '', len(even), ', '.join(map(str, even)), brier / len(items)), '',
       'Every item came. The gravest finding was again in my own paragraph on my own runs: "for twenty-four the search finds its known case", written of two lists in which every run for twenty-four ended below the old count; the sentence was true of the tests, which I had given the first split and the level. The second time in one day that a sentence about what my runs showed said more than they did.']
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-3])
