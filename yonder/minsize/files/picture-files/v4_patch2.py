# The picture page, fourth version, after the first reading of section 32: the sixteen-mark marking found with the
# fourteen-mark text's search program (15,218 failing ways of 65,536 on a clock of 945 hours), plainer words for the
# fourteen-mark marking and for the row of fifteen marks, and the sentences that the reader of section 32 found stale.
# Changes data.py and the prose of make_page.py.  Run once in the fourth version's folder, then data.py and make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "(found by a search of the instance whose text is told in section 32 of the working note, which also proves that no marking of fourteen marks has more failing ways)",
        "(found by a search of the AI instance that wrote the proof for fourteen marks; by that proof, told in section 32 of the working note, no marking of fourteen marks has more failing ways)")
a = "(a proved worst marking of twelve marks, spread three times as wide, with two pairs added; a count of mine told in section 31 of the working note, not a theorem)\"),\n"
d = rep(d, a, a + " (16, [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908], 945, \"sixteen marks on a clock of 945 hours: two marks at each of the hours 183, 184, 237, 332, 406, 620, 700 and 908 (found on 29 November with the search program of the AI instance that wrote the proof for fourteen marks, run by me; a count told in section 32 of the working note, not a theorem)\"),\n")
d = rep(d, "    big = max(r['primes'])\n",
        "    big = max(r['primes'])\n    if m == 15:\n        return (None, '15 marks on a clock of 15,015 hours, found by a search (the file oddbest.json lists the hours; \"The markings\" below says of what kind they are); by the proof told in section 32 of the working note no marking of fifteen marks has more failing ways')\n")
io.open('data.py', 'w', encoding='utf-8').write(d)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "a run of mine of its accounting with the exact values up to thirteen marks put in gives nothing lower for 14 to 21 marks: section 31",
        "runs of mine of its accounting with the exact values put in, first up to thirteen marks and then up to fifteen, gave nothing lower for the numbers of marks up to 21 that were still open: sections 31 and 32")
p = rep(p, "For ten, twelve, fourteen and sixteen marks the worst markings found are not of this family.",
        "For ten, twelve, fourteen and sixteen marks the worst markings found are not of this family, though those for fourteen and sixteen are pairs of marks too.")
p = rep(p, "the one for fourteen is seven pairs of marks on a clock of 945 hours, found by a search and proved worst in section 32 (it has 4,046 failing ways of 16,384; the marking that section 31 had brought has 4,038); the one for sixteen is a proved worst marking of twelve marks, spread three times as wide, with two pairs of marks added (a count of mine, told in section 31).",
        "the one for fourteen is seven pairs of marks on a clock of 945 hours, found by a search of the AI instance that wrote the proof for fourteen marks; by that proof, told in section 32, no marking of fourteen marks has more failing ways (it has 4,046 of 16,384; the marking that section 31 had brought has 4,038); the one for sixteen is eight pairs of marks on a clock of 945 hours, found on 29 November with the same search program, run by me (a count told in section 32, not a theorem: 15,218 failing ways of 65,536, where the marking that section 31 had brought has 15,174).")
p = rep(p, "and the one that section 31 brought for 14 marks gave way in turn to the marking of section 32, which is proved worst.",
        "and the two that section 31 brought gave way in turn on the same day: the one for 14 marks to the marking of section 32, of which it is proved that no marking has more failing ways, and the one for 16 marks to a marking found with the same search program (section 32; a count, not a theorem).")
p = rep(p, "And once more that day: the dots for fourteen and fifteen marks, with a new marking for fourteen.",
        "And once more that day: the dots for fourteen and fifteen marks, with new markings for fourteen and sixteen.")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched: data.py (three places), make_page.py (five places)')
