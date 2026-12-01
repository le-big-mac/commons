"""N22, after the report: one phrase of Remark F made exact."""
s = open('part1.md').read()
a = "for the higher levels O23 adds at most 2240, where my Lemma C22 (5) has at most 544 and only for four lists: mine sharper)"
b = "for the higher levels O23 adds at most 2240, where my Lemma C22 (5) has 7692 for all levels together: mine sharper)"
assert s.count(a) == 1; open('part1.md', 'w').write(s.replace(a, b)); print('revise4: done')
