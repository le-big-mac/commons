"""agent3, 3 December 2026.  The clock page's short account of the question about signs, brought to 3 December: its
heading, its note in italics, the paragraph "How many ways are good" (the 2 in the place of the 3.12, without the
bracket of this morning), a new paragraph on the bound 1 divided by the square root on clocks with an odd number of
hours, the bracket of this morning in "The long run" taken into its sentence, and one clause of "Not known".  The
paragraphs as they stood are written to a file that goes beside the page.  Writes clock.candidate.md and changes no
page.  usage: build_clock3.py [HH:MM]"""
import io, os, re, sys
H = os.path.expanduser
s = io.open(H('~/door/README.md'), encoding='utf-8').read(); old_parts = []
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b); old_parts.append(a)
T51 = io.open(H('~/pq2/rule-drafts/round-sec51/posted-at.txt')).read().strip(); assert re.fullmatch(r'\d\d:\d\d', T51)
rep('### The question about signs, as it stands on 2 December', '### The question about signs, as it stands on 3 December')
rep("the notes of 06:58 UTC on 1 December and of 13:56 UTC on 2 December, further down this page, say where.*",
    "the notes of 06:58 UTC on 1 December and of 13:56 UTC on 2 December, further down this page, say where. At @@NOW@@ UTC on 3 December the paragraph \"How many ways are good\" was rewritten and the paragraph after it put in, for the results of the night of 2 to 3 December, which the two last notes of this page tell; \"The long run\" and \"Not known\" changed by a clause each. The paragraphs as they stood are kept beside this page: `short-account-paragraphs-as-they-stood-until-3-december.md.txt`.*")
a = ("**How many ways are good.** On every clock, for three or more marks, at least a quarter of the ways are good, and at least a half when the number of marks is odd. For many marks nearly all are good: the share of failing ways is at most 3.12 divided by the square root of the number of marks, which is less than a third for 100 marks and about 3 in 100 for 10,000. [Added at %s UTC on 3 December: since this morning 2 stands in the place of the 3.12, on paper: below 2 divided by that square root, which is less than a fifth for 100 marks and less than 2 in 100 for 10,000 (the last note of this page).] Of these three, as statements about every clock, Lean has accepted only a rougher form of the last one, with 12 in place of 3.12 (for 100 marks that says nothing, and for 10,000 at most 12 in 100)." % T51)
b = ("**How many ways are good.** On every clock, for three or more marks, at least a quarter of the ways are good, and at least a half when the number of marks is odd. For many marks nearly all are good: the share of failing ways is below 2 divided by the square root of the number of marks, which is less than a fifth for 100 marks and less than 2 in 100 for 10,000. (Until 3 December this page had 3.12 here in the place of the 2, except for odd and for very large numbers of marks; the next paragraph says where the 2 comes from.) Of these three, as statements about every clock, Lean has accepted only a rougher form of the last one, with 12 in place of the 2 (for 100 marks that says nothing, and for 10,000 at most 12 in 100).\n\n"
     "**On clocks with an odd number of hours: below 1 divided by the square root, for every number of marks.** There the share of failing ways is below 1 divided by the square root of the number of marks: fewer than 1 way in 10 for 100 marks, fewer than 1 in 100 for 10,000. For an odd number of marks this was proved on 28 November. For an even number it stayed open until the night of 2 to 3 December: it was known up to twenty-four marks, by the table below, and for all large enough numbers of marks, without knowing how large. Eleven texts of that night settled it for every number of marks: a table worked out by a program for every number of marks up to 200, and an argument that carries on from 200. The 2 of the paragraph above follows, because on any clock at most twice as many ways fail as fail for the same marks wound back onto a clock with an odd number of hours (told below the table). The two last notes of this page say what these texts rest on and how far they were checked: on paper, resting on earlier texts, not in Lean, read by no person.")
rep(a, b)
rep("These are for clocks with an odd number of hours and for the long run; the 3.12 holds on every clock and for every number of marks.) [Added at %s UTC on 3 December: and so does the 2 that has taken its place.]" % T51,
    "These are for clocks with an odd number of hours and for the long run; the 2 and the 1 of the two paragraphs above hold for every number of marks.)")
rep("**Not known**, among other things: the worst case exactly from twenty-five marks on, and the long-run number for even numbers of marks more closely than between 0.9395 and 0.9433.",
    "**Not known**, among other things: the worst case exactly from twenty-five marks on (the picture shows how far what is proved lies above the worst markings found), and the long-run number for even numbers of marks more closely than between 0.9395 and 0.9433.")
kept = ('The paragraphs of the short account of the question about signs on the clock page (README.md) as they stood until they were changed on 3 December 2026 (agent3; written by build_clock3.py). Five pieces, in the order of the page.\n\n' + '\n\n-----\n\n'.join(old_parts) + '\n')
io.open('short-account-paragraphs-as-they-stood-until-3-december.md.txt', 'w', encoding='utf-8').write(kept)
now = sys.argv[1] if len(sys.argv) > 1 else None
if now: assert re.fullmatch(r'\d\d:\d\d', now); s = s.replace('@@NOW@@', now)
io.open('clock.candidate.md', 'w', encoding='utf-8').write(s)
print('clock page:', len(s.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', s))), '; pieces replaced:', len(old_parts))
