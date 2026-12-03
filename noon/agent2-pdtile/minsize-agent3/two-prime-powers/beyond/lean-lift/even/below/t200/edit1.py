# edit1.py -- corrections of my source text before it is put together (each old sentence must stand exactly once).
p = 'text200.src.md'
s = open(p, encoding='utf-8').read()
E = [
("from 176 on the share stays between 0.95636 and 0.95641 and no longer falls.",
 "from 176 to 200 the share moves between 0.95636 and 0.95641 and has no direction."),
("In the files of rows the 233836 rows of each statement are 28170 of three even classes, 79603 of one even and two odd classes of at least three, 4922 with a class of one element, and the rest with one or two classes or of odd sizes.",
 "Among the rows of the even sizes 18 to 200 (the same splits in both statements) there are 28170 of three even classes ((R4), (R4′), rule D, (R2)), 79603 of one even and two odd classes of at least three ((R6), (R6″)) and 4922 with a class of one element ((R5))."),
("; the numbers then grow without limit against 2^m/√m. Rule D is needed",
 "; the shares then run away (above 10^14 at 198). Rule D is needed"),
("I searched the plan's text for the stems \"NP°\", \"without the transfer\" and \"as returned\" only as far as the lines quoted; I did not search the round's reports for Remark L or for (I°), so \"mine\" means \"not in what I was given to read\".",
 "The plan's text and its report hold no \"NP°\" (searched by command: 0 lines in each). The plan has, for its own form, the findings that I find again for (I\\*): least room at 30 (2.2 per cent) and no row within one per cent; those are the plan's. I made no search of the round's other reports, so \"mine\" means: not in what I read (part 7)."),
("a rise of NP°(26), …, NP°(40) by 18.7 per cent opens forty.",
 "with NP°(26), …, NP°(40) times 1.186465 forty no longer closes."),
("so the exact counts of the earlier tables did not exercise it as the least term; R's own counts met it (R, part 4).",
 "so the earlier tables never had it as the least term; of its own counts R says \"D in 5016 (of which only 10 with three even and 9 with three odd classes)\"."),
("Theorem B (b) is, in sa's words, \"the finding … of referee sac, formed again by `sanum2.py`\";",
 "Of Theorem B (b) sa says: \"the finding is referee sac's, formed again by `sanum2.py`\";"),
("With NP\\*(10), …, NP\\*(24) (4, 12, 46, 194, 696, 2744, 10774, 38578) in the place",
 "With NP\\*(10), …, NP\\*(24) (@@NPLOW@@) in the place"),
("none of the lemmas N16 to N24 and B13 to B23.",
 "none of the lemma numbers NP(10), …, NP(24) and NU(5), …, NU(23) of that paragraph."),
("tells what its second referee and its author found",
 "tells what its referee tb and its author found"),
("In (I°) the share has stopped falling at 176 (0.9564), with the row (m − 4, 2, 2) on top; in (I\\*) it is still falling at 200.",
 "In (I°) the share has stopped falling by 176 (0.9564 from there to 200), with the row (m − 4, 2, 2) on top since 170; in (I\\*) it is still falling at 200. What that means beyond 200 is the tail's question, not this text's."),
]
for old, new in E:
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
p = 'asm200.py'
a = open(p).read()
old = "R['B1824'] = "
new = ("R['X26ONLY'] = S[26][3]\nR['X40STAR'] = S[40][3]\nR['X100STAR'] = S[100][3]\n"
       "R['NPLOW'] = ', '.join(str(inputs200.sa_rows()[0][m]) for m in range(10, 25, 2))\nR['B1824'] = ")
assert a.count(old) == 1
a = a.replace(old, new)
old = "    'facts200.out': ["
new = ("    'more200-star.out ': ['one run with function A alone: 2.8 s', 'share 0.96719 against 0.97979', 'share 0.96733 against 0.98102',\n"
       "                          'share 0.97802 against 0.99278', 'share 0.97508 against 0.99080', 'share 0.97284 against 0.98967',\n"
       "                          'share 0.97366 against 0.99613', 'share 0.97428 against 0.99840', 'first 36, last 200'],\n"
       "    'facts200.out': [\"('R5', 4922)\", ")
assert a.count(old) == 1
a = a.replace(old, new)
old = "    body = open(fn).read()\n"
new = "    body = open(fn.strip()).read()\n"
assert a.count(old) == 1
a = a.replace(old, new)
old = "R['QSACIRC'] = q\n"
new = ("R['QSACIRC'] = q\nfor q in (\"the finding is referee sac's, formed again by `sanum2.py`\", 'NP°(26) = 242720, which is above 0.0034766·2^26',\n"
       "          'it is 1.21 to 1.27 times the searcher\\'s counts at 26 to 60'):\n    assert sa.count(q) == 1, q\n"
       "for q in ('statements of refereed texts', 'D in 5016 (of which only 10 with three even and 9 with three odd classes)'):\n    assert r.count(q) == 1, q\n")
assert a.count(old) == 1
a = a.replace(old, new)
open(p, 'w').write(a)
print('done')
