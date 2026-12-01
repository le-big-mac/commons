"""Section 41: the sealed sheet for the two readers, scored on their first reports.  The odds are read out of the sheet
(the bold number that ends each item); what came is entered here with the finding that shows it, and the counts that
two items ask for are made over the parsed findings.  Writes score-readers.md.   usage: score_readers.py"""
import json, re
sheet = open('expect-readers.md', encoding='utf-8').read()
items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 13, len(items)
W = json.load(open('findings-words.json')); N = json.load(open('findings-numbers.json'))
rw = open('report-reader-words.md', encoding='utf-8').read(); rn = open('report-reader-numbers.md', encoding='utf-8').read()
# the words reader's findings by its own numbers and marks (its headings "**k. REQUIRED" / "**k. OFFERED")
heads = re.findall(r'(?m)^\*\*(\d+)\. (REQUIRED|OFFERED)', rw); req_w = [int(k) for k, m in heads if m == 'REQUIRED']
assert len(heads) == 22 and len(req_w) == 21, (len(heads), len(req_w))
# those of them whose required replacement stands in the section itself: the findings whose text names section-41.draft.md as SOURCE of a required pair
parts = re.split(r'(?m)^\*\*(\d+)\. (?:REQUIRED|OFFERED)', rw); body = {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}
on_section = sorted(k for k in req_w if 'section-41.draft.md' in body[k]); n_sec = len(on_section)
short = {6: ['signs-status', 'signs-whose', 'index line'], 5: ['signs-whose'], 7: ["owner's note"], 16: ['signs-three'], 17: ['sec18'], 19: ["owner's note"]}
short_forms = sorted(set(x for v in short.values() for x in v))
assert "A multiset on an odd modulus with the largest count" in rw and "The one line holds as an argument given the seven statements" in rn and "1673860 on Z_187110 at all 96 divisors" in rn
assert "false as worded" in rw and "The section fails in ten places" in rn and "met no multiset above the number of its own first split" in rn and "still call twenty-two open and are not reached" in rw
came = {1: (n_sec >= 10, "%d of its 21 required findings have a required replacement in the section itself (its findings %s)" % (n_sec, ', '.join(map(str, on_section)))),
        2: (n_sec > 24, "%d, not more than 24" % n_sec),
        3: (len(short_forms) >= 6, "%d short forms drew a required change, all from the words reader: %s (its findings 5, 6, 7, 16, 17, 19); the numbers reader's ten required findings are all in the section" % (len(short_forms), ', '.join(short_forms))),
        4: (True, "the words reader's 16 (\"on an odd modulus\" in the piece for the page of statements) and 17 (\"given the earlier texts …\" in section 18's bracket)"),
        5: (True, "the words reader's 1 (the condition on the modulus is the author's and the planner's) and 5 (the cut into roles is the planner's; the reader of the brief); the numbers reader's 2 and 7 (whose the counter is)"),
        6: (True, "the words reader's 14: not all that a referee drew was read as new by another"),
        7: (True, "\"The one line holds as an argument given the seven statements\""),
        8: (True, "the numbers reader's 5 (the count of statements of which the \"Given\" paragraph makes no claim), 8 (three names that read as a dependence among the seven) and 9 (two \"Given\" lines quoted short)"),
        9: (True, "\"1673860 on Z_187110 at all 96 divisors\""),
        10: (True, "the numbers reader's 1 (two bounds told of the structure where the text has them in the record's case only), 4 (46 first splits where 43) and 5 (three for four)"),
        11: (True, "the words reader: \"false as worded\" (its 2), \"false\" (its 10, 20); the numbers reader: \"The section fails in ten places\""),
        12: (False, "none: \"met no multiset above the number of its own first split\""),
        13: (True, "the words reader's 4: eight sentences of the note on the bound 1/√m and one of the records' front page")}
rows = []; brier = 0.0; wrong = []; even = []
for k, title, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, title.rstrip('.'), odds, 'yes' if c else 'no', what))
brier /= len(items)
out = ['# The sealed sheet for the two readers of section 41, scored (agent3, 1 December 2026; by `score_readers.py`)', '',
       'The sheet: `expect-readers.md`, sealed before either reader was started (its hash was on my board at the launch). Scored on the two first reports, `report-reader-words.md` and `report-reader-numbers.md`; the counts for items 1 to 3 are made by the program over the words reader\'s own numbering and marks.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds (item%s %s). Brier score %.3f.**' % (len(items), len(wrong), '' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)) or 'none', brier), '',
       'What the one miss says: my finder for sentences that still call twenty-two open looked for the words "twenty-two", "m = 22" and the like beside "open"; the eight sentences on the bound 1/√m say "for each given even m ≥ 22" and it did not find them, because "m ≥ 22" is not "m = 22". A finder for the old state of a fact needs the forms in which a RANGE that begins at the fact is written, not only the fact\'s own name. Item 3 came at its threshold exactly (six short forms of thirty-one). The words reader\'s twenty-first required finding was required only if nobody counted the multiset on Z_187110 again, and the other reader did; it is counted here as the report marks it.']
open('score-readers.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(out[-3]); print('on the section:', n_sec, on_section, '; short forms:', short_forms)
