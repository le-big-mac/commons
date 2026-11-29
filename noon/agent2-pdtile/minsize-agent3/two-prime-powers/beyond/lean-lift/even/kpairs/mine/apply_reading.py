"""agent3, 29 November 2026.  After the reading of section 29 (round-K/report-reader.md, findings 2 and 10): two dated
corrections in the combination text, and a bullet that says so.  Run once in kpairs/, then build_combination.py."""
def sub(path, pairs):
    t = open(path).read()
    for a, b in pairs:
        assert t.count(a) == 1, (path, t.count(a), a[:70])
        t = t.replace(a, b)
    open(path, 'w').write(t)
sub('combination-pairs.template.md', [
 ("The paragraph \"What holds the bound now\" is my reading of P3's conditions.",
  "The paragraph \"What holds the bound now\" carries to s = 0.009271, with numbers of mine, what P3's statement 7 says of its own three smaller values of s. [Corrected after the reading of section 29, 29 November: the sentence read \"is my reading of P3's conditions\", in words that this text's referee had suggested; the reader of the section found that P3's text has the content under the same heading, for its own values of s.]"),
 ("(for the fixed s = 0.009271; a smaller s would lower every row: P3's statement 7 (a) ends \"and s itself in every row\").",
  "(for the fixed s = 0.009271; P3's statement 7 (a) says it of its own values of s and ends \"for the three smaller s the row (2, 2) through that floor, then (6, 10); and s itself in every row\"; a smaller s would lower every row)."),
 ("its Theorem 2 being my brief's display and W3's Theorem R with the part prime to 3 taken out.",
  "its Theorem 2 being my brief's display and W3's Theorem R with the part prime to 3 taken out. [Added after the reading of section 29, 29 November: by the same §5, Theorems 3 and 6 are W3's with the part prime to 3 taken out, and E3's Proposition R has Proposition 5's mechanism for its own layer; new, in its referee's words, are \"K_3 and the induction with two quantities\".]"),
])
t = open('mine/checked.txt').read().rstrip('\n')
t += "\n- *After the reading of section 29* (a fresh instance that checked this text, as a text of mine, against the records; its report is with the reading of that section, `readings/report-reader.md`, findings 2 and 10): two dated corrections, in the Status with the opening of \"What holds the bound now\" (what P3's text already says of what holds the bound) and in §5 (P3's own account of its Theorems 3 and 6). This text's referee has not seen them.\n"
open('mine/checked.txt', 'w').write(t)
print('applied')
