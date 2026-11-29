s = open('part12.md').read()
a = s.index('**Proposition 8 (ten elements'); b = s.index('## 2. The proofs')
claims = s[:a]; rest = s[b:]
c = rest.index('**Proof of Proposition 8.**'); proofs = rest[:c]
old = "For m = 9: Bad = X ∪ L_5 ∪ L_7. For m = 11:\nBad = X ∪ L_5 ∪ L_7 ∪ L_11. For m = 10: Bad = F_0 ∪ X ∪ L_5 ∪ L_7."
assert claims.count(old) == 1
claims = claims.replace(old, "For m = 9: Bad = X ∪ L_5 ∪ L_7. For m = 11:\nBad = X ∪ L_5 ∪ L_7 ∪ L_11.")
old = "By Lemma P a bad signing is bad at some 3^i (for odd m: it is in X; for m = 10: in F_0 ∪ X)\nor lies"
assert proofs.count(old) == 1
proofs = proofs.replace(old, "By Lemma P a bad signing is bad at some 3^i (then it is in X, m being odd)\nor lies")
old = "for\nm = 9, 10 none for q ≥ 11, one for 7, two for 5;"
assert proofs.count(old) == 1
proofs = proofs.replace(old, "for\nm = 9 none for q ≥ 11, one for 7, two for 5;")
open('part1.md', 'w').write(claims); open('part2.md', 'w').write(proofs)
t = open('part-ten-proofs.md').read()
old = "two\nsignings; and (proof of (S5)) T ∪ {b_0} is a full group at level k of 5 while the six single elements are congruent\nmodulo 5^k: level k of 5 has structure ((6,1,1,1,1); 0)."
assert t.count(old) == 1
t = t.replace(old, "two\nsignings; and T ∪ {b_0} is a full group at level k of 5 (k ≥ 1, and by (F1) with p = 5, x = 1 at level k: if no group\nof the five were full, all sums, and the sum of the five signs, would be 0), while the six single elements are\ncongruent modulo 5^k: level k of 5 has structure ((6,1,1,1,1); 0).")
old = "II lies in \"both classes have five equal signs\" (S5), which is part of III's list below."
assert t.count(old) == 1
t = t.replace(old, "II lies in \"both classes have five equal signs\" (S5), which is counted under \"both L\" below.")
open('part-ten-proofs.md', 'w').write(t)
print('ok', len(claims), len(proofs), len(t))
