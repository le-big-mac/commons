"""Role O23.  One-off edit of the parts 0, 5, 6, 7 of the text: Corollary P23 (added after these parts were written),
a lead on a design that fails on paper, and two slips of process."""
def patch(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old); s = s.replace(old, new)
    open(name, 'w').write(s)
patch('p0.md', [('On moduli prime to 3 the largest count lies between 237838 and 237866.', '*By modulus* (Corollary P23): on a modulus prime to 3, to 5 or to 7 every multiset is outside the setting M, and the largest count there lies between 237838 and 237866, between 758570 and 758974, between 894964 and 895110.')])
patch('p5.md', [('- The number 2·C(21,11) = 705432', '- **Corollary P23** has the form of O21\'s Corollary P (there T19\'s Proposition 3); its step "B heavy at 7: no signing of D is bad at a live power of 7" is O21\'s Proposition E3 (a), its referee\'s; the lower ends are the brief\'s multiset reduced.\n- The number 2·C(21,11) = 705432')])
patch('p6.md', [('9. **The tests are random and short**', '9. **Corollary P23** was added last. Its numbers for the other first splits (614456, 750048) rest on the largest sum of the columns II and III (560802) and are not asserted by themselves; its cases under (21,1,1) are asserted in the runs of the final program only.\n10. **The tests are random and short**')])
patch('p7.md', [
 ('a statement by modulus for the moduli prime to 5 or to 7 (O21\'s Corollary P needs, for twenty-two elements, the like of T20\'s Lemma N20 (a)); ', 'the exact largest counts on the moduli prime to 3, to 5, to 7 (28, 404 and 146 are left); '),
 ('- **The first form of the levels of 5', '- **A design that fails on paper** (reasoning; not a proved statement, not tested). To gain signings at 3·7·11 or 5·7·11 under (15,3,1^5), the ten single elements of 11 would have to lie in one class modulo 7 ((K3)), hence in the class of fifteen, which leaves five elements of that class in T_11; the 252 signings at 3·5·11 and the 2772 at 3·5·7 together need S_3 and S_5, six elements of the class of fifteen, in T_11 (S_3 in one class modulo 7 and modulo 11, S_5 ⊂ T_11). So I expect that under this structure the signings at 165 exclude those at 231 and at 385, and I built no candidate of that kind; this may be why 936346 is the best count met.\n- **The first form of the levels of 5'),
 ('(3) I did not read T21 and K21 whole, as the brief asks (part 4).', '(3) I did not read T21 and K21 whole, as the brief asks (part 4). (4) I listed the file names of `round23/mine/` once (a directory listing; the brief allows two files of it); I opened only `least23.py` and the last lines of `least23-m23.out`. (5) Once I typed `python3 --version` without the wrapper (it ran no program).'),
])
