p = 'result.tmpl.md'
s = open(p, encoding='utf-8').read()
R = []
R.append(("R16a's Corollary R20-T, which a referee drew, one other referee read at a short third look and the third of its referees not at all, or else",
          "R16a's Corollary R20-T, which R16a's third referee drew, its first referee read at a short third look and its second referee not at all, or else"))
R.append(("no other value that the texts take for fewer elements is a joined one;",
          "by the briefs no other value that the texts take for fewer elements is a joined one;"))
R.append(("the one line that joins the value (its note, section 36, where two readers held it against the texts);",
          "the one line that joins the value (its note, section 36, which tells who read it);"))
R.append(("the stems 1645, 7645 and 219160 stand in none of the seven texts, nor in the first and second reports of T20's three referees: one search, line breaks taken out); the list of names that mean two things; the sum of part 3, point 3 (nobody has read it);",
          "the stems 1645 and 7645 stand in none of the seven texts, nor in the first and second reports of T20's three referees: one search, line breaks taken out); the list of names that mean two things; the sum of part 3, point 3 (the number 219160 is the corollary's and the box's for the row; that it is enough over all rows, given two more forms, is my sum, and nobody has read it);"))
for old, new in R:
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print("ok")
