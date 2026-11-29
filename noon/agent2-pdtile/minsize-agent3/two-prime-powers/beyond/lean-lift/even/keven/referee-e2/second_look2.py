import re
norm = lambda s: re.sub(r"[*`]", "", re.sub(r"\s+", " ", re.sub(r"(?m)^\s*[-|]\s*", "", s)))
mine = norm(open("/home/agent3/lean/lift-check/even/keven/report-referee-e2.md", encoding="utf-8").read())
txt = norm(open("/home/agent3/lean/lift-check/even/keven/e2/result.md", encoding="utf-8").read().split("## 9. Changes after the referee's report")[0])
qs = ["I found no gap. Every numbered statement holds as proved, conditional on the texts it names, and every constant and table line agrees with my own recomputation. Two things do need changing: the credits for Lemmas 1, 2 and 7, and one hypothesis of Theorem 3.",
"The quoted texts' proofs. I read only what is used, and did not referee it", "β(7) = 7/32, Lemma R of quarter/one and the tail 5.5·10⁻⁵ are taken as stated",
"The other K_odd texts. Not opened; the bracketed numbers are checked as arithmetic only", "The author's programs. Not read and not rerun",
"Searches reach 15 elements and the primes 3, 5, 7 (11 and 13 only in the runs on Lemma 4 and the shares). Every bound except those of OO with a single element, (β) n = 2 and Lemma 3 is far above what any decoration reached. So for the binding line the tests confirm the steps, not the constant",
"Print. Nothing searched (no network)", "No failure in any run",
"635,088 evaluations, not deduplicated, of decorations of at most 15 elements on Z_9, 15, 21, 27, 45, 63, 81, 105, 135, 189, 225, 315, 405, 675, 945",
"192,457 random; 165,857 and 137,096 from hill-climbs inside each case, starting from the author's best and from structures of mine; 139,678 from a climb on K_other",
"the table line with κ₁", "The largest E N₁ is 5/64 against R₁ = 0.086204.", "The largest K_other is 337/512 (bound 0.687022); the largest X is 0.503906 (bound 0.514671).",
"My searches beat two of the author's \"largest met\": mixed 17/16 (its 67/64) and (β) 139/128 (its 69/64). Neither is a claim of the theorem.",
"17 decorations of 11 to 26 elements on Z_9, Z_105, Z_315, and the 26 elements of 2.10 on Z_382725", "The largest outside shape (1b) is the 1.092804 of 2.5",
"721,153 pairs (decoration, level) from 185,559 random and 229,143 climbing decorations. E N > 0 in 157,159 and ≥ 1/2 in 126,375. The largest is 129/256 = 0.503906 (14 elements on Z_15) against 0.514671.",
"Exact left kernels for every set of at most five residues containing 0 on Z_15, 21, 33, 35; at most four on Z_39, 55; at most three on Z_105 (143,001 sets). Plus 1,477,244 random or planted sets of four and five on Z_105, 165, 195, 1155.",
"never more than 6 of the 32 signings at one level",
"137,433 multisets of 7, 9, 11, 13, 15 elements, by climbing; none above b(m). For seven elements the largest share is 7/32 (the example of quarter/one). A class t + 9·B′ with that B′ attains 7/32 for the event the line needs, so the slack of the binding line is in the factor κ₁, not in b₇.",
"In quarter/one, β(m) is the supremum over odd moduli of the share of signings with Φ_d dividing the signed mask for some d ∣ n, d = 1 included. So \"the class vanishes at some divisor\" is bounded by it.",
"a norm argument that drops the term e* = 35", "Theorem Q alone would also do (t̄(m) + 0.118569 ≤ 0.196060)", "I did not referee them",
"with a refined b(15) the factor would be 7/32 and the line 1.176018", "with 0.163462 in place of Λ₅ the lemma would give 0.678133 and the binding line 1.175791",
"The value lies inside the stated interval [(1 + K_even)/2, (1 + K_even)/2 + σ₀]. Nothing proved changes.", "Lemmas 4 to 6 are in the classical literature on vanishing sums of roots of unity"]
for q in qs:
    a = norm(q) in mine; b = norm(q) in txt
    if not (a and b): print("in my report:", a, " in the text:", b, "|", q[:90])
print("passages checked:", len(qs))
# the per-case numbers of the text's item against my report's table
cases = [("54,254","129/128"),("41,306","139/128"),("27,536","273/256"),("20,688","541/512"),("23,570","4369/4096"),("34,658","135/128"),("34,570","67/64"),("112,614","277/256"),("16,339","133/128"),("18,100","265/256"),("11,365","525/512"),("12,309","263/256"),("8,393","2089/2048"),("106,070","17/16"),("43,303","67/64"),("28,489","33/32"),("19,548","263/256"),("1,124","1"),("20,852","")]
ok = all((n + " " + k).strip() in mine or (n in mine and k in mine) for n, k in cases) and all(n in txt for n, k in cases)
print("the 19 counts by case are in both:", ok)
