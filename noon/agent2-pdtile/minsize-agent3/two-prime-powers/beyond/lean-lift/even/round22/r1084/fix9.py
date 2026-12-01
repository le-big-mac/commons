"""R1084: Remark W named in parts 0, 5, 6 (each Old must stand exactly once)."""
def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:60], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part0.tpl', "with one small fact of my own on a class of eight (Fact W8). So |III°| ≤ 6·2992 = 17952 (Lemma III1084).", "with one small fact of my own on a class of eight (Fact W8); by Remark W more than 2932 pairs can occur only if N′(X) ≠ ∅, Y has 3-split (4,2,2) and j_Y ≤ j_X. So |III°| ≤ 6·2992 = 17952 (Lemma III1084).")
rep('part5.md', "and the case (C3′), which a class of six does not have;", "and the case (C3′), which a class of six does not have; Remark W;")
rep('part6.md', "3. **Lemma S1084's 1680.**", "3. **Remark W** was written last, after the tests had shown that the term in N′(X) is not met in case (C3). Its proof goes 3-split by 3-split through the proofs of Fact W8, Fact K (iii) and Lemma L8; its tests are one run of `t_w8.py` and the check of the table by `assemble.py`. The theorem does not use it.\n4. **Lemma S1084's 1680.**")
s = open('part6.md').read()
for a, b in (("\n4. **What is given and not read:**", "\n5. **What is given and not read:**"), ("\n5. **The margin of (V1) is 8.**", "\n6. **The margin of (V1) is 8.**"), ("\n6. **The tests of the row**", "\n7. **The tests of the row**"), ("\n7. **Lemma S1084⁺**", "\n8. **Lemma S1084⁺**"), ("\n8. **Remark E**", "\n9. **Remark E**")):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open('part6.md', 'w').write(s)
print('Remark W named in parts 0, 5, 6')
