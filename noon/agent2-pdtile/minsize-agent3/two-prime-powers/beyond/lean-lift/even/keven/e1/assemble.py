p1 = open('result.md').read(); p2 = open('part2.md').read(); p3 = open('part3.md').read()
def rep(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:60]); return s.replace(old, new)
p2 = rep(p2, "1,006 with a layer of six made of two triples that is flat at 9 with a nonzero sum (to break the form with small layers and to exercise the general form)",
         "1,006 in which a layer may be two triples x, x + L/3, x + 2L/3 (six elements; aimed at layers that are flat with a nonzero sum, to exercise the general form)")
p3 = rep(p3, "even with 1/32 the crude accounting P(flat)·K_same(D′) gives more than the present 1.247776 unless it is traded against t_1 and P(σ = 0), as the third text does for powers of 3 with its Lemma 5. Not done.",
         "even if 1/32 and P(flat) ≤ 1/4 were proved, the crude accounting gives about 17/128 + 0.0422 + 0.0622 + 1/32 (a rough count of mine: t_1, the first text's weights for 9 ∤ d, the inner term, the nonzero sums), which is above the present 0.247776; it has to be traded against t_1 and P(σ = 0), as the third text does for powers of 3 with its Lemma 5. Not done.")
p3 = rep(p3, " For layers of six or more this case analysis is still the only road I see to (M); in the case a ≠ 0 Hölder gives Σ_(a ≠ 0) ∏_x P_(m_x)(a) ≤ 2·4^(−q) + 2·16^(−q) (not written out here).",
         " The count was by hand, is not written out and is not claimed. For layers of six or more such a case analysis is still the only road I see to (M).")
p3 = rep(p3, "except one call of the interpreter directly at the start to print the version of numpy.",
         "except two calls of an interpreter directly: one at the start to print the version of numpy, and one empty call of the system interpreter by mistake (no program).")
p3 = rep(p3, "the longest about five minutes;", "the longest between five and six minutes;")
open('result.md', 'w').write(p1.rstrip("\n") + "\n" + p2.rstrip("\n") + "\n" + p3)
