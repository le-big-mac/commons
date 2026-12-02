"""after the referees' reports: two sentences of part4.md brought up to date"""
s = open('part4.md').read()
for old, new in [
 ("the four heavy numbers with a class of twelve or more, 14946, 40:", "the two heavy bounds 27808 and 27240 (as returned: four heavy numbers with a class of twelve or more), 14942 (as returned 14946, and Remark R18's 40):"),
 ("for (14,4,2,2,2) and (16,2,2,2,2) it has 1536 and 2048 where my bound t is 1632 and 2176 (34·48 and 136·16: the bound takes N′ of fourteen and sixteen elements at every divisor, not only at 5).",
  "for (14,4,2,2,2) and (16,2,2,2,2) it has 1536 and 2048, where my bound t was 1632 and 2176 as returned (34·48 and 136·16) and is 1536 and 2048 since the reports (Proposition T24, referee n24b's): the plan had the value."),
]:
    assert s.count(old) == 1, old[:60]; s = s.replace(old, new)
open('part4.md', 'w').write(s); print('ok')
