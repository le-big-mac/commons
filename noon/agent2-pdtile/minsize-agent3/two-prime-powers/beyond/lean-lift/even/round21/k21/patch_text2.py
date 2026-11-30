"""Role K21.  Second one-off set of corrections of the text parts (wording, before any reader)."""
def patch(name, pairs):
    t = open(name).read()
    for old, new in pairs:
        assert t.count(old) == 1, (name, old)
        t = t.replace(old, new)
    open(name, 'w').write(t)
patch('text-1.md', [
 ('then no signing of B is bad at a divisor d whose largest prime is 11 with 11^(a′) ∥ d; level a has',
  'then no signing of B is bad at any divisor d with 11^(a′) ∥ d; level a has'),
 ('**The conditions (ix) and (x) are not in the brief\'s description** (they are the likes of T17\'s condition (ix) and T19\'s condition (viii)).',
  '**The conditions (ix) and (x) are not shown by the class sizes with which the brief describes its multiset** (they are the likes of T17\'s condition (ix) and T19\'s condition (viii)); the brief\'s multiset satisfies both (part 3).'),
])
patch('text-3.md', [
 ('```\n{{file:named21.out}}\n```',
  '```\n{{file:named21.short.out}}\n```\n\n(Each line is cut here before its last two fields, the structures at 11, 13, 17, 19 and the count by least divisor; the whole lines are in `named21.out`.)'),
])
patch('text-4567.md', [
 ('The tests met such structures (the line "one single element in the full group of 11" of the outputs in part 3) and two live levels of 11, and found nothing; they are random.',
  'The tests met such structures (the run in the mode k1, and the lines "one single element in the full group of 11" of the other outputs in part 3) and two live levels of 11, and found nothing; they are random.'),
 ('I did not search the other texts, and the twenty-element texts do not have the words "setting M": one `grep`)',
  'by `grep` for "twenty-one" and "m ≥ 21" the five other reports of the nineteen-element round have nothing on it, and the twenty-element texts do not have the words "setting M"; I did not search further)'),
])
patch('text-7.md', [
 ('the error files of all runs are empty (`{{file:errfiles.out}}`).',
  'the error files of all runs are empty (their sizes in bytes, by `wc -c`, are in `errfiles.out`: every one 0, ASSERTED by `assemble.py` before it writes this text).'),
 ('- A reading by anyone else. Nothing in Lean.',
  '- A reading by anyone else. Nothing in Lean.\n- A lead for twenty-three elements, unchecked: there the full group of 11 can have NO single element (sizes (3, 2^10)), S^q is empty, and the description of M2 (b) does not apply as it stands; at twenty-one there is always one (Lemma A (A2)).'),
])
print('text parts patched a second time')
patch('text-2.md', [
 ('not pairwise disjoint at most 246246 + 1324 = 247570 minus the numbers of the absent primes, which is below 247170 + Σ_(q∈Π) t_q for every Π because 1020 − 994 + 278 − 272 = 32 < 924.',
  'not pairwise disjoint at most 246246 + Σ_(q∈Π) l_q with l_11, l_13, l_17, l_19 := 1020, 278, 20, 6, which is below 247170 + Σ_(q∈Π) t_q for every Π because Σ (l_q − t_q) ≤ 26 + 6 = 32 < 924.'),
])
print('and the proof of Proposition 4')
