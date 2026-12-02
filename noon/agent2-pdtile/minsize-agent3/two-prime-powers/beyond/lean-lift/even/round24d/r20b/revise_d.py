r"""R20b, after the reports: four more sentences of part 1 (the list of what is given; one sentence of Statement 9).
usage: revise_d.py"""
import io
def rd(f): return io.open(f, encoding='utf-8').read()
def wr(f, s): io.open(f, 'w', encoding='utf-8').write(s)
def sub(f, old, new):
    s = rd(f); assert s.count(old) == 1, (f, s.count(old), old[:70]); wr(f, s.replace(old, new))
sub('p1.md', "Statement 6 (e) in Remark R24′ only.", "Statement 6 (e) in Remark R24′ only; since the reports Statement 3 (II) (|Exc(A)| ≤ 560 for every A) in Statement 6 (δ2⁺) only.")
sub('p1.md', "- From N22: Lemma A22 (|A(A)| ≤ 514 for twenty-two elements).", "- From N22: Lemma A22 (|A(A)| ≤ 514 for twenty-two elements; its (A7) and its last sums in Statement 9⁺; since the reports its (A11), (A13), (A17), (A19) in Statements 7⁺ and 9⁺⁺), and its definition of A_q (for (U)).")
sub('p1.md', "and then |A(B)| ≤ |A_7(B)| + 8 with |A_7(B)| = 2048, 1920, 1800, 1792).", "and then |A(B)| ≤ |A_7(B)| + 8 with |A_7(B)| = 2048, 1920, 1800, 1792); since the reports Proposition A24′, last sentence (the 1360 of Statement 9's last row).")
sub('p1.md', "where S has no signing with η outside Pure_i(A) but at most four.", "where S has no signing with η outside Pure_i(A) but at most two (Statement 7⁺; as returned: four).")
print('four more sentences revised')
