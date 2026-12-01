d = 'parts/'
def rep(s, old, new):
    assert s.count(old) >= 1, old[:70]
    return s.replace(old, new)
s = open(d + 'p1.md').read()
a = s.index("**Proposition 5 (the 3-split (10,4,4)).**"); b = s.index("**Proposition 6 (the 3-split (8,6,4)).**")
s = s[:a] + ("**Proposition 5 (the 3-split (10,4,4)).** *Given: Lemmas 1, 2; Statement 10⁺; R10's Lemma W (1), (2) and Lemma S⁺; Lemma N14 (the statement, with its definitions of N_7c, N_7x, N_11); Statement N14⁺; Tool 1; (★1), (★2); for 130: T14's Remark N14′ (|N_7x| ≤ 20).* Let C have classes C_10, D, D′ (four elements each), A = C_10 ∪ D, A′ = C_10 ∪ D′. Then Z(C) ⊂ E(C) ∪ (S′(C) ∩ Z_II(C)) ∪ Z_III(C) with |E(C)| = 6960, |Z_III(C)| ≤ 36·|Z(C_10)| ≤ 36·38 = 1368, and s_C ≤ |S′(C)| ≤ min(W(A), W(A′)) (R10's weights). Moreover:\n"
 "- (a) a signing of N_7x of a multiset has a sum ≡ ±2 modulo 5 (so not ±6, ±10, ±14);\n"
 "- (b) if N_5(A) = ∅, then |S′(C)| ≤ 4 + 6·|N_7x(A)|: at most 124 given T14's Remark N14′, at most 160 without it (R10's Lemma W (2) has 170 for W(A));\n"
 "- (c) if |S′(C)| > 130 and N_5(A) ≠ ∅ ≠ N_5(A′), then C is one full group (10,2,2,2,2) at a level of 5 with D ∪ D′ inside the class of ten, and s_C ≤ 68;\n"
 "- (d) so **s_C ≤ 130 and |Z(C)| ≤ 8458 given T14's Remark N14′** (s_C ≤ 160 and |Z(C)| ≤ 8488 without it). **8458 is attained** (the multiset of T18's third referee, R10's Theorem R⁺⁺: part 3).\n\n") + s[b:]
s = rep(s, "| (10,4,4) | 8328 + s_C ≤ **8460** given T14's Remark N14′ (8498 without) | Proposition 5 | 8458 |", "| (10,4,4) | 8328 + s_C ≤ **8458** given T14's Remark N14′ (8488 without) | Proposition 5 | 8458 |")
s = rep(s, "Without that remark: |Z(C)| ≤ 8498, the row (10,4,4) alone being above 8468 (neither number uses Remark N16′).", "Without that remark: |Z(C)| ≤ 8488, the row (10,4,4) alone being above 8468 (neither number uses Remark N16′).")
s = rep(s, "Without them the numbers are 8444 for 8430 and 8498 for 8460 (and so 8498 for 8468 in Theorem 8's last sentence);", "Without them the numbers are 8444 for 8430 and 8488 for 8458 (and so 8488 for 8468 in Theorem 8's last sentence);")
s = rep(s, "T14's Remark N14′ (\"|N_7x| ≤ 20\", \"|N′(B)| ≤ 22 if N_5 = ∅\", fourteen elements; the same standing)", "T14's Remark N14′ (\"|N_7x| ≤ 20\", fourteen elements; the same standing)")
s = rep(s, "So I expect, and do not prove: (8,6,4) never exceeds 8432; (10,4,4) never exceeds 8458.", "So I expect, and do not prove: (8,6,4) never exceeds 8432.")
open(d + 'p1.md', 'w').write(s)
p = open(d + 'p2.md').read()
a = p.index("**Proof of Proposition 5.**"); b = p.index("**Proof of Proposition 6.**")
old = p[a:b]
i1 = old.index("By R10's Lemma W (2) and Lemma N14:"); i2 = old.index("Then C_10 = A \\ D = A′ \\ D′ is one group")
new_mid = ("(a) Let η ∈ N_7x(A′′) for a multiset A′′: η is bad at some e′ = 7^l·e″, e″ a power of 5 (1 included), where level l of 7 has exactly one full group G, and G has a single element (the definition in Lemma N14). By (★2) the single elements of G have one sign v, and for every other subclass T of G, (η|T, −v) is bad at e″; by (★1) η|V is bad at e″ for every subclass V of the other groups of level l. A signing bad at a power of 5 has a sum divisible by 5 (Tool 1; sum 0 for e″ = 1). So σ(T) ≡ v, σ(V) ≡ 0, and σ(η) ≡ 7v ≡ 2v modulo 5 (G has seven subclasses). "
 "(b) Let N_5(A) = ∅ and ε ∈ S′(C), with η = (ε|C_10, −ε|D) ∈ N′(A) and η′ = (ε|C_10, −ε|D′) ∈ N′(A′), of one sum (R10's Lemma W (1): σ(D) = σ(D′)). If η has fourteen equal signs, ε is one of two signings. If η ∈ N_7x(A): at most 6 signings ε for each η (the part on D′ has the sum of D). Otherwise η ∈ N_11(A) is bad at no 5^(i_1) (N_5(A) = ∅) and at no 7^l·5^(i_1) with its levels live (it would lie in N_7c, fourteen equal signs, or in N_7x); by Statement N14⁺ it is bad at 11^a·5^(i_1), with one sign v on a class of ten and −v on the four other elements: σ(η) = 6v, and there are at most two such η (|N_11| ≤ 2). Then η′ ∈ N′(A′) has sum 6v: it does not have fourteen equal signs, is not in N_5(A′) (sum ±10) and not in N_7x(A′) (by (a)); so, in the same way, it is one of the at most two signings of N_11(A′) that are bad at 11^(a′)·5^(i_1′), which are negatives of each other: η′ is determined by v, and ε by η. Together |S′(C)| ≤ 2 + 6·|N_7x(A)| + 2; |N_7x(A)| ≤ 20 given Remark N14′, ≤ 26 by Lemma N14. "
 "(c), (d) By R10's Lemma W (2), if N_5(A) ≠ ∅: W(A) ≤ 130 if A is one full group (4,4,2,2,2) at its first live level; W(A) ≤ 122 for the seven other structures other than one full group (6,2,2,2,2); for one full group (6,2,2,2,2) with q elements of D in the class of six, W(A) ≤ 2 + 114 for q ≤ 3, and 140 for q = 4. With (b), for A and for A′: |S′(C)| ≤ 130 (160 without the remark) unless one full group (6,2,2,2,2) with q = 4 holds for A and for A′. ")
