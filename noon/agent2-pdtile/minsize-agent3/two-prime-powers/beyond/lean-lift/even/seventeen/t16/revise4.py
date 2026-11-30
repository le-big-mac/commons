"""T16.  The revision after the reports, last small corrections of wording (quotations made exact; one item of part 7 brought up to date)."""
log = []
def patch(f, reps):
    s = open('parts/' + f).read()
    for a, b in reps:
        assert s.count(a) == 1, (f, s.count(a), a[:80]); s = s.replace(a, b); log.append('%s: "%s…"' % (f, a[:70].replace('\n', ' ')))
    open('parts/' + f, 'w').write(s)
patch('p1.md', [
 (r"""By the first referee's report every one of the nineteen numbers was "met exactly by a built multiset" of its own (I did not recount those), 70 with (10,1^6) and with (7,4,1^5) at 7, and the largest N′ with N_5 = ∅ that it met is 78.""",
  r"""By the first referee's report "every lowered number was met exactly by a built multiset" of its own and "the ten other possible cases were met at the text's own numbers" (I did not recount those), 70 with (10,1^6) and with (7,4,1^5) at 7, and the largest N′ with N_5 = ∅ that it met is 78."""),
])
patch('p3.md', [
 (r""""the list (a) structure by structure, (b), the numbers of (c), and (d) were never asserted by the author";""",
  r""""The list (a) structure by structure, (b), the numbers of (c), and (d) were never asserted by the author.";"""),
])
patch('p7.md', [
 (r"""a search of T13 and T15 for the step (d) of Lemma N16 and for a statement that would replace Lemma 13s;""",
  r"""a search of T13 and T15 for the step (d) of Lemma N16 and for a statement that would replace Lemma 13s (after the reports: the first and the third referee searched by words and found neither, and T15's Remark S″ (d) does not replace Lemma 13s: part 5);"""),
])
open('revision-log.txt', 'a').write('Replacements made by revise4.py, %d in all:\n' % len(log) + '\n'.join(log) + '\n')
print(len(log), 'replacements')
