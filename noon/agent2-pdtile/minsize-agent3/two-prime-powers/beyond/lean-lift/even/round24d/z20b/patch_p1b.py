"""one-off edit of part01.md: part 0 in one paragraph; (F2) is not used in Statement 7 (a)"""
s = open('part01.md').read()
old = "(Statement 8).\n\n**Not proved, not done:**"
assert old in s; s = s.replace(old, "(Statement 8). **Not proved, not done:**")
old = "for (a): Statements 2 and 4, (F2), Fact E18⁺ (ii), Lemma N18 (a); for (d): (F2), N24's Fact P24."
assert old in s; s = s.replace(old, "for (a): Statements 2 and 4, Fact E18⁺ (ii), Lemma N18 (a); for (d): (F2), N24's Fact P24.")
open('part01.md', 'w').write(s)
