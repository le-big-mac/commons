"""Section 42: the sealed sheet for the reader, scored on its first report.  The odds are read out of the sheet; what
came is entered here with the finding that shows it, each held against words of the report.  Writes score-reader.md.
usage: score_reader.py"""
import re
sheet = open('expect-reader.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 11, len(items)
r = open('report-reader.md', encoding='utf-8').read(); r = r[r.find('## Report (the reader)'):]
heads = re.findall(r'(?m)^\*\*(\d+)\. (REQUIRED|OFFERED) — `([^`]+)`', r); req = [(int(k), f) for k, m, f in heads if m == 'REQUIRED']; assert len(heads) == 23 and len(req) == 9, (len(heads), len(req))
on_section = [k for k, f in req if f == 'section-42.draft.md']; short = sorted(set(f for k, f in req if f != 'section-42.draft.md'))
for x in ('Every number I recounted came out as written', 'RESULT m=32 total=711452190', 'The paragraph on the powers of 3 is true and its proof is complete', 'TREE m=32 best=102261856', 'so it needs a reader before you lean on it', 'Nothing passed, so nothing was carried to Z_93555', 'thirty-two has sixteen', 'the new marking did not come in ten minutes', 'the sum by levels stands in the earlier texts for single classes'): assert x in r, x
came = {1: (True, '"Every number I recounted came out as written": the seven counts of the table with each part'),
        2: (True, 'all five, and the two derived ones, by a program without a prime; thirty-two elements: 711452190'),
        3: (True, '"The paragraph on the powers of 3 is true and its proof is complete"; no mismatch on 3400 random multisets'),
        4: (True, 'its required 2 (what the numbers 2208 and 8432 are in the texts) and 5 (the other trees) are in that paragraph'),
        5: (True, 'the same nine values and trees, with every kind of parting allowed'),
        6: (True, 'by its own account: an argument that such trees give no more at the powers of 3, up to forty elements, with counts that agree; "it needs a reader before you lean on it", and nobody has read it'),
        7: (len(on_section) >= 6, '%d of its 9 required findings are on the section itself (its %s)' % (len(on_section), ', '.join(map(str, on_section)))),
        8: (len(short) >= 2, '%d short forms: %s' % (len(short), ', '.join(short))),
        9: (True, 'its 7 (a class of sixteen left out of a list), 4 (ten minutes said of the marking with 3205812, which came after half an hour) and 2 (two numbers said of a smaller set than the texts bound)'),
        10: (True, 'its 1: the sum by levels stands in section 35\'s text for three classes of six, and in the plan of section 41\'s round'),
        11: (False, 'none: its searches of three kinds ended at or below 3205812 on Z_8505')}
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the reader of section 42, scored (agent3, 1 December 2026; by `score_reader.py`)', '', 'The sheet: `expect-reader.md`, sealed before the reader was started (its hash on my board at the launch). Scored on the first report, `report-reader.md`; the counts for items 7 and 8 are made by the program over the report\'s own numbering and marks.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds (items %s); %d stood at even odds (item %s). Brier score %.3f.**' % (len(items), len(wrong), ', '.join(map(str, wrong)), len(even), ', '.join(map(str, even)), brier / len(items)), '',
       'The credit (item 10) is the one to keep: I called the sum over the tree mine after searching the texts for the WORD "tree" and for my own way of saying it, and not for its NUMBERS. The texts had 800 + 320 + 128 = 1248 and 8432 = 7184 + 1248 in so many digits; a search for "1248" or "7184" would have found both.']
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-3])
