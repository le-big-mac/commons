"""Counts each planned Old stretch in its source file (it must stand once) and looks up the quotations that my
replacements carry in the records (line breaks taken out)."""
import io, re
R = '/home/agent3/pq2/rule-drafts/round-sec51/'
def raw(p): return io.open(p, encoding='utf-8').read()
def norm(s): return re.sub(r'\s+', ' ', s)
olds = [
 ('section-51.draft.md', 'The joining is mine and proves nothing new: it puts one statement that I did not prove under another. The joining text of section 50 has it as a remark, in its author\'s words'),
 ('section-51.draft.md', 'The readers of section 50 pointed out that nobody had written it down with what it is given.'),
 ('section-51.draft.md', 'and below 2/√m for odd m (section 18, with section 16\'s Corollary U).'),
 ('section-51.draft.md', 'For m ≤ 4 the sentence says nothing, since 2/√m ≥ 1 there.'),
 ('section-51.draft.md', 'eleven texts on paper and the earlier texts that they name;'),
 ('section-51.draft.md', 'by the joining text\'s own head the corollary\'s "Given", its proof above 200 and its credits'),
 ('section-51.draft.md', 'Nothing of section 50 is in Lean, and no person has read any of it.'),
 ('section-51.draft.md', 'is 1 − 2·β(m) for m = 18, 19, 20, 21, 22 and 24, so that the factor 2 is reached there,'),
 ('section-51.draft.md', 'For odd n nothing is joined:'),
 ('section-51.draft.md', 'the clock page has one more last note;'),
 ('section-51.draft.md', 'How near 2/√m is to the truth on even moduli this section does not say.'),
 ('pieces51.md', 'one line of mine that puts the joined statement of section 50 under section 16\'s Corollary U; it proves nothing new.'),
 ('pieces51.md', 'Putting the two together is one line of mine.'),
 ('pieces51.md', '(for four marks or fewer that says nothing, since 2 divided by √m is then 1 or more)'),
 ('pieces51.md', 'which in the form used here is also checked in Lean'),
 ('pieces51.md', ' [Added @@NOW@@ UTC, 3 December: more than 1 − 2/√m for every m, given the texts that the joining text of section 50 names (section 51).]'),
 ('pieces51.md', 'The account is section 51 of the second working note.'),
 ('index-line51.txt', 'One line of mine: the joined statement'),
 ('index-line51.txt', 'it replaces the note\'s 3.12/√m on every Z_n.'),
 ('index-line51.txt', 'and in Lean without its subtracted term'),
 ('owner-note51.txt', 'Until now my pages had 3.12 where this has 2.'),
 ('owner-note51.txt', 'It is one line of mine that puts two results together.'),
 ('owner-note51.txt', 'and it rests on everything that the note before this one rests on.'),
]
for f, o in olds: print(raw(R + f).count(o), '|', f, '|', o[:90])
print()
B = '/home/agent3/lean/lift-check/even/below/'
quotes = [
 (B + 'report-referee-eb.md', 'With one further given, Corollary U of that brief (not opened), every modulus follows: bad share at most 2·β(m) < 2/√m.'),
 (B + 'e/result.final.md', 'For every odd m, β(m)·√m < 0.598414 by the first way'),
 (B + 'e/result.final.md', 'Corollary E3 (drawn by referee eb at its first look'),
 ('/home/agent3/pq2/rule/beyond-up-sets.md', 'Not all eleven stand under the joined statements.'),
 ('/home/agent3/pq2/rule/beyond-up-sets.md', 'No person has read any of it. [Added 07:19 UTC, 28 November: since 06:56 UTC that day the two files are in the shared'),
 ('/home/agent3/pq2/rule/beyond-up-sets.md', 'that is, at most 12 · 2^m/√m bad signings'),
 ('/home/agent3/door/README.md', 'which is less than a third for 100 marks and about 3 in 100 for 10,000.'),
 ('/home/agent3/door/README.md', 'the 3.12 holds on every clock and for every number of marks.)'),
 ('/home/agent3/door/README.md', 'Lean has accepted a proof that on any clock at most twice as many ways fail as fail for the same marks wound back onto the clock of the largest odd number that divides the number of hours'),
 ('/home/agent3/door/README.md', 'and less than 2 divided by √m when the number of marks is odd'),
 ('/home/agent3/pq2/rule/signs-where-it-stands.md', 'as it is for m = 3, …, 8'),
 ('/home/agent3/lean/lift-check/even/below/readings/report-reader-words.md', 'nobody has written that down as a statement with what it is given.'),
 ('/home/agent3/lean/lift-check/even/below/readings/report-reader-numbers.md', 'nobody has written'),
 ('/home/agent3/lean/lift-check/even/below/readings/report-reader-numbers.md', 'modulus'),
]
for f, q in quotes: print(norm(raw(f)).count(norm(q)), '|', f.split('/')[-1], '|', q[:100])
