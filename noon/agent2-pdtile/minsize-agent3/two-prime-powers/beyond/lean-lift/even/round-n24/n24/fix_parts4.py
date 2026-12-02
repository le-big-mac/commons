"""one-off: part3.md and part4.md: the builds of the kinds (built24e.py), the test of Lemma E24 with other elements (teste24.py),
a true word on the family `single`; assemble24.py: a placeholder for the numbers of built24e.out (run after fix_parts3.py)"""
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('part3.md', [
 ("- *Lemma F24 (b):* Z_49,",
  "- *The kinds 11, 13, 17, 19* (`built24e.py`, N22's multisets C2 to C5 one size up; asserted): the full group of q is one big class T and single elements; T with one single element has the structure with the largest number at 5 and at 7 (for 13 also at 11), and the single elements of q are congruent modulo 5 and 7 (and 11). 11 with ((14,1^10); 0) on Z_385: |A_11| = **252** (the number of (A11) is met), |N_11| = @@K:K11:N11@@ (the bound is 1202). 13 with ((12,1^12); 0) on Z_5005: |A_13| = **76** (met), |N_13| = @@K:K13:N13@@ (bound 330). 17 with ((8,1^16); 0) on Z_595: |A_17| = **6** (met), |N_17| = @@K:K17:N17@@ (bound 26). 19 with ((6,1^18); 0) on Z_665: |A_19| = **2** (met), |N_19| = @@K:K19:N19@@ (bound 8).\n- *Lemma F24 (b):* Z_49,"),
 ("on a modulus with a square every class is split again. The runs:",
  "on a modulus with a square every class is split again. (The family `single` lays the lists of the primes independently of each other: on Z_85085 it met |N_7| = 12870 and no signing of the kinds 11, 13, 17; on Z_1001 it met 252 of the kind 11 and none of the kind 13. The kinds are met by the built multisets of (2).) The runs:"),
 ("**(4) Lemma F24** (`testf24.py`:",
  "**(3b) Lemma E24 with two, four or six other elements** (`teste24.py`: a class modulo 5 that is one full group modulo 25 with five even sizes, the other elements in other classes modulo 5 in classes of even size modulo 25; 7 with a list from the top or with single elements, 11 with (4,2^10) or few classes):\n\n```\n@@F*:teste-1925.out:Lemma E24@@\n```\n\n**(4) Lemma F24** (`testf24.py`:"),
 ("For R = 2, 4, 6: 17440 and 14356 are met (built); the family `nh` asserts only the sum 24868, not the numbers of the single structures.",
  "For R = 2, 4, 6: ASSERTED by `teste24.py` (line of (3b)): p as a bound, no signing of N′ beside \"bad at a power of 5\" and A(B) when the largest size is at most 8, at most t + t″ of them otherwise; 17440 and 14356 are met (built). (a) (no live level below) is not asserted as such."),
 ("**(11), (13), (17), (19):** 1202, 330, 26, 8: ASSERTED; what is met is in the lines of (3).",
  "**(11), (13), (17), (19):** 1202, 330, 26, 8: ASSERTED as bounds in (3) (what is met there is in its lines); the built multisets of (2) have @@K:K11:N11@@, @@K:K13:N13@@, @@K:K17:N17@@, @@K:K19:N19@@."),
 ("The numbers 252, 76, 6, 2 of the kinds: ASSERTED as bounds; what is met is in the lines of (3) (`a11`, `a13`, `a17`).",
  "The numbers 252, 76, 6, 2 of the kinds: ASSERTED as bounds in (3); all four are met (built, (2))."),
])
rep('part4.md', [
 ("but NOT 24868 (17440 is met), 13006, 5832, 1202, 330, 252, 76, the four heavy numbers with a class of twelve or more, 14946, 40: these are bounds probed from below only, or not at all (part 3 (6) says which).",
  "12870 at the level of 7, and 252, 76, 6, 2 (the kinds at divisors prime to 15), but NOT 24868 (17440 is met), 13006, 5832, 1202, 330 (part 3 (2) has what is met), the four heavy numbers with a class of twelve or more, 14946, 40: these are bounds probed from below only, or not at all (part 3 (6) says which)."),
])
rep('assemble24.py', [
 ("    if key == 'START':", "    if key.startswith('K:'):\n        _k, name, field = key.split(':'); ls = open('built24e.out').read().split('\\n'); i = [k for k, l in enumerate(ls) if l.startswith(name + ' n =')]\n        assert len(i) == 1; return re.search(r\"'%s': (\\d+)\" % field, ls[i[0] + 1]).group(1)\n    if key == 'START':"),
])
print('ok')
