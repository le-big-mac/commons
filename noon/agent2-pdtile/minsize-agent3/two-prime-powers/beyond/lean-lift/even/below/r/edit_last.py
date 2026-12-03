# last corrections after reading the assembled text in place (a loose sentence in the proof of (D3); pipes inside table cells;
# four sentences of parts 4, 5, 7 that said more or less than the programs did)
d = open('result.draft.md', encoding='utf-8').read()
f = open('fill_r.py', encoding='utf-8').read()
def rep(text, old, new):
    assert text.count(old) == 1, old[:70]
    return text.replace(old, new)
d = rep(d, "A signing of II outside E has its three sums not all equal: exactly two are equal (then it is in S_C for the class C whose sum differs, if it is outside F_0) or none (then it is in D); if exactly two sums are equal and the sizes are even, the signing may have sum 0, and it is then not in S′; so S′ is the disjoint union of S_X, S_Y, S_Z, D \\ F_0.",
        "Under a signing of S′ the three sums are not all equal: either exactly two are equal, and the signing is in S_C for the class C whose sum differs from the two others, or no two are equal, and it is in D \\ F_0. So S′ is the disjoint union of S_X, S_Y, S_Z, D \\ F_0. (The bounds that follow hold with the signings of sum 0 included; the counts of part 4 take them so.)")
open('result.draft.md', 'w', encoding='utf-8').write(d)

f = rep(f, '"**rule D** (D2), every row of three classes, the multiset\'s own |N′| of the pairs"', '"**rule D** (D2), every row of three classes, with the multiset\'s own numbers for N′ of the pairs"')
f = rep(f, '"|E| equals the sum of the products (both parities)"', '"the number of E equals the sum of the products (both parities)"')
f = rep(f, '"|III| against ∏ b(c_t)"', '"III against ∏ b(c_t)"')
f = rep(f, '"|III| against the product of the classes\' own numbers"', '"III against the product of the classes\' own numbers of bad signings"')
f = rep(f, '"the whole row, odd m: |Bad(B)| against NU(m) + II + III"', '"the whole row, odd m: Bad(B) against NU(m) + II + III"')
f = rep(f, "in every row kind but (m) and (m − 1, 1) (there N(B) had only signings of other kinds in my families: **not exercised**).",
        "in every row kind but (m) and (m − 1, 1) (in the rows of these two kinds no multiset of my families had a bad signing with a sum other than ±3: **not exercised**).")
f = rep(f, "on Z_5, Z_25, Z_35, Z_49, Z_55, Z_65, Z_125, Z_175, Z_245, Z_385 and, for (ii) and (iii) only, on Z_15, Z_45, Z_75, Z_105, Z_225 (random ones,",
        "on Z_5, Z_25, Z_35, Z_49, Z_55, Z_65, Z_125, Z_175, Z_245, Z_385 and on Z_15, Z_45, Z_75, Z_105, Z_225 (there (ii) and (iii) were checked also for the fully live divisors divisible by 3; random ones,")
f = rep(f, "`which_r.out` lists, for odd m = 5, …, 41 and 51, 61, 81, every pattern prime to 3 with need ≤ m: T3 < T1 in every one, and the two sums are equal.",
        "`which_r.out` goes, for odd m = 5, …, 41 and 51, 61, 81, through every pattern prime to 3 with need ≤ m (1679 patterns at 39, 1932393 at 81): T3 < T1 in every one, and the two sums are equal.")
f = rep(f, "(For even m the plan's program also takes R1's Lemmas E and F, which this text does not touch; its plain Lemma C term is idle there too, by the same three lines.)",
        "(The inequality does not use the parity of m: where the plan's program takes the smaller of R3's term and R1's plain Lemma C term for even m, the second is idle there too; what its function PPE does with R1's Lemmas E and F is not touched here.) I found the inequality by the count of `live_r.py` and then proved it; I searched R3 for the stems \\\"root/one\\\", \\\"γ(\\\" and R1 for \\\"root/three\\\", \\\"merged\\\", \\\"keeps all\\\" and found no comparison of the two terms; no other text was searched.")
f = rep(f, "the proof of (ii) in Statement 3 and the remark for even m;", "the proof of (ii) in Statement 3, the inequality T3 ≤ T1 of (iii′), and the remark for even m;")
f = rep(f, "`edit_s3.py` and `fix_fill.py` (changed the draft and the fill program)", "`edit_s3.py`, `edit_last.py`, `fix_fill.py`, `fix_fill2.py` (changed the draft and the fill program)")
assert '1679' in open('which_r.out', encoding='utf-8').read() and '1932393' in open('which_r.out', encoding='utf-8').read()
open('fill_r.py', 'w', encoding='utf-8').write(f)
print('edited')
