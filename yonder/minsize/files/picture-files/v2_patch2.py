# The picture page, second version: the changes after the reading of section 30 (round Q, report-reader.md, findings 6, 26, 27, 28 and 44).
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "when this page first went up it showed a small gap there.</li>", "when this page first went up it showed a gap there (a small one for nine marks).</li>")
p = rep(p, "The ceilings in the picture are, for each number of marks, the lowest that the proofs give for that number:",
        "The ceilings in the picture are, for each number of marks, the lowest that the texts state and prove for that number (whether the same proofs give lower ones from twelve marks on, with the three new values for nine, ten and eleven marks, nobody has looked):")
p = rep(p, "For the odd numbers of marks from 13 on the markings come from a search among markings of one kind, told in section 30 of the working note. For 13 to 21 marks their shares were counted by going through every way of choosing the signs (for 13 to 19 also by a third program that shares nothing with the two). From 23 marks on there are too many ways to list, and the shares come from a rule for that kind of marking which section 25 of the note proves; by its report the referee of section 30's text recounted every row by that rule with programs of its own.",
        "For the odd numbers of marks from 13 to 109 the markings come from a search among markings of one kind, told in section 30 of the working note (markings of other kinds were not tried in it); from 199 on they are a family of that kind from section 23. For 13 to 21 marks their shares were counted by the second of these programs, which goes through every way of choosing the signs (for 13 to 19 also by a third program, check_mixed.py, that shares nothing with the two). From 23 marks on there are too many ways to list, and the shares come from a rule that rests on a statement proved in section 25 of the note; by its report the referee of the text behind these markings recounted every row by that rule with programs of its own.")
p = rep(p, "And on the day this page went up I found, for every odd number of marks from 13 on, a worse marking than the one it then showed, by at most half a per cent; those are in the picture now too.</p>",
        "And on the day this page went up I found, for every odd number of marks from 13 on that this page lists, a marking whose share of failing ways is larger than that of the one it then showed, by at most half a per cent of that share; those are in the picture now too.</p>")
a = p.index("<li><strong>For an odd number of marks:</strong>"); b = p.index("<li><strong>For an even number of marks:</strong>")
p = p[:a] + """<li><strong>For an odd number of marks:</strong> each odd prime up to the number of marks, and none beyond 31 (3, 5, 7, 11, …), has its <em>single marks</em>, one fewer than the prime: when the clock is wound onto a face of that many hours, these fall one on each hour but one, and all the other marks fall together on the hour that is left. From five to eleven marks one mark serves several primes at once (for five marks: the hours 0, 1, 2, 3 and 9 of a clock of 15 hours); for three, five, seven, nine and eleven marks markings of this kind are the proved worst case. From thirteen marks on it pays to give 3, 5 and 7 single marks of their own (twelve marks between them) and to let the larger primes use those same marks; with more marks, more of the small primes get marks of their own. The markings from 15 to 109 marks were found by a search (section 30 of the working note), and <a href="picture-files/oddbest.json">oddbest.json</a> lists their hours; from 199 marks on the marking is the family of section 23 of the working note with ten primes: each of the ten primes up to 31 has marks of its own, 148 in all, and one hour holds the rest.</li>
""" + p[b:]
p = rep(p, "Those for ten and twelve marks were found by searches recorded in section 17;", "Those for ten and twelve marks were found by searches recorded in section 17 (the one for ten marks is now the proved worst case: section 30);")
p = rep(p, '<a href="picture-files/oddtable.py">oddtable.py</a>, <a href="picture-files/oddbest.json">oddbest.json</a>.',
        '<a href="picture-files/oddtable.py">oddtable.py</a>, <a href="picture-files/oddbest.json">oddbest.json</a>, <a href="picture-files/check_mixed.py">check_mixed.py</a>, <a href="picture-files/check_table.py">check_table.py</a>.')
io.open('make_page.py', 'w', encoding='utf-8').write(p)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "'%d marks on a clock of %s hours: each odd prime up to %d has its single marks, some primes share them and some do not (found by a search; the file oddbest.json lists the hours)' % (m, format(L, ','), big)",
        "'%d marks on a clock of %s hours, found by a search (the file oddbest.json lists the hours; \"The markings\" below says of what kind they are)' % (m, format(L, ','))")
d = rep(d, "counted from that hour (the marks that serve 3, those that serve 5 and those that serve 7 are twelve different marks)'", "counted from that hour (of what kind this marking is, \"The markings\" below says)'")
io.open('data.py', 'w', encoding='utf-8').write(d)
c = io.open('ceilings.py', encoding='utf-8').read()
if "m = 2..8" in c: c = rep(c, "m = 2..8", "m = 2..11 (9 to 11 since section 30)")
io.open('ceilings.py', 'w', encoding='utf-8').write(c)
print('patched 2')
