"""One-off edits of text_f.src.md: one false clause of mine put right; what one search of the second reports met."""
p = "text_f.src.md"; s = open(p, encoding="utf-8").read()
E = [
 ('so no value of T24\'s "Given" for eighteen elements or more is taken).',
  'so no b(r) and no os(r) of T24\'s "Given" for eighteen elements or more is taken; its NP(18), …, NP(24) and NU(19), NU(21), NU(23) are).'),
 ('text b: (G3); whether their second looks read these lines I did not look up)',
  'text b: (G3); a search of the six second reports for "N′(B) is R", "N\'s N′" and "identity" met no place, and I did not read those reports)'),
 ('The six second reports and the authors\' last accounts: not opened.',
  'The six second reports: one search and the first lines of each, not read. The authors\' last accounts: not opened.'),
 ('Read the six second reports and the authors\' last accounts (the standing',
  'Read the six second reports (one search, first lines) and the authors\' last accounts (the standing'),
 ('`fix_f1.py` (edits after my own reading).', '`fix_f1.py`, `fix_f2.py` (edits after my own reading).'),
]
for old, new in E:
    assert s.count(old) == 1, (old[:60], s.count(old)); s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("RESULT fix_f2 done")
