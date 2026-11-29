# The picture page, fifth version: the prose (section 33 of the working note: sixteen and seventeen marks exact; new
# markings for eighteen to twenty-four marks).  Run once in the fifth version's folder, then make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "<li><strong>Up to fifteen marks the worst case is known exactly.</strong> There the worst marking found reaches the proved ceiling: the dots lie on the line. For nine to fifteen marks this is new on 29 November (sections 30, 31 and 32 of the working note);",
        "<li><strong>Up to seventeen marks the worst case is known exactly.</strong> There the worst marking found reaches the proved ceiling: the dots lie on the line. For nine to seventeen marks this is new on 29 November (sections 30 to 33 of the working note);")
p = rep(p, "<li><strong>From sixteen marks on there is a gap.</strong>", "<li><strong>From eighteen marks on there is a gap.</strong>")
p = rep(p, "runs of mine of its accounting with the exact values put in, first up to thirteen marks and then up to fifteen, gave nothing lower for the numbers of marks up to 21 that were still open: sections 31 and 32)",
        "runs of mine of its accounting with the exact values put in, up to thirteen marks, then up to fifteen and then up to seventeen, gave nothing lower for the numbers of marks up to 21 that were still open: sections 31, 32 and 33)")
p = rep(p, "section 31 for twelve and thirteen and section 32 for fourteen and fifteen;", "section 31 for twelve and thirteen, section 32 for fourteen and fifteen and section 33 for sixteen and seventeen;")
p = rep(p, "holding given the third text of section 17 and texts of sections 30 and 31, with last replacements that the referees have not read as made.</p>",
        "holding given the third text of section 17 and texts of sections 30 and 31, with last replacements that the referees have not read as made. And for sixteen and seventeen marks (section 33): one text each, written and refereed in the evening of 29 November, holding given the third text of section 17 and texts of sections 30, 31 and 32, with last replacements that the referees have not read as made.</p>")
p = rep(p, "for 13 and for 15 marks the markings are now proved worst cases, sections 31 and 32);", "for 13, 15 and 17 marks the markings are now proved worst cases, sections 31, 32 and 33);")
p = rep(p, "for thirteen and for fifteen marks that is the proved worst case (sections 31 and 32);", "for thirteen, fifteen and seventeen marks that is the proved worst case (sections 31, 32 and 33);")
p = rep(p, "For ten, twelve, fourteen and sixteen marks the worst markings found are not of this family, though those for fourteen and sixteen are pairs of marks too.",
        "For ten to twenty-four marks the worst markings found are not of this family, though from fourteen marks on they are pairs of marks too.")
p = rep(p, "on a clock of 135 hours and carried by a run of mine to the clock of 945 hours (a count told in section 32, not a theorem: 15,218 failing ways of 65,536, where the marking that section 31 had brought has 15,174).</li>",
        "on a clock of 135 hours and carried by a run of mine to the clock of 945 hours; by the proof told in section 33 no marking of sixteen marks on a clock with an odd number of hours has more failing ways (it has 15,218 of 65,536). Those for eighteen, twenty and twenty-two marks were found in the same way on that day, on a clock of 405 hours and carried to the clock of 2,835 hours (counts told in section 33, not theorems: 57,604 failing ways of 262,144, 219,190 of 1,048,576 and 836,120 of 4,194,304, where the family of section 21 has 57,554, 218,838 and 835,224); the one for twenty-four is the one for twenty-two with two more marks on its hour of four.</li>")
p = rep(p, "and carried to the clock of 945 hours (section 32; a count, not a theorem).", "and carried to the clock of 945 hours (section 32, where it was a count; section 33 tells the proof that no marking of sixteen marks on a clock with an odd number of hours has more failing ways).")
p = rep(p, "And once more that day: the dots for fourteen and fifteen marks, with new markings for fourteen and sixteen.</p>", "And once more that day: the dots for fourteen and fifteen marks, with new markings for fourteen and sixteen. And in the evening of that day: the dots for sixteen and seventeen marks, with new markings for eighteen to twenty-four.</p>")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched 11, the prose')