new = old[:i1] + new_mid + old[i2:]
p = p[:a] + new + p[b:]
p = rep(p, "The largest of the four first rows: 8468, 8468, 8460, 8430 given the remarks; 8468, 8468, 8498, 8444 without them. ∎", "The largest of the four first rows: 8468, 8468, 8458, 8430 given the remarks; 8468, 8468, 8488, 8444 without them. ∎")
p = rep(p, "for (10,4,4), 8328 + 74, 130, 140 by Lemma S⁺, without the remark; 8304 + 164).", "for (10,4,4), 8328 + 74, 130, 140 by Lemma S⁺, without the remark; 8304 + 164).")
open(d + 'p2.md', 'w').write(p)
z = open(d + 'p0.md').read()
z = rep(z, "(≤ 8498 without it), and 8468 is attained;", "(≤ 8488 without it), and 8468 is attained;")
z = rep(z, "8328 + s_C ≤ 8460 for (10,4,4) (given a referee's remark of T14; 8498 without it)", "8328 + s_C ≤ 8458 for (10,4,4), attained (given that remark; 8488 without it)")
z = rep(z, "*Not proved:* the largest |Z(C)| without T14's Remark N14′ (then (10,4,4) has 8498); whether (8,6,4) ever exceeds 8432 (bound 8468; largest met 8424); 8460 against 8458 for (10,4,4).", "*Not proved:* the largest |Z(C)| without T14's Remark N14′ (then (10,4,4) has 8488); whether (8,6,4) ever exceeds 8432 (bound 8468; largest met 8424).")
open(d + 'p0.md', 'w').write(z)
q = open(d + 'p4.md').read()
q = rep(q, "8498 is Proposition 5 without the remark;", "8498 is lowered to 8458 (8488 without the remark);")
q = rep(q, "Proposition 5's reading for Z with 132 and 68 (the 68 is R10's Remark U, the second referee's, there for S′ \\ N′(B); here for the signings with a witness);", "Proposition 5 (a), (b), (d) (the sum of a signing of N_7x modulo 5; 124 for a union of fourteen without N_5; 130 and so 8458 for every C) and its reading of 68 for Z (the 68 is R10's Remark U, the second referee's, there for S′ \\ N′(B); here for the signings with a witness);")
q = rep(q, "4. **Proposition 5**: 132 is R10's Lemma W (2) with T14's Remark N14′ (I did not read either proof); the case (10,2,2,2,2) with 68 uses T16's Statement N14⁺ for \"5^i divides e\".", "4. **Proposition 5**: (b) is new and short; it leans on the definitions of N_7c, N_7x, N_11 in the statement of T14's Lemma N14 and on T16's Statement N14⁺ (I read neither proof), and on |N_7x| ≤ 20 (Remark N14′); the numbers 130, 122, 114, 140 are R10's Lemma W (2); the case (10,2,2,2,2) with 68 uses Statement N14⁺ for \"5^i divides e\".")
q = rep(q, "- **Not done: the largest |Z(C)| without T14's Remark N14′** (the row (10,4,4) then has 8498, from R10's 170 for a union of fourteen without N_5). Given the remark it is 8468.", "- **Not done: the largest |Z(C)| without T14's Remark N14′** (the row (10,4,4) then has 8488, from 26 signings of N_7x of weight 6). Given the remark it is 8468.")
q = rep(q, "**Not done: 130 for 132 in (10,4,4)** (both fourteens without N_5, twenty signings of N_7x and two of N_11, all of weight 6: I could not exclude it).", "(For (10,4,4) the like question, 130 against 132, is settled by Proposition 5 (b).)")
open(d + 'p4.md', 'w').write(q)
m = open('mk_p3.sh').read()
m = rep(m, "| Proposition 5 | \\`test_w18.py\\`: \\|Z(C_10)\\| ≤ 38, s_C ≤ 130 (stricter than the 132 stated), \\|Z(C)\\| ≤ 8458 | (10,4,4) multisets; Z_15 exhaustively for s_C | 8458 yes |", "| Proposition 5 | \\`test_w18.py\\`: \\|Z(C_10)\\| ≤ 38, s_C ≤ 130, \\|Z(C)\\| ≤ 8458; (a), (b) are not asserted apart | (10,4,4) multisets; Z_15 exhaustively for s_C | 8458 yes |")
m = rep(m, "Proposition 6's 164 and 128 and Proposition 5's 132 from near (nothing above 120 and 130 was met);", "Proposition 6's 164 and 128 from near (nothing above 120 was met); Proposition 5 (a), (b) by a test of their own;")
open('mk_p3.sh', 'w').write(m)
print('ok')
