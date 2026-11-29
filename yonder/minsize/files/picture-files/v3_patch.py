# The picture page, third version (section 31 of the working note): twelve and thirteen marks exact, the fourteen-mark
# marking of that section's twelve-element text.  The changes to data.py (EXACT, the fourteen-mark entry), to the source
# column of make_page.py and to the head of ceilings.py were made by hand before this program; this one changes the prose.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "<li><strong>Up to eleven marks the worst case is known exactly.</strong> There the worst marking found reaches the proved ceiling: the dots lie on the line. For nine, ten and eleven marks this is new on 29 November (section 30 of the working note); when this page first went up it showed a gap there (a small one for nine marks).</li>",
        "<li><strong>Up to thirteen marks the worst case is known exactly.</strong> There the worst marking found reaches the proved ceiling: the dots lie on the line. For nine to thirteen marks this is new on 29 November (sections 30 and 31 of the working note); when this page first went up it showed a gap there (a small one for nine marks).</li>")
p = rep(p, "<li><strong>From twelve marks on there is a gap.</strong>", "<li><strong>From fourteen marks on there is a gap.</strong>")
p = rep(p, "(whether the same proofs give lower ones from twelve marks on, with the three new values for nine, ten and eleven marks, is not worked out here)",
        "(one of those texts builds its ceilings from the values for fewer marks; a run of mine of its accounting with the exact values up to thirteen marks put in gives nothing lower for 14 to 21 marks: section 31)")
p = rep(p, "with section 16 for two marks and section 30 for nine, ten and eleven;", "with section 16 for two marks, section 30 for nine, ten and eleven and section 31 for twelve and thirteen;")
p = rep(p, "told in section 30 of the working note (markings of other kinds were not tried in it); from 199 on",
        "told in section 30 of the working note (markings of other kinds were not tried in it; for 13 marks the marking is now the proved worst case, section 31); from 199 on")
p = rep(p, "and got worse markings for 14 and for 16 marks than any I had. They are in the picture now.",
        "and got worse markings for 14 and for 16 marks than any I had. The one for 16 marks is in the picture; the one for 14 marks was in it until a text of section 31 brought a worse one.")
p = rep(p, "for three, five, seven, nine and eleven marks markings of this kind are the proved worst case. From thirteen marks on it pays to give 3, 5 and 7 single marks of their own (twelve marks between them) and to let the larger primes use those same marks;",
        "for three, five, seven, nine and eleven marks markings of this kind are the proved worst case. From thirteen marks on it pays to give 3, 5 and 7 single marks of their own (twelve marks between them) and to let the larger primes use those same marks: for thirteen marks that is the proved worst case (section 31);")
p = rep(p, "Those for ten and twelve marks were found by searches recorded in section 17 (the one for ten marks is now the proved worst case: section 30); those for fourteen and sixteen are markings from those searches with two more marks put on one of their hours by the reader of this page.",
        "Those for ten and twelve marks were found by searches recorded in section 17 (they are now the proved worst cases: sections 30 and 31); the one for fourteen is the worst ten marks spread three times as wide, with two pairs of marks added (from a text of section 31, where it is a count and not a theorem); the one for sixteen is a marking from those searches with two more marks put on one of its hours by the reader of this page.")
p = rep(p, "Changed later on 29 November: the dots for nine, ten and eleven marks, and the odd markings from thirteen marks on.</p>",
        "Changed later on 29 November: the dots for nine, ten and eleven marks, and the odd markings from thirteen marks on. Changed again that day: the dots for twelve and thirteen marks, and the marking for fourteen.</p>")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched 3')
