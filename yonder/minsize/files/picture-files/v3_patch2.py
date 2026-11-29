# The picture page, third version: the changes after the first reading of section 31 (round 31, report-reader.md,
# findings 24, 25 and 53), and the sixteen-mark marking of my run of 29 November (lean-lift/even/fourteen/grow.py: the
# proved worst twelve marks spread three times as wide, two pairs added), which came after that reading.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "(the proved worst ten marks, spread three times as wide, with two pairs added; from a text of section 31 of the working note, where it is a count and not a theorem)",
        "(the proved worst ten marks, spread three times as wide and renumbered: the hour h of the row for ten marks becomes the hour 111 × h, taken on the clock of 135 hours; with two pairs added; from a text of section 31 of the working note, where it is a count and not a theorem)")
a = ' (14, [9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110], 135, '
k = d.index(a); e = d.index('\n', k)
new = ' (16, [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 128, 128, 133, 133], 135, "sixteen marks on a clock of 135 hours: two marks at each of the hours 15, 66, 78, 81, 87, 114, 128 and 133 (the proved worst twelve marks, spread three times as wide, with two pairs added; a count of mine told in section 31 of the working note, not a theorem)"),'
d = d[:e + 1] + new + '\n' + d[e + 1:]
io.open('data.py', 'w', encoding='utf-8').write(d)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "(one of those texts builds its ceilings from the values for fewer marks; a run of mine of its accounting with the exact values up to thirteen marks put in gives nothing lower for 14 to 21 marks: section 31)",
        "(the third text of section 17 builds its ceilings from the values for fewer marks; a run of mine of its accounting with the exact values up to thirteen marks put in gives nothing lower for 14 to 21 marks: section 31)")
p = rep(p, "(Lean has only the order of size, with cruder constants).</p>",
        "(Lean has only the order of size, with cruder constants). The exact values for nine, ten and eleven marks hold, by the note, given the third text of its section 17. Those for twelve and thirteen marks stand on one text each, written and refereed on 29 November; by the note they hold given two earlier texts (the third text of its section 17 and the first text of its section 30), and the replacements that the two authors made after their referees' second looks have not been read by the referees as made.</p>")
p = rep(p, "The one for 16 marks is in the picture; the one for 14 marks was in it until a text of section 31 brought a worse one.",
        "Both were in the picture until section 31 of the working note brought worse ones.")
p = rep(p, "the one for fourteen is the worst ten marks spread three times as wide, with two pairs of marks added (from a text of section 31, where it is a count and not a theorem); the one for sixteen is a marking from those searches with two more marks put on one of its hours by the reader of this page.",
        "the one for fourteen is the proved worst marking of ten marks, renumbered and spread three times as wide, with two pairs of marks added (from a text of section 31, where it is a count and not a theorem); the one for sixteen is the proved worst marking of twelve marks, spread three times as wide, with two pairs of marks added (a count of mine, told in section 31).")
p = rep(p, "Changed again that day: the dots for twelve and thirteen marks, and the marking for fourteen.</p>", "Changed again that day: the dots for twelve and thirteen marks, and the markings for fourteen and sixteen.</p>")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched 3, second patch')
