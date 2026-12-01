"""N22: three last touch-ups."""
def rep(fn, pairs):
    s = open(fn).read()
    for a, b in pairs:
        if s.count(b) == 1 and (s.count(a) == 0 or a in b): continue
        assert s.count(a) == 1, (fn, a[:60], s.count(a))
        s = s.replace(a, b)
    open(fn, 'w').write(s)
rep('part3.md', [
 ("C10: ((4,4,4,4,4); 2) at the second level of 5: 4100 (the bound for the multisets that are not heavy at 5 alone is met). C11: the multiset of section 36 on Z_2835: all bad signings 836512 (as section 36 has it), |N′| = 8204.",
  "C10: ((4,4,4,4,4); 2) at the second level of 5: 4100 (the bound of Lemma C22 (5) for the multisets that are not heavy is met). C11: the multiset of section 36 on Z_2835: all bad signings 836512 (as section 36 has it; asserted in `craft22b.py`), |N′| = 8204 (printed, not asserted)."),
])
rep('part4.md', [
 ("would refute it; my searches on such moduli are in part 3.", "would refute it; my searches on such moduli are in part 3 (5), and they are weak tests of this step."),
])
print('last touch-ups made')
