# The picture page, fourth version, after the second look of the reader of section 32: where the sixteen-mark marking
# comes from (the search's marking on a clock of 135 hours, carried to the clock of 945 hours by a run of mine), and
# "on a clock with an odd number of hours" beside the two proved worst cases.  Changes data.py and the prose of
# make_page.py.  Run once in the fourth version's folder, then data.py and make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "(found on 29 November with the search program of the AI instance that wrote the proof for fourteen marks, run by me; a count told in section 32 of the working note, not a theorem)",
        "(a marking on a clock of 135 hours found on 29 November with the search program of the AI instance that wrote the proof for fourteen marks, run by me, and carried by a run of mine to the clock of 945 hours; a count told in section 32 of the working note, not a theorem)")
d = rep(d, "by that proof, told in section 32 of the working note, no marking of fourteen marks has more failing ways)",
        "by that proof, told in section 32 of the working note, no marking of fourteen marks on a clock with an odd number of hours has more failing ways)")
d = rep(d, "by the proof told in section 32 of the working note no marking of fifteen marks has more failing ways'",
        "by the proof told in section 32 of the working note no marking of fifteen marks on a clock with an odd number of hours has more failing ways'")
io.open('data.py', 'w', encoding='utf-8').write(d)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "found on 29 November with the same search program, run by me (a count told in section 32, not a theorem:",
        "found on 29 November with the same search program, run by me, on a clock of 135 hours and carried by a run of mine to the clock of 945 hours (a count told in section 32, not a theorem:")
p = rep(p, "and the one for 16 marks to a marking found with the same search program (section 32; a count, not a theorem).",
        "and the one for 16 marks to a marking on a smaller clock found with the search program that had found the one for 14 marks, run by me, and carried to the clock of 945 hours (section 32; a count, not a theorem).")
p = rep(p, "by that proof, told in section 32, no marking of fourteen marks has more failing ways (it has 4,046 of 16,384;",
        "by that proof, told in section 32, no marking of fourteen marks on a clock with an odd number of hours has more failing ways (it has 4,046 of 16,384;")
p = rep(p, "of which it is proved that no marking has more failing ways, and the one for 16 marks",
        "of which it is proved that no marking on a clock with an odd number of hours has more failing ways, and the one for 16 marks")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched: data.py (three places), make_page.py (four places)')
