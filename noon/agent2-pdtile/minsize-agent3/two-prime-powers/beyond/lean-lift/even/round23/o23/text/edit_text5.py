"""Role O23.  One-off edit of part 4: what I looked up at the sources late in the sitting."""
s = open('p4.md').read()
old = 'the numbers as O21\'s "Given" and proofs quote them (92, 8, 6, 330, 34, 20, 1204 and 924, 136, 70); none opened.'
assert s.count(old) == 1
s = s.replace(old, 'the numbers as O21\'s "Given" and proofs quote them (92, 8, 6, 330, 34, 20, 1204 and 924, 136, 70); late in the sitting I looked up the statements of A7, A9, A11, N12, (8.11) and the last line of T13\'s Lemma B at their sources (6, 20, 70, 8, 92, 330 stand there) and saw the headings of N14, N16 and B15; no proof read.')
old2 = 'Lemma A13 (252), Lemma N18 (544): as O21 quotes them.'
assert s.count(old2) == 1
s = s.replace(old2, 'Lemma A13: statement read at the source (252); Lemma N18 (544): as O21 quotes it (heading seen).')
open('p4.md', 'w').write(s)
# part 7: two sentences of the slips made exact
s = open('p7.md').read()
for old, new in [
 ('I ran short Python programs beside them a few times (the table program, of about a second, and three one-off edits), so that for some seconds three of my processes ran;', 'I ran short Python programs beside them a few times (the table program and one-off edits, each of a second or so), so that for some seconds three of my processes ran;'),
 ('the later runs use the final program, which asserts everything that the first asserts and Lemma N22c in addition.', 'the later runs use the later versions, each of which asserts everything that the versions before it assert (part 3).'),
]:
    assert s.count(old) == 1, old; s = s.replace(old, new)
open('p7.md', 'w').write(s)
# part 6: five places that later work overtook
s = open('p6.md').read()
for old, new in [
 ('512 for one pure level. It carries (O3). Asserted for D = B less u_2 only.', '512 for one pure level. It carries (O3). Asserted for D = B less u_2 in every such multiset, and for every b in the few multisets drawn with ALLB (part 3).'),
 ('(a) as an equality in every multiset of the kind, (b) for D = B less u_2.', '(a) as an equality in every multiset of the kind, (b) for D = B less u_2, and for every b in the few multisets drawn with ALLB.'),
 ('`check_numbers.py` asserts the sums that the text states in words, not the typed numbers themselves.', '`check_numbers.py` asserts the sums that the text states in words and that the lists of ω and n are those of part 1; it cannot assert that they are those of the sources.'),
 ('the values β(18), β(20), β(21) in five rows far below the top;', 'the values β(18), β(19), β(20), β(21) in six rows far below the top;'),
 ('Lemma E23 and Lemma C23 (b) are tested for b = u_2 only;', 'Lemma E23 and Lemma C23 (b) are tested for every b only in the few multisets drawn with ALLB;'),
]:
    assert s.count(old) == 1, old; s = s.replace(old, new)
open('p6.md', 'w').write(s)
# part 4: the brief's second counter was read and used once
s = open('p4.md').read()
old = "the brief's programs `eng.py`, `eng2.py`, `check_mixed.py`, `recount16.py`, `srchodd.py`, `least23.py`: not read and not used."
assert s.count(old) == 1
s = s.replace(old, "the brief's programs `eng.py`, `eng2.py`, `check_mixed.py`, `recount16.py`, `srchodd.py`: not read and not used. `round23/mine/least23.py` (a test modulo two primes): read, and used once, as a second counter for the multiset of Proposition X (part 3).")
open('p4.md', 'w').write(s)
s = open('p4.md').read(); old = '**K21**: not opened.'
assert s.count(old) == 1
s = s.replace(old, '**K21**: not opened; of its referee\'s first report I read one line, the lead for twenty-three ("a level of 11 can have two full groups").')
open('p4.md', 'w').write(s)
