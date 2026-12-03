# rev_fix2.py -- revise_l2b.py after my reading of the revised text in place: two more quotations asserted,
# L1's own words on its last changes, and the sentence of test 9 on what the rows do worded by what was formed
p = 'revise_l2b.py'
s = open(p).read()
R = [("QO7 = q('T200', 'without it no X(m) and no b(r) changes in either statement')",
      "QO7 = q('T200', 'without it no X(m) and no b(r) changes in either statement')\nQO7B = q('T200', 'Remark O7 is needed nowhere')\nQLST2 = q('L1', 'what is changed after the second looks is marked where it stands, is listed in part 10 (the second list), and has been read by nobody')"),
     ("'''\"; what it added at its revisions is marked there, part of it \"read by nobody\" but a referee and its author. Taken:",
      "'''\", and \"''' + QLST2 + r'''\". Taken:"),
     ("So the rows of these two cases go on rising to about 30000 and fall slowly beyond; my sentence",
      "So, at the sizes where I formed them, the rows of these two cases are larger at 30000 than at 20000 and at 40000, and fall slowly from there to 100000; my sentence")]
for a, b in R:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(p, 'w').write(s)
print('fixed')
