"""Role O23.  One-off edit of text/p3.md: the versions of the test program, the second counter, the statement by modulus."""
s = open('p3.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old; s = s.replace(old, new)
rep('''The runs with the final program (it asserts in addition Lemma N22c for every D counted and (O2) with 928450; a trial: `test-o23b-trial.out`):''',
'''The runs with the later versions. The second version (`test_o23.second-version.py`) has the family `d22c` and asserts in addition Lemma N22c for every D counted and (O2) with 928450 (a trial of 170 seconds: `test-o23b-trial.out`; the run `test-o23b-21.out`). The final program (`test_o23.py`) differs from the second in three places: an optional fourth argument ALLB, a probability with which, for a multiset with the 3-split (21,1,1) that is heavy at 5 and not at 7, Lemma E23 and Lemma C23 (b) are asserted for EVERY b (all twenty-three D = B less b); the assertions of Corollary P23; and in the family `d22c` residues modulo 5 with which the shape (4,3^6) of D carries signings (the class of four in the four classes modulo 5 other than one class r_0; each class of three with one element in r_0 and the two others together in one class: then, for a fifth root of unity x, the signings with four equal signs v on the class of four and, in each class of three, the sign −v on the element in r_0 and two different signs on the two others, have all seven slices equal to −v·x^(r_0): at least 2·2^6 signings bad at 35, each with the sum −2v; I found this design by hand, and it shows that the shape (4,3^6) is not empty outside "sum 0"). Its runs: `test-o23c-22.out` (ALLB = 0.07; mostly the families of the cases (O2) and (O3)), `test-o23c-23.out` (the other families):''')
rep('''| Proposition X | 936346, by least divisor | counted (`cand23.py`), by one counter (the brief's `least23.py` was not run on it) |''', '''| Proposition X | 936346, by least divisor | counted (`cand23.py`); again, with the same numbers by least divisor, by the brief's `least23.py`, a test modulo two primes (`least23-x.out`, below) |''')
rep('''| yes, for D = B less u_2 only; (d) for every D counted (final program) |''', '''| yes, for D = B less u_2 in every such multiset, and for every b in the multisets drawn with ALLB (their number is in `test-o23c-22.out`); (d) for every D counted |''')
rep('''(b) for D = B less u_2 only; "N_7(D) empty unless b ∈ T_7 ∩ T_5 and S_5 ⊂ T_7" is NOT asserted |''', '''(b) for D = B less u_2 in every such multiset; for every b, with "N_7(D) empty unless b ∈ T_7 ∩ T_5 and S_5 ⊂ T_7", in the multisets drawn with ALLB |''')
rep('''| moduli prime to 3 | count = N(B) ≤ 237866 | yes; the lower end 237838 counted (`time23.py`) |''', '''| Corollary P23 | prime to 3: count = N(B) ≤ 237866; prime to 5: at most 758974, and under (21,1,1): N_7(D) empty and N′(D) at most 432 if heavy at 7, N′(D) at most 1968 and the count at most 750908 if not; prime to 7: at most 895110, and under (21,1,1): N′(D) at most 432 if heavy at 5, N′(D) at most 10364 and the count at most 866146 if not | prime to 3: every version; prime to 5 and to 7: the final program only; the numbers 614456 and 750048 for the other first splits are not asserted by themselves (the rows are); the three lower ends counted (`time23.py`) |''')
rep('''**The directed search inside the structure of Lemma C23 (b)**''', '''**Proposition X by a second counter** (the brief's `round23/mine/least23.py`, a test modulo two primes, run on the multiset of Proposition X with the count 936346 given; `least23-x.out`):

@@FILE:least23-x.out@@

**The directed search inside the structure of Lemma C23 (b)**''')
rep('''@@FILE:srch153-5.out@@''', '''@@FILE:srch153-5.out@@

A second run from the same start (`srch153-6.out`):

@@FILE:srch153-6.out@@''')
open('p3.md', 'w').write(s)
